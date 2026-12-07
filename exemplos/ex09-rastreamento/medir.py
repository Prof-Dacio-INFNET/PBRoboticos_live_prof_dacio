#!/usr/bin/env python3
"""Poe o detector treinado -- e depois o rastreador -- na MESMA regua do ex05.

    python3 medir.py                       # yolo cru, e yolo + rastreador
    python3 medir.py --limiar 0.15         # outro limiar de confianca
    python3 medir.py --max-perdidos 15     # o rastreador sustenta o alvo por mais quadros
    python3 medir.py --video               # + gera saida_rastreador.avi (caixa e trilha)

A regua nao muda: o mesmo cena.avi, o mesmo rotulos.csv, o mesmo IoU >= 0.5 --
as funcoes vem do proprio ex05-banco-de-provas. So o detector e outro. E por
isso que o numero daqui pode ser comparado com os 66,2% / 94,8% / 100,0% de la.

O YOLO nao conhece "circulo vermelho": ele foi treinado em fotos. Na cena
gerada ele chama o alvo de laranja, maca ou bola -- quando chama. Essas tres
classes sao o "alvo" deste exemplo (--classes). No SEU projeto, a pergunta e a
mesma: qual classe do modelo e o seu objeto?
"""
import argparse
import os
import statistics
import sys
import time

import cv2

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'ex09_rastreamento', 'ex09_rastreamento'))
import rastreio  # noqa: E402


def achar_regua(caminho):
    candidatos = [caminho] if caminho else [
        os.path.join(AQUI, '..', 'ex05-banco-de-provas'),
        os.path.join(os.environ.get('PB_DIR', ''), 'ex05-banco-de-provas'),
    ]
    sem_video = None
    for c in candidatos:
        if c and os.path.exists(os.path.join(c, 'avaliar.py')):
            if os.path.exists(os.path.join(c, 'cena.avi')):
                return os.path.abspath(c)
            sem_video = c
    if sem_video:
        sys.exit("achei a regua em %s, mas falta o cena.avi -- rode 'python3 gerar_video.py' la" % os.path.abspath(sem_video))
    sys.exit('nao achei o ex05-banco-de-provas (a regua). Passe o caminho: --regua <pasta>')


