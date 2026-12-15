# ex07-bringup — Bringup: um comando sobe o sistema inteiro

!!! warning "Este exemplo mudou de nome em 30/11"
    Até 30/11 ele se chamava `aula10-bringup` (pacote ROS `aula10_bringup`, agora `ex07_bringup`). O conteúdo é o mesmo. Se você já tinha copiado ou compilado com o nome antigo, veja [a tabela de nomes e o que fazer](../../recursos/nomes-dos-exemplos.md) — nada do que você fez se perde.

**Usado na Aula 10.** Este pacote é o ensaio do primeiro passo do TP3 — um `bringup.launch.py`
subindo o sistema todo — e a ferramenta que confere se a parametrização em YAML
realmente chega ao nó.

Ele sobe um sistema pequeno mas completo — dois nós próprios, o modelo do robô
(o `meu_robo_description`, do exemplo `ex06-urdf`) e um arquivo de parâmetros — e **não precisa de câmera nem de
hardware**.

## Baixar

```bash
# ── uma vez por terminal ──────────────────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

cd /tmp && rm -rf PBRoboticos_live_prof_dacio && \
  git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git && \
  cp -r PBRoboticos_live_prof_dacio/exemplos/ex07-bringup/ex07_bringup "$PB_WS/src/" && \
  cd "$PB_WS" && colcon build --packages-select ex07_bringup && \
  source install/setup.bash
```

O `conferir-params.py` roda solto, sem compilar nada:

```bash
python3 /tmp/PBRoboticos_live_prof_dacio/exemplos/ex07-bringup/conferir-params.py --help
```

## Rodar

```bash
ros2 launch ex07_bringup bringup.launch.py
```

Se você ainda não compilou o `meu_robo_description` (exemplo `ex06-urdf`), suba sem o modelo:

```bash
ros2 launch ex07_bringup bringup.launch.py modelo:=false
```

## O que tem dentro

| Arquivo | Papel |
|---|---|
| `launch/bringup.launch.py` | compõe o sistema: inclui a percepção e sobe o modelo do robô |
| `launch/percepcao.launch.py` | o subsistema, feito para ser incluído |
| `config/sistema.yaml` | parâmetros que **chegam** (usa o curinga `/**`) |
| `config/sistema-armadilha.yaml` | parâmetros que **não chegam** — é o exercício |
| `ex07_bringup/detector.py` | publica achados sintéticos; imprime os parâmetros que recebeu |
| `ex07_bringup/supervisor.py` | mede a taxa recebida e diz se o sistema está vivo |
| `conferir-params.py` | confere o YAML contra os nomes reais dos nós, sem ROS 2 |
| `modelo-bringup.launch.py` | o esqueleto do launch do **seu** projeto: os seus nós, e o mundo incluído |
| `registrar-launch.py` | ajusta o `setup.py` de um pacote para instalar `launch/` e `config/` |

## As três verificações

**Um launch que sobe sem erro não é um launch que funciona.** Subir é o que o
launch faz; funcionar é outra afirmação, e ela precisa de prova. São três:

```bash
ros2 launch ex07_bringup bringup.launch.py --show-args   # 1. o que dá para configurar
ros2 node list                                             # 2. quem realmente subiu
ros2 param dump /percepcao/detector                        # 3. com que valores
```

A terceira é a que quase ninguém faz, e é a que pega o erro a seguir.

## O exercício: o YAML que ninguém lê

Suba o sistema com o arquivo defeituoso:

```bash
ros2 launch ex07_bringup bringup.launch.py \
  params:=$(ros2 pkg prefix ex07_bringup)/share/ex07_bringup/config/sistema-armadilha.yaml
```

O `sistema-armadilha.yaml` pede `taxa_hz: 9.0` e `classe: NUNCA_APARECE`. Agora
olhe o que o nó diz que recebeu, no próprio log de subida, e confirme:

