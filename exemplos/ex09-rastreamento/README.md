# ex09 — detector treinado e rastreador, medidos na régua do ex05

**Usado na Aula 8.** Um detector treinado (YOLOv4-tiny) e um rastreador com filtro de Kalman, postos na **mesma régua** do [`ex05-banco-de-provas`](../ex05-banco-de-provas/index.md) — e depois dentro de um nó do ROS 2, publicando a mensagem das Aulas 4 e 5, com todos os parâmetros num arquivo YAML.

Não instala nada: quem executa o modelo é o `cv2.dnn`, do OpenCV que veio pelo apt com o ROS 2 Humble. Sem `torch`, sem `pip`, sem venv.

## O que tem aqui

| Arquivo | O que faz | Precisa de ROS 2? |
|---|---|---|
| `baixar_modelo.py` | baixa o modelo e um vídeo de teste para `~/pb-modelos/` (uma vez; cerca de 32 MB) | não |
| `medir.py` | mede o detector, e o detector com o rastreador, na régua do `ex05` | não |
| `ver.py` | roda detector e rastreador num vídeo **qualquer**, e grava a caixa e a trilha | não |
| `ex09_rastreamento/` | o pacote ROS 2: o nó `rastreador`, o YAML e o launch | sim |
| `ex09_rastreamento/ex09_rastreamento/rastreio.py` | o detector e o rastreador, em 164 linhas, sem ROS — é o que os três scripts e o nó usam | não |

Os pesos do modelo **não** ficam no repositório: são 24 MB, e são baixados com um comando. No repositório fica o que permite refazer: o nome do modelo e de onde ele veio.