def medir(nome, caixas, rotulos, avaliar):
    """caixas[k] = caixa devolvida no quadro k (ou None). Imprime no formato do ex05."""
    por_trecho = {t[0]: {'presente': 0, 'acerto': 0, 'ausente': 0, 'fp': 0} for t in avaliar.TRECHOS}
    for k, caixa in enumerate(caixas):
        verdade = rotulos.get(k)
        d = por_trecho[next(t[0] for t in avaliar.TRECHOS if t[1] <= k < t[2])]
        if verdade is not None:
            d['presente'] += 1
            d['acerto'] += avaliar.iou(caixa, verdade) >= avaliar.IOU_MIN
        else:
            d['ausente'] += 1
            d['fp'] += caixa is not None
    presente = sum(d['presente'] for d in por_trecho.values())
    ausente = sum(d['ausente'] for d in por_trecho.values())
    acerto = sum(d['acerto'] for d in por_trecho.values())
    fp = sum(d['fp'] for d in por_trecho.values())
    print('\n=== %s ===' % nome)
    print('  taxa de alvo mantido : %5.1f%%   (%d de %d quadros com alvo)'
          % (100.0 * acerto / max(presente, 1), acerto, presente))
    print('  falso positivo       : %5.1f%%   (%d de %d quadros SEM alvo)'
          % (100.0 * fp / max(ausente, 1), fp, ausente))
    print('  --- por trecho ---')
    for nome_t, d in por_trecho.items():
        if d['presente']:
            print('    %-20s %5.1f%% mantido' % (nome_t, 100.0 * d['acerto'] / d['presente']))
        else:
            print('    %-20s alvo ausente; %d falso(s) positivo(s) em %d' % (nome_t, d['fp'], d['ausente']))
    return 100.0 * acerto / max(presente, 1), 100.0 * fp / max(ausente, 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--regua', default='', help='pasta do ex05-banco-de-provas')
    ap.add_argument('--limiar', type=float, default=0.25, help='limiar de confianca do YOLO')
    ap.add_argument('--max-perdidos', type=int, default=5, help='quadros que o rastreador sustenta sem deteccao')
    ap.add_argument('--classes', default='orange,apple,sports ball', help='classes do COCO que valem como alvo')
    ap.add_argument('--video', action='store_true', help='gera saida_rastreador.avi')
    a = ap.parse_args()

    regua = achar_regua(a.regua)
    sys.path.insert(0, regua)
    import avaliar  # a regua do ex05, sem copia
    rotulos = avaliar.carregar_rotulos(os.path.join(regua, 'rotulos.csv'))
    classes = {c.strip() for c in a.classes.split(',') if c.strip()}

    detector = rastreio.DetectorYolo(limiar=a.limiar)
    cap = cv2.VideoCapture(os.path.join(regua, 'cena.avi'))
    quadros, deteccoes, tempos = [], [], []
    while True:
        ok, img = cap.read()
        if not ok:
            break
        t0 = time.perf_counter()                       # janela cronometrada: so o detector
        achados = detector.detectar(img, classes)
        tempos.append((time.perf_counter() - t0) * 1000.0)
        deteccoes.append(achados)
        if a.video:
            quadros.append(img)
    cap.release()

    print('regua    : %s' % regua)
    print('detector : YOLOv4-tiny (COCO) pelo cv2.dnn, OpenCV %s' % cv2.__version__)
    print('alvo     : classes %s   limiar de confianca %.2f' % (sorted(classes), a.limiar))
    ms = statistics.median(tempos[5:] or tempos)
    print('custo    : %.0f ms por quadro (mediana) -> cerca de %.0f quadros por segundo nesta maquina' % (ms, 1000.0 / ms))

    cru = [d[0][2] if d else None for d in deteccoes]
    m0, f0 = medir('yolo (cru: a deteccao mais confiante de cada quadro)', cru, rotulos, avaliar)

    rast = rastreio.Rastreador(max_perdidos=a.max_perdidos)
    seguido, estados, trilhas = [], [], []
    for d in deteccoes:
        seguido.append(rast.atualizar(d))
        estados.append(rast.estado)
        trilhas.append(list(rast.trilha))
    m1, f1 = medir('yolo + rastreador (filtro de Kalman, max_perdidos=%d)' % a.max_perdidos, seguido, rotulos, avaliar)

    print('\n=== o que o rastreador comprou, e o que ele cobrou ===')
    print('  alvo mantido   : %5.1f%% -> %5.1f%%' % (m0, m1))
    print('  falso positivo : %5.1f%% -> %5.1f%%' % (f0, f1))
    print('  quadros sustentados so pelo filtro (sem deteccao): %d de %d' % (estados.count('previsto'), len(estados)))

    if a.video:
        l, alt = quadros[0].shape[1], quadros[0].shape[0]
        saida = cv2.VideoWriter('saida_rastreador.avi', cv2.VideoWriter_fourcc(*'MJPG'), 20, (l, alt))
        for k, img in enumerate(quadros):
            verdade = rotulos.get(k)
            if verdade is not None:
                x, y, w, h = verdade
                cv2.rectangle(img, (x, y), (x + w, y + h), (150, 150, 150), 1)
            rastreio.desenhar(img, seguido[k], trilhas[k], estados[k],
                              'alvo (%s)' % estados[k] if seguido[k] else '')
            saida.write(img)
            if k in (45, 75, 120, 200):
                cv2.imwrite('saida_rastreador_%03d.png' % k, img)
        saida.release()
        print('\nvideo: saida_rastreador.avi   (verde = o detector viu; ambar = so o filtro; cinza = a verdade)')
        print('quadros soltos: saida_rastreador_045.png, _075.png, _120.png, _200.png')


if __name__ == '__main__':
    main()
