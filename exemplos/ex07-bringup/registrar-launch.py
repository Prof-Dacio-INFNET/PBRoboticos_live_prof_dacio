#!/usr/bin/env python3
"""Faz o `setup.py` de um pacote Python instalar a pasta launch/ e a pasta config/.

    python3 registrar-launch.py "$PB_WS/src/$PB_PKG"      # a pasta do SEU pacote

Sem isto, `ros2 launch o_seu_pacote bringup.launch.py` responde "file
'bringup.launch.py' was not found in the share directory": o arquivo existe na
pasta do pacote, mas o `colcon build` so instala o que o `data_files` manda.

O que ele faz, e so isto:
  - garante `import os` e `from glob import glob` no topo;
  - tira do `data_files` as linhas que instalam arquivos de launch/ ou config/
    um a um, e poe no lugar duas linhas que instalam a pasta inteira.
Ele guarda uma copia (`setup.py.antes`) na primeira vez, e pode ser repetido:
na segunda vez nao muda nada. Nao precisa de ROS 2.
"""
import os
import re
import sys

LINHAS = [
    "        (os.path.join('share', {nome}, 'launch'), glob('launch/*.launch.py')),",
    "        (os.path.join('share', {nome}, 'config'), glob('config/*.yaml')),",
]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pasta = os.path.abspath(os.path.expanduser(sys.argv[1]))
    caminho = os.path.join(pasta, 'setup.py')
    if not os.path.exists(caminho):
        sys.exit('nao achei %s -- o argumento e a pasta do pacote (a que tem o setup.py)' % caminho)
    texto = open(caminho, encoding='utf-8').read()
    if "glob('launch/*.launch.py')" in texto and "glob('config/*.yaml')" in texto:
        print('nada a fazer: %s ja instala launch/ e config/ inteiras' % caminho)
        return

    nome = 'package_name' if re.search(r'^package_name\s*=', texto, re.M) else None
    if nome is None:
        m = re.search(r"name\s*=\s*['\"]([A-Za-z0-9_]+)['\"]", texto)
        if not m:
            sys.exit('nao reconheci o nome do pacote em %s -- edite o data_files a mao (o README mostra as duas linhas)' % caminho)
        nome = repr(m.group(1))

    linhas = texto.split('\n')
    # a linha que instala o package.xml existe em todo pacote: as novas entram depois dela
    ancora = next((i for i, l in enumerate(linhas) if 'package.xml' in l and '(' in l), None)
    if ancora is None:
        sys.exit('nao achei a linha do package.xml no data_files de %s -- edite a mao (o README mostra as duas linhas)' % caminho)

    # entradas antigas de launch/ e config/ (as que listam arquivo por arquivo) saem
    antiga = re.compile(r"""^\s*\(.*['"/](launch|config)['"]?\s*[,)].*\[.*\]\s*\)\s*,?\s*$""")
    novas, tiradas = [], []
    for i, l in enumerate(linhas):
        if i != ancora and antiga.match(l) and 'glob(' not in l:
            tiradas.append(l.strip())
            continue
        novas.append(l)
        if i == ancora:
            if not l.rstrip().endswith(','):
                novas[-1] = l.rstrip() + ','
            novas.extend(x.format(nome=nome) for x in LINHAS)
    texto = '\n'.join(novas)

    cabecalho = []
    if not re.search(r'^import os\b', texto, re.M):
        cabecalho.append('import os')
    if not re.search(r'^from glob import glob\b', texto, re.M):
        cabecalho.append('from glob import glob')
    if cabecalho:
        texto = '\n'.join(cabecalho) + '\n' + texto

    try:
        compile(texto, caminho, 'exec')
    except SyntaxError as e:
        sys.exit('a alteracao deixaria o setup.py invalido (%s) -- nada foi gravado; edite a mao' % e)
    copia = caminho + '.antes'
    if not os.path.exists(copia):
        open(copia, 'w', encoding='utf-8').write(open(caminho, encoding='utf-8').read())
    open(caminho, 'w', encoding='utf-8').write(texto)
    print('alterado: %s  (copia do original em setup.py.antes)' % caminho)
    for t in tiradas:
        print('  saiu : %s' % t)
    for x in LINHAS:
        print('  entra: %s' % x.format(nome=nome).strip())


if __name__ == '__main__':
    main()
