"""Detector treinado (YOLO) + rastreador com filtro. Nada de ROS aqui dentro.

Tres pecas, cada uma com uma responsabilidade:

  DetectorYolo  -- imagem -> lista de (classe, confianca, caixa). E o YOLOv4-tiny
                   rodando pelo cv2.dnn: o OpenCV do apt ja sabe ler o modelo,
                   sem torch, sem ultralytics e sem venv.
  Rastreador    -- recebe as deteccoes de cada quadro e devolve UMA caixa: a do
                   alvo que ele vem seguindo. Por dentro, um filtro de Kalman
                   (posicao + velocidade) que faz duas coisas: SUAVIZA a
                   trajetoria e ATRAVESSA os quadros em que o detector falhou.
  desenhar      -- a caixa e a trilha no quadro.

A separacao e de proposito: o detector nao sabe que existe rastreador, e o
rastreador nao sabe qual e o detector. Da para trocar um sem tocar no outro --
e medir cada um com a mesma regua (ex05-banco-de-provas).
"""
import collections
import os

import cv2
import numpy as np

PASTA_MODELO = os.path.expanduser('~/pb-modelos')


class DetectorYolo:
    """YOLOv4-tiny (80 classes do COCO) pelo cv2.dnn."""

    def __init__(self, pasta=PASTA_MODELO, limiar=0.25, nms=0.4, tamanho=416):
        cfg = os.path.join(pasta, 'yolov4-tiny.cfg')
        pesos = os.path.join(pasta, 'yolov4-tiny.weights')
        nomes = os.path.join(pasta, 'coco.names')
        for arq in (cfg, pesos, nomes):
            if not os.path.exists(arq):
                raise SystemExit("modelo nao encontrado: %s -- rode 'python3 baixar_modelo.py' antes" % arq)
        self.nomes = [linha.strip() for linha in open(nomes)]
        self.modelo = cv2.dnn_DetectionModel(cfg, pesos)
        # 1/255 e swapRB: o modelo foi treinado com imagens RGB de 0 a 1;
        # o OpenCV entrega BGR de 0 a 255. Sem isto ele "funciona" e erra tudo.
        self.modelo.setInputParams(size=(tamanho, tamanho), scale=1 / 255.0, swapRB=True)
        self.limiar = float(limiar)
        self.nms = float(nms)

    def detectar(self, img, classes=None):
        """Devolve [(classe, confianca, (x, y, w, h)), ...], da mais confiante para a menos.

        `classes` filtra pelo nome ('person', 'orange', ...). None = todas.
        """
        ids, confs, caixas = self.modelo.detect(img, confThreshold=self.limiar,
                                                nmsThreshold=self.nms)
        achados = []
        for i, c, caixa in zip(np.array(ids).flatten(), np.array(confs).flatten(), caixas):
            nome = self.nomes[int(i)]
            if classes and nome not in classes:
                continue
            achados.append((nome, float(c), tuple(int(v) for v in caixa)))
        achados.sort(key=lambda a: -a[1])
        return achados


