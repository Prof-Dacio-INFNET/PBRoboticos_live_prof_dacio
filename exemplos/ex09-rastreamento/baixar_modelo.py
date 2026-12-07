#!/usr/bin/env python3
"""Baixa o YOLOv4-tiny (configuracao, pesos e nomes das classes) e um video de amostra.

    python3 baixar_modelo.py          # -> ~/pb-modelos/

Fica FORA do seu repositorio, de proposito: os pesos tem 24 MB e nao se
commita modelo. O que vai para o repositorio e o NOME do modelo e de onde ele
veio -- e isto esta escrito aqui embaixo.

  modelo : YOLOv4-tiny, treinado no conjunto COCO (80 classes)
  origem : https://github.com/AlexeyAB/darknet (configuracao e pesos oficiais)
  video  : vtest.avi, das amostras do OpenCV (pessoas andando numa praca)
"""
import os
import sys
import urllib.request

PASTA = os.path.expanduser('~/pb-modelos')
ARQUIVOS = [
    ('yolov4-tiny.cfg', 'https://raw.githubusercontent.com/AlexeyAB/darknet/master/cfg/yolov4-tiny.cfg', 3_000),
    ('yolov4-tiny.weights', 'https://github.com/AlexeyAB/darknet/releases/download/yolov4/yolov4-tiny.weights', 24_000_000),
    ('coco.names', 'https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/coco.names', 600),
    ('vtest.avi', 'https://raw.githubusercontent.com/opencv/opencv/4.x/samples/data/vtest.avi', 8_000_000),
]


def main():
    os.makedirs(PASTA, exist_ok=True)
    for nome, url, minimo in ARQUIVOS:
        destino = os.path.join(PASTA, nome)
        if os.path.exists(destino) and os.path.getsize(destino) >= minimo:
            print('ja existe   %-22s %9d bytes' % (nome, os.path.getsize(destino)))
            continue
        print('baixando    %-22s ...' % nome, end=' ', flush=True)
        try:
            urllib.request.urlretrieve(url, destino + '.parte')
        except Exception as e:
            sys.exit('\nfalhou: %s\n  %s\nConfira a rede e rode de novo (o que ja baixou nao e baixado outra vez).' % (e, url))
        if os.path.getsize(destino + '.parte') < minimo:
            sys.exit('\narquivo incompleto: %s -- rode de novo.' % nome)
        os.replace(destino + '.parte', destino)
        print('%9d bytes' % os.path.getsize(destino))
    print('modelo e video em', PASTA)


if __name__ == '__main__':
    main()