```bash
ros2 param get /percepcao/detector taxa_hz     # 2.0 — o padrão do código
ros2 param get /percepcao/detector classe      # objeto — o padrão do código
```

**Nenhum erro foi impresso em lugar nenhum.** O launch subiu, os nós subiram, o
arquivo foi lido, e os valores foram descartados em silêncio.

A causa: a chave do YAML é `detector:`, que significa o nó `/detector`, na raiz.
O launch empurrou o nó para `/percepcao/detector`. Os nomes não casam, e a regra
do ROS 2 é ignorar o que não casa — sem avisar.

O `conferir-params.py` diz isso antes de você perder a tarde:

```bash
ros2 node list | python3 conferir-params.py \
  $(ros2 pkg prefix ex07_bringup)/share/ex07_bringup/config/sistema-armadilha.yaml -
```

As duas curas são trocar a chave por `/percepcao/detector:` ou usar `/**:`.
Prefira o curinga: ele sobrevive à mudança de namespace, e mudar namespace é
exatamente o que você vai fazer quando o sistema crescer.

## O launch do seu projeto

O `modelo-bringup.launch.py` é o ponto de partida do `bringup.launch.py` do **seu** pacote. Ele
tem duas partes: uma lista com os **seus** nós, e um `IncludeLaunchDescription` que traz o
mundo do [`ex08-mundo`](../ex08-mundo/index.md) — o subsistema que você troca por um
simulador mais tarde, sem mexer no resto.

```python
NOS = [
    ('rastreador', True),        # (executável, recebe o YAML?)
    ('servidor_acao', False),
]
```

O passo a passo — copiar, ajustar a lista, compilar, subir e provar — é a
[tarefa da Aula 10](../../tutoriais/tarefa-aula10-bringup-mundo-tf.md).

Um launch só é encontrado pelo `ros2 launch <pacote> <arquivo>` se o `setup.py` do pacote
**instalar** a pasta `launch/`. O `registrar-launch.py` faz esse ajuste, guardando o original
em `setup.py.antes`. Se o seu `setup.py` tiver um formato que ele não reconhece, o ajuste à
mão são dois `import` no topo e duas linhas dentro de `data_files`:

```python
import os
from glob import glob
# ... e, dentro de data_files=[ ... ], depois da linha do package.xml:
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
```

Um detalhe que o modelo já resolve, e que vale conhecer: **argumento de launch é global**.
O launch do mundo tem um argumento chamado `params`; se o seu bringup declarasse outro
`params`, os dois virariam um só, e um dos YAML deixaria de chegar — sem erro. Por isso o
argumento do modelo se chama `config`.

## Sobre ordem: nada espera nada

Repare na subida. O `supervisor` quase sempre nasce antes do `detector` e passa
alguns segundos avisando que não recebeu dado — e então se recupera sozinho.

Isso é o comportamento correto. Em ROS 2 o grafo é **descoberto**, não montado
em ordem: o launch dispara todos os processos e segue em frente. Um nó que só
funciona se subir depois de outro vai quebrar no dia em que a máquina estiver
mais lenta, e esse dia sempre chega — costuma ser o da apresentação.

A regra prática: **o nó tolera a ausência do outro**. Se você acha que precisa
de ordem de subida, quase sempre precisa de um nó mais tolerante.

## Socorro rápido

| Sintoma | Causa provável |
|---|---|
| `Package 'ex07_bringup' not found` | terminal sem `source install/setup.bash` |
| `package 'meu_robo_description' not found` | suba com `modelo:=false`, ou compile o `meu_robo_description` (exemplo `ex06-urdf`) |
| o YAML não muda nada | a chave não casa com o nome do nó — rode o `conferir-params.py` |
| `ros2 param get` diz `Node not found` | nome errado; use o que o `ros2 node list` imprime |
| supervisor só reclama, nunca recebe | o detector morreu; olhe o log dele, ou `ros2 topic list` |
| `libexec directory ... does not exist` | `setup.cfg` com o nome antigo do pacote |