class Rastreador:
    """Segue UM alvo. Filtro de Kalman de velocidade constante no centro da caixa.

    Estado do filtro: [cx, cy, vx, vy]. A cada quadro ele PREVE onde o alvo deve
    estar; se chegou uma deteccao perto da previsao, ele a usa para CORRIGIR; se
    nao chegou, ele segue so com a previsao -- por no maximo `max_perdidos`
    quadros. Depois disso desiste, e o alvo volta a ser "nao visto".

    Os tres numeros abaixo sao decisoes de projeto, e nao constantes da natureza:
      max_perdidos -- quantos quadros o rastreador sustenta o alvo sem ve-lo.
                      Alto: atravessa falhas do detector. Alto demais: "ve" o
                      alvo atras de uma parede.
      porta_px     -- distancia maxima entre a previsao e uma deteccao para
                      aceitar que e o mesmo alvo.
      suavizacao   -- quanto o filtro confia no modelo (movimento suave) contra a
                      medida (deteccao). Maior = trajetoria mais lisa e mais lenta
                      para reagir.
    """

    def __init__(self, max_perdidos=10, porta_px=90.0, suavizacao=4.0, trilha=40):
        self.max_perdidos = int(max_perdidos)
        self.porta_px = float(porta_px)
        self.suavizacao = float(suavizacao)
        self.trilha = collections.deque(maxlen=int(trilha))
        self.reiniciar()

    def reiniciar(self):
        self.kf = None
        self.tamanho = None            # (w, h) suavizado
        self.perdidos = 0
        self.estado = 'sem alvo'       # 'detectado' | 'previsto' | 'sem alvo'
        self.trilha.clear()

    def _novo_filtro(self, cx, cy):
        kf = cv2.KalmanFilter(4, 2)
        kf.transitionMatrix = np.array([[1, 0, 1, 0], [0, 1, 0, 1],
                                        [0, 0, 1, 0], [0, 0, 0, 1]], np.float32)
        kf.measurementMatrix = np.array([[1, 0, 0, 0], [0, 1, 0, 0]], np.float32)
        kf.processNoiseCov = np.eye(4, dtype=np.float32) * 0.05
        kf.measurementNoiseCov = np.eye(2, dtype=np.float32) * self.suavizacao
        kf.errorCovPost = np.eye(4, dtype=np.float32) * 10.0
        kf.statePost = np.array([[cx], [cy], [0], [0]], np.float32)
        return kf

    def atualizar(self, deteccoes):
        """deteccoes = [(classe, confianca, (x, y, w, h)), ...]. Devolve a caixa do alvo, ou None."""
        centros = [(x + w / 2.0, y + h / 2.0, w, h) for _, _, (x, y, w, h) in deteccoes]

        if self.kf is None:                       # ainda nao ha alvo: adota a mais confiante
            if not centros:
                self.estado = 'sem alvo'
                return None
            cx, cy, w, h = centros[0]
            self.kf = self._novo_filtro(cx, cy)
            self.tamanho = (float(w), float(h))
            self.perdidos = 0
            self.estado = 'detectado'
        else:
            previsto = self.kf.predict()
            px, py = float(previsto[0, 0]), float(previsto[1, 0])
            melhor, dist = None, self.porta_px
            for c in centros:                      # a deteccao mais proxima da previsao
                d = ((c[0] - px) ** 2 + (c[1] - py) ** 2) ** 0.5
                if d <= dist:
                    melhor, dist = c, d
            if melhor is not None:
                self.kf.correct(np.array([[melhor[0]], [melhor[1]]], np.float32))
                w0, h0 = self.tamanho
                self.tamanho = (0.7 * w0 + 0.3 * melhor[2], 0.7 * h0 + 0.3 * melhor[3])
                self.perdidos = 0
                self.estado = 'detectado'
            else:
                self.perdidos += 1
                self.estado = 'previsto'
                if self.perdidos > self.max_perdidos:
                    self.reiniciar()
                    return None

        cx = float(self.kf.statePost[0, 0]) if self.estado == 'detectado' else float(self.kf.statePre[0, 0])
        cy = float(self.kf.statePost[1, 0]) if self.estado == 'detectado' else float(self.kf.statePre[1, 0])
        w, h = self.tamanho
        self.trilha.append((int(cx), int(cy)))
        return (int(cx - w / 2), int(cy - h / 2), int(w), int(h))


VERDE, AMBAR, CINZA = (70, 220, 70), (20, 170, 250), (190, 190, 190)


def desenhar(img, caixa, trilha, estado='detectado', rotulo=''):
    """A caixa e a trilha. Verde = o detector viu; ambar = so o filtro esta sustentando."""
    cor = VERDE if estado == 'detectado' else AMBAR
    pontos = list(trilha)
    for a, b in zip(pontos, pontos[1:]):
        cv2.line(img, a, b, cor, 2, cv2.LINE_AA)
    if caixa is not None:
        x, y, w, h = caixa
        cv2.rectangle(img, (x, y), (x + w, y + h), cor, 2)
        if rotulo:
            cv2.putText(img, rotulo, (x, max(14, y - 6)), cv2.FONT_HERSHEY_SIMPLEX,
                        0.5, (0, 0, 0), 4, cv2.LINE_AA)
            cv2.putText(img, rotulo, (x, max(14, y - 6)), cv2.FONT_HERSHEY_SIMPLEX,
                        0.5, cor, 1, cv2.LINE_AA)
    return img
