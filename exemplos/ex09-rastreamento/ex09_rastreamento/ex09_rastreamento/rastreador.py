"""No ROS 2: detector treinado + rastreador, publicando a mensagem do projeto.

O que entra : um video (parametro `video`). No seu projeto, e a sua camera.
O que sai   : /vision/deteccoes  (pb_interfaces/Deteccoes) -- tudo o que o detector viu
              /vision/alvo       (pb_interfaces/Deteccao)  -- o alvo que o rastreador segue
              /vision/rastreamento (sensor_msgs/Image)     -- o quadro anotado, se pedido

A mensagem e a MESMA das Aulas 4 e 5. Quem ja consumia /vision/deteccoes -- o
servidor da acao, por exemplo -- continua funcionando sem mudar uma linha: o
miolo da percepcao trocou, o contrato ficou.

Parametros: todos vem do YAML (config/rastreador.yaml). Quatro deles podem ser
trocados com o no no ar -- `ros2 param set /rastreador limiar_confianca 0.5` --
e o no RECUSA valor sem sentido, dizendo por que.
"""
import os

import cv2
import rclpy
from rcl_interfaces.msg import SetParametersResult
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Header

from pb_interfaces.msg import Deteccao, Deteccoes

from . import rastreio


class NoRastreador(Node):
    def __init__(self):
        super().__init__('rastreador')
        self.declare_parameter('limiar_confianca', 0.25)
        self.declare_parameter('frequencia_hz', 5.0)
        self.declare_parameter('max_perdidos', 10)
        self.declare_parameter('classes_alvo', ['person'])
        self.declare_parameter('classe_publicada', 'objeto_alvo')
        self.declare_parameter('pasta_modelo', '~/pb-modelos')
        self.declare_parameter('tamanho_entrada', 416)
        self.declare_parameter('video', '~/pb-modelos/vtest.avi')
        self.declare_parameter('publicar_imagem', False)
        p = self.get_parameter

        self.detector = rastreio.DetectorYolo(
            pasta=os.path.expanduser(p('pasta_modelo').value),
            limiar=p('limiar_confianca').value,
            tamanho=int(p('tamanho_entrada').value))
        self.rastreador = rastreio.Rastreador(max_perdidos=int(p('max_perdidos').value))
        self.classes = set(p('classes_alvo').value)
        self.classe_publicada = p('classe_publicada').value

        self.caminho_video = os.path.expanduser(p('video').value)
        self.cap = cv2.VideoCapture(self.caminho_video)
        if not self.cap.isOpened():
            raise SystemExit("nao abri o video %s -- rode 'python3 baixar_modelo.py'" % self.caminho_video)

        self.pub_det = self.create_publisher(Deteccoes, '/vision/deteccoes', 10)
        self.pub_alvo = self.create_publisher(Deteccao, '/vision/alvo', 10)
        self.pub_img = self.create_publisher(Image, '/vision/rastreamento', 2)
        self.k = 0
        self.timer = self.create_timer(1.0 / float(p('frequencia_hz').value), self.tick)
        self.add_on_set_parameters_callback(self.ao_trocar_parametro)
        self.get_logger().info(
            "rastreador no ar - YOLOv4-tiny, classes %s -> '%s' - limiar %.2f - %.1f Hz - "
            "publica /vision/deteccoes e /vision/alvo"
            % (sorted(self.classes), self.classe_publicada, self.detector.limiar,
               float(p('frequencia_hz').value)))

    # ------------------------------------------------- parametros ao vivo
    def ao_trocar_parametro(self, params):
        """Chamado ANTES de o valor valer. Devolver successful=False recusa a troca."""
        for prm in params:
            if prm.name == 'limiar_confianca':
                if not (0.0 < float(prm.value) < 1.0):
                    return SetParametersResult(successful=False, reason='limiar_confianca tem de estar entre 0 e 1')
                self.detector.limiar = float(prm.value)
            elif prm.name == 'frequencia_hz':
                if not (0.2 <= float(prm.value) <= 30.0):
                    return SetParametersResult(successful=False, reason='frequencia_hz tem de estar entre 0.2 e 30')
                self.destroy_timer(self.timer)
                self.timer = self.create_timer(1.0 / float(prm.value), self.tick)
            elif prm.name == 'max_perdidos':
                if int(prm.value) < 0:
                    return SetParametersResult(successful=False, reason='max_perdidos nao pode ser negativo')
                self.rastreador.max_perdidos = int(prm.value)
            elif prm.name == 'classes_alvo':
                desconhecidas = set(prm.value) - set(self.detector.nomes)
                if desconhecidas:
                    return SetParametersResult(successful=False,
                                               reason='classe(s) que o modelo nao conhece: %s' % sorted(desconhecidas))
                self.classes = set(prm.value)
            elif prm.name == 'classe_publicada':
                self.classe_publicada = str(prm.value)
            elif prm.name in ('pasta_modelo', 'tamanho_entrada', 'video'):
                return SetParametersResult(successful=False,
                                           reason='%s so vale na partida: troque no YAML e suba o no de novo' % prm.name)
            self.get_logger().info('parametro trocado ao vivo: %s = %s' % (prm.name, prm.value))
        return SetParametersResult(successful=True)

    # ------------------------------------------------------------- o laco
    def tick(self):
        ok, img = self.cap.read()
        if not ok:                                   # o video acabou: volta ao comeco
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            self.rastreador.reiniciar()
            ok, img = self.cap.read()
            if not ok:
                return
        achados = self.detector.detectar(img, self.classes)
        caixa = self.rastreador.atualizar(achados)

        msg = Deteccoes()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera'
        for _, conf, (x, y, w, h) in achados:
            d = Deteccao()
            d.classe = self.classe_publicada
            d.confianca = float(conf)                # agora e a confianca DO MODELO, e nao um proxy
            d.x, d.y, d.area = int(x + w / 2), int(y + h / 2), int(w * h)
            msg.deteccoes.append(d)
        msg.total = len(msg.deteccoes)
        self.pub_det.publish(msg)

        if caixa is not None:
            x, y, w, h = caixa
            alvo = Deteccao()
            alvo.classe = self.classe_publicada
            # 0.0 quando so o filtro sustenta o alvo: quem consome sabe que e previsao
            alvo.confianca = float(achados[0][1]) if self.rastreador.estado == 'detectado' and achados else 0.0
            alvo.x, alvo.y, alvo.area = int(x + w / 2), int(y + h / 2), int(w * h)
            self.pub_alvo.publish(alvo)

        if self.get_parameter('publicar_imagem').value:
            rastreio.desenhar(img, caixa, self.rastreador.trilha, self.rastreador.estado)
            im = Image()
            im.header = msg.header
            im.height, im.width = img.shape[:2]
            im.encoding, im.step = 'bgr8', img.shape[1] * 3
            im.data = img.tobytes()
            self.pub_img.publish(im)

        self.k += 1
        self.get_logger().info(
            'quadro %d: %d deteccao(oes); alvo %s' % (self.k, len(achados), self.rastreador.estado),
            throttle_duration_sec=2.0)


def main():
    rclpy.init()
    no = NoRastreador()
    try:
        rclpy.spin(no)
    except KeyboardInterrupt:
        pass
    finally:
        no.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