## Rodar

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
[ -d "$PB_DIR/ex05-banco-de-provas" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex05-banco-de-provas "$PB_DIR/"
[ -d "$PB_DIR/ex09-rastreamento" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex09-rastreamento "$PB_DIR/"
cd "$PB_DIR/ex05-banco-de-provas" && python3 gerar_video.py
cd "$PB_DIR/ex09-rastreamento"
python3 baixar_modelo.py
python3 medir.py --video
```

**Tem de aparecer:** quatro linhas do `baixar_modelo.py` (`baixando ...` na primeira vez, `ja existe` nas seguintes); depois, em cerca de vinte segundos, dois blocos e um resumo:

| | taxa de alvo mantido | falso positivo |
|---|---|---|
| `yolo` (cru) | 32,9% (69 de 210) | 0,0% (0 de 30) |
| `yolo + rastreador` (`max_perdidos=5`) | 65,2% (137 de 210) | 16,7% (5 de 30) |

Estes são os números no **Ubuntu 22.04 com o OpenCV do apt** (4.5.4). Em outra máquina eles podem mudar em um ou dois pontos; **na mesma máquina**, rodando de novo, saem idênticos — só a linha `custo` muda. Compare com os três detectores por cor do `ex05`, na mesma cena: 66,2%, 94,8% e 100,0%.

O `--video` grava `saida_rastreador.avi` e quatro quadros em PNG. A caixa **verde** é o alvo quando o detector o viu naquele quadro; a **âmbar**, quando só o filtro o sustenta; a cinza fina é a resposta certa.

## Ler o resultado

**O detector treinado mede pior que a cor — nesta cena.** O YOLO foi treinado em fotos, e a cena do banco de provas é um desenho: ele chama o círculo vermelho de laranja, de maçã ou de bola, quando chama. Um modelo treinado reconhece o que estava nos exemplos de treino, e nada além. A pergunta que isso deixa para o seu projeto: **qual das 80 classes é o seu objeto?**

```bash
# ── Terminal B · o mesmo ──────────────────────────────
cd "$PB_DIR/ex09-rastreamento"
python3 ver.py --listar-classes
python3 ver.py
```

**Tem de aparecer:** as 80 classes numa linha; depois, em cerca de vinte e cinco segundos, o resumo do vídeo de teste (pessoas numa praça, filmadas de verdade): `deteccoes: 6.6 por quadro, em media` e `o alvo seguido: detectado em 280 quadros, sustentado pelo filtro em 19, sem alvo em 1`. No terreno em que foi treinado, o mesmo modelo acerta.

**O rastreador dobra o alvo mantido — e cobra.** Em 87 dos 240 quadros o detector não viu nada, e o filtro sustentou o alvo no lugar certo. A conta vem no falso positivo: nos quadros em que o alvo passou atrás da barra, o filtro continuou dizendo que ele estava lá. Sustentar por mais tempo aumenta as duas coisas:

| `--max-perdidos` | alvo mantido | falso positivo |
|---|---|---|
| 5 (um quarto de segundo, a 20 quadros por segundo) | 65,2% | 16,7% |
| 15 | 71,4% | 50,0% |

Quanto o **seu** alvo pode sumir, e por quanto tempo vale a pena acreditar que ele continua lá, é decisão de projeto.

## No ROS 2

O pacote usa as mensagens do `pb_interfaces` (exemplo [`ex03-interfaces`](../ex03-interfaces/index.md)), que precisa estar no workspace.

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_WS:?defina PB_USER, PB_DIR e PB_WS — o bloco está em Rodar}"
source /opt/ros/humble/setup.bash
[ -d "$PB_WS/src/pb_interfaces" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex03-interfaces/pb_interfaces "$PB_WS/src/"
[ -d "$PB_WS/src/ex09_rastreamento" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex09-rastreamento/ex09_rastreamento "$PB_WS/src/"
cd "$PB_WS"
colcon build --packages-up-to ex09_rastreamento --symlink-install
source install/setup.bash
ros2 pkg executables ex09_rastreamento
```

**Tem de aparecer:** `Summary: 2 packages finished` e a linha `ex09_rastreamento rastreador`.

```bash
# ── Terminal A · o rastreador (o launch ocupa o terminal) ──
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
source /opt/ros/humble/setup.bash
source "$PB_WS/install/setup.bash"
ros2 launch ex09_rastreamento rastreador.launch.py
```

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 topic echo /vision/deteccoes --once
ros2 param set /rastreador limiar_confianca 0.99
ros2 topic echo /vision/deteccoes --once --field total
ros2 param set /rastreador limiar_confianca 2.0
ros2 param set /rastreador limiar_confianca 0.25
ros2 param dump /rastreador
```

**Tem de aparecer:** no Terminal A, `rastreador no ar - YOLOv4-tiny, classes ['person'] -> 'pessoa' - limiar 0.25 - 5.0 Hz`; no Terminal B, a lista de detecções com `classe: pessoa` e a confiança do modelo; `Set parameter successful`; um total que cai de seis ou sete para `0` (às vezes `1`: ele varia de quadro para quadro); `Setting parameter failed: limiar_confianca tem de estar entre 0 e 1`; e o YAML do estado atual.

Os tópicos: `/vision/deteccoes` (tudo o que o detector viu, em `Deteccoes`), `/vision/alvo` (o alvo que o rastreador segue, em `Deteccao`; a confiança vale `0.0` quando só o filtro o sustenta) e `/vision/rastreamento` (o quadro anotado, se `publicar_imagem` for `true`).

## Os parâmetros

Todos em `ex09_rastreamento/config/rastreador.yaml`:

| Parâmetro | O que é | Troca com o nó no ar? |
|---|---|---|
| `limiar_confianca` | abaixo disto, a detecção é descartada | sim (entre 0 e 1) |
| `frequencia_hz` | quantos quadros por segundo o nó processa e publica | sim (entre 0,2 e 30) |
| `max_perdidos` | quantos quadros o rastreador sustenta o alvo sem detecção | sim |
| `classes_alvo` | as classes **do modelo** que valem como alvo | sim (só classes que o modelo conhece) |
| `classe_publicada` | o rótulo **do seu domínio**, que vai na mensagem | sim |
| `pasta_modelo`, `tamanho_entrada`, `video` | o modelo, a resolução de entrada da rede e a fonte | não: o nó recusa, e diz que só valem na partida |

## Levar para o seu projeto

O caminho está na [tarefa da Aula 8](../../tutoriais/tarefa-aula08-rastreamento-parametros.md): um bloco copia o `rastreio.py`, o `rastreador.py` e o YAML para o **seu** pacote, trocando o `pb_interfaces` pelo seu pacote de interfaces. O que você decide: a classe do modelo que é o seu objeto, o rótulo publicado, a fonte de vídeo, e quanto o alvo pode sumir.

## Se der errado

| Sintoma | O que fazer |
|---|---|
| `modelo nao encontrado: ...` | rode `python3 baixar_modelo.py` nesta pasta |
| `achei a regua em ..., mas falta o cena.avi` | `cd "$PB_DIR/ex05-banco-de-provas" && python3 gerar_video.py` |
| `nao achei o ex05-banco-de-provas` | copie o `ex05` (o bloco de **Rodar**), ou passe `--regua` com a pasta |
| `classe(s) que o modelo nao conhece` | veja os nomes exatos, em inglês: `python3 ver.py --listar-classes` |
| `AttributeError: module 'cv2' has no attribute 'dnn_DetectionModel'` | o seu OpenCV não é o do apt: `sudo apt install -y python3-opencv`, fora de qualquer venv |
| o download para no meio | rode `python3 baixar_modelo.py` de novo: ele retoma pelo arquivo que falta |
| `Package 'ex09_rastreamento' not found` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal, depois do build |
| os números diferem dos desta página em um ou dois pontos | é a máquina e a versão do OpenCV. Use os **seus** números, e diga em que ambiente mediu |
