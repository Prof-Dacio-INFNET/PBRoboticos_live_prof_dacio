#!/usr/bin/env python3
"""Roda o detector e o rastreador num video QUALQUER e grava a caixa e a trilha.

    python3 ver.py                                   # ~/pb-modelos/vtest.avi, classe 'person'
    python3 ver.py --video meu.mp4 --classes cup     # o SEU video, a SUA classe
    python3 ver.py --listar-classes                  # as 80 classes que o modelo conhece
    python3 ver.py --quadros 150                     # so os primeiros 150 quadros

Saidas: saida_ver.avi (o video anotado) e tres quadros soltos em PNG, para o
relatorio. Verde = o detector viu neste quadro; ambar = so o filtro esta
sustentando o alvo. Sem rotulo nao ha metrica: este script MOSTRA, o medir.py MEDE.
"""
import argparse
import collections
import os
import sys

import cv2

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'ex09_rastreamento', 'ex09_rastreamento'))
import rastreio  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--video', default=os.path.join(rastreio.PASTA_MODELO, 'vtest.avi'))
    ap.add_argument('--classes', default='person', help='classes do COCO que valem como alvo')
    ap.add_argument('--limiar', type=float, default=0.25)
    ap.add_argument('--max-perdidos', type=int, default=10)
    ap.add_argument('--quadros', type=int, default=300, help='quantos quadros processar (0 = todos)')
    ap.add_argument('--listar-classes', action='store_true')
    a = ap.parse_args()

    detector = rastreio.DetectorYolo(limiar=a.limiar)
    if a.listar_classes:
        print(', '.join(detector.nomes))
        return
    classes = {c.strip() for c in a.classes.split(',') if c.strip()}
    desconhecidas = classes - set(detector.nomes)
    if desconhecidas:
        sys.exit("classe(s) que o modelo nao conhece: %s -- veja 'python3 ver.py --listar-classes'" % sorted(desconhecidas))

    cap = cv2.VideoCapture(a.video)
    if not cap.isOpened():
        sys.exit("nao abri o video %s -- rode 'python3 baixar_modelo.py', ou passe --video" % a.video)
    l, alt = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    saida = cv2.VideoWriter('saida_ver.avi', cv2.VideoWriter_fourcc(*'MJPG'), cap.get(cv2.CAP_PROP_FPS) or 10, (l, alt))
    rast = rastreio.Rastreador(max_perdidos=a.max_perdidos, trilha=80)
    estados = collections.Counter()
    k = n_det = 0
    while True:
        ok, img = cap.read()
        if not ok or (a.quadros and k >= a.quadros):
            break
        achados = detector.detectar(img, classes)
        n_det += len(achados)
        caixa = rast.atualizar(achados)
        estados[rast.estado] += 1
        for _, _, (x, y, w, h) in achados:                 # todas as deteccoes, em cinza fino
            cv2.rectangle(img, (x, y), (x + w, y + h), rastreio.CINZA, 1)
        rastreio.desenhar(img, caixa, rast.trilha, rast.estado, 'alvo (%s)' % rast.estado if caixa else '')
        saida.write(img)
        if a.quadros and k in (a.quadros // 4, a.quadros // 2, 3 * a.quadros // 4):
            cv2.imwrite('saida_ver_%03d.png' % k, img)
        k += 1
    cap.release()
    saida.release()
    print('video    : %s (%dx%d), %d quadros processados' % (a.video, l, alt, k))
    print('alvo     : classes %s   limiar %.2f   max_perdidos %d' % (sorted(classes), a.limiar, a.max_perdidos))
    print('deteccoes: %.1f por quadro, em media' % (n_det / max(k, 1)))
    print('o alvo seguido: detectado em %d quadros, sustentado pelo filtro em %d, sem alvo em %d'
          % (estados['detectado'], estados['previsto'], estados['sem alvo']))
    print('saida    : saida_ver.avi, e tres quadros em saida_ver_*.png')


if __name__ == '__main__':
    main()
