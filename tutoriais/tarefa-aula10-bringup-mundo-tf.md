---
titulo: "Tarefa da Aula 10 — o seu projeto sobe com um comando, com o mundo e a árvore de TF"
aula: 10
etapa: 6
data_aula: 2027-01-25
prazo: 2027-01-31
obrigatoria: true
vira_no_tp: "TP3 — o launch do sistema inteiro, o cenário e a árvore de TF"
---

# Tarefa da Aula 10 — o seu projeto sobe com um comando, com o mundo e a árvore de TF

**Publicada em 14/12/2026, com o roteiro do recesso · prazo domingo 31/01/2027, 23h59 · push na `dev`**

!!! tip "Dá para fazer no recesso"
    Esta tarefa é a continuação natural da [trilha B do roteiro do recesso](roteiro-recesso.md#trilha-b-adiantar-opcional): quem fez a trilha chega aqui com os exemplos já rodados. Ela **não** depende da aula de 25/01 — a aula demonstra o mesmo caminho.

## Cenas dos últimos episódios

Até o TP2 o seu sistema **percebe** (o detector, o rastreador) e **decide** (a ação, com feedback e cancelamento), parado, e cada nó sobe num terminal. Na Aula 10 três coisas entram: um **launch** que sobe tudo com um comando; um **mundo** que produz `/scan` e `/odom`, no lugar do simulador; e a **árvore de TF**, que cresce duas arestas para cima — `odom` e `map`. A [página da Aula 10](../aulas/etapa06-aula10/index.md) tem tudo isso, com os comandos.

## As quatro perguntas

**O que fazer.** O **seu** projeto sobe inteiro com um `ros2 launch` — os seus nós, um mundo publicando `/scan` e `/odom`, e uma árvore de TF **só**, de `map` até os seus sensores.

**O que usar.** O modelo de launch do exemplo [`ex07-bringup`](../exemplos/ex07-bringup/index.md), copiado para o **seu** pacote pelo bloco do passo 1; o mundo mínimo do [`ex08-mundo`](../exemplos/ex08-mundo/index.md); e o URDF que você fez no TP2.

**Como adequar ao seu projeto.** Três decisões: **quais nós** sobem com o sistema; **que cenário** o seu robô percorre (um armazém não é uma estufa); e **que nomes** têm os quadros dos seus sensores.

**Como saber que terminou.** Com **um** launch no ar: `ros2 node list` mostra os seus nós e os do mundo; `/scan` publica a 5 Hz; e o `frames.pdf` desenha uma árvore só, com `map` na raiz. As três provas ficam em `docs/evidencias/tp3/`. O passo 7 confere.

## 1. Traga o mundo, e o esqueleto do launch

Um nome, no primeiro bloco: o pacote dos **seus** nós. O bloco copia o mundo mínimo (e o modelo do robô, se você ainda não o tem) para o seu workspace, cria o `launch/bringup.launch.py` no seu pacote a partir do modelo, e ajusta o `setup.py` para que a pasta `launch/` e a pasta `config/` sejam instaladas. Ele pode ser repetido: não sobrescreve o que você já editou.

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
export PB_PKG=visao_pomar                  # ← troque: o pacote dos SEUS nós
source /opt/ros/humble/setup.bash

cd "$PB_DIR" && git checkout dev
rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
E=/tmp/PBRoboticos_live_prof_dacio/exemplos
ls "$PB_WS/src/$PB_PKG/setup.py"
[ -d "$PB_WS/src/ex08_mundo" ] || cp -r "$E/ex08-mundo/ex08_mundo" "$PB_WS/src/"
[ -d "$PB_WS/src/meu_robo_description" ] || cp -r "$E/ex06-urdf/meu_robo_description" "$PB_WS/src/"
cd "$PB_WS/src/$PB_PKG"
mkdir -p launch config
[ -e launch/bringup.launch.py ] || sed "s/PACOTE_DO_PROJETO/$PB_PKG/g" "$E/ex07-bringup/modelo-bringup.launch.py" > launch/bringup.launch.py
python3 "$E/ex07-bringup/registrar-launch.py" "$PB_WS/src/$PB_PKG"
grep -n "glob(" setup.py
ls launch config
```

**Tem de aparecer:** o caminho do `setup.py` do seu pacote (se der `No such file`, o nome em `PB_PKG` está errado: `ls "$PB_WS/src"` mostra os seus pacotes); `alterado: ... setup.py`, com as duas linhas que **entram** (e, se o seu `setup.py` instalava arquivos de `launch/` ou `config/` um a um, as que **saem**); as duas linhas com `glob(`; e, nas pastas, o `bringup.launch.py` e os seus YAML.

O `registrar-launch.py` guarda o original em `setup.py.antes`. Se ele disser `edite a mao`, o seu `setup.py` tem um formato que ele não reconhece: as duas linhas a acrescentar no `data_files` estão no [README do `ex07-bringup`](../exemplos/ex07-bringup/index.md#o-launch-do-seu-projeto).

## 2. Diga ao launch quais são os seus nós, e compile

Abra `ros2_ws/src/<o seu pacote>/launch/bringup.launch.py` e confira a lista `NOS`, no começo do arquivo:

```python
NOS = [
    ('rastreador', True),        # (executável, recebe o YAML?)
    ('servidor_acao', False),
]
```

Cada linha é um executável **do seu pacote** — os nomes são os que o bloco abaixo imprime. **Apague a linha do que o seu projeto não tem** (se você não chegou ao rastreador no TP2, tire a primeira), e acrescente a do que ele tem a mais. O `True` diz que o nó recebe o arquivo de parâmetros (`config/rastreador.yaml`, por padrão).

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_PKG:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
cd "$PB_WS"
colcon build --packages-up-to "$PB_PKG" ex08_mundo meu_robo_description --symlink-install
source install/setup.bash
ros2 pkg executables "$PB_PKG"
ros2 launch "$PB_PKG" bringup.launch.py --show-args
```

**Tem de aparecer:** `Summary: ... packages finished`; os executáveis do seu pacote (é desta lista que saem os nomes de `NOS`); e os argumentos do launch — `config`, `mundo` e `deriva`, que são os seus, e mais abaixo `params`, `modelo` e `rviz`, que vieram **do launch do mundo**, incluído pelo seu.

## 3. Suba — e prove que subiu

**Um launch que sobe sem erro não é um launch que funciona.** Subir é o que o launch faz; funcionar é outra afirmação, e ela precisa de prova.

```bash
# ── Terminal A · o SEU sistema inteiro (o launch ocupa o terminal) ──
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
export PB_PKG=visao_pomar                  # ← troque: o pacote dos SEUS nós
source /opt/ros/humble/setup.bash
source "$PB_WS/install/setup.bash"
ros2 launch "$PB_PKG" bringup.launch.py
```

**Tem de aparecer:** uma linha `process started with pid` para cada processo — o `mundo`, o `piloto`, dois `static_transform_publisher`, o `robot_state_publisher` e os **seus** nós —, e as linhas de cada um dizendo que está no ar. O aviso `Old-style arguments are deprecated` é inofensivo.

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_PKG:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
mkdir -p "$PB_DIR/docs/evidencias/tp3"
r() { echo "\$ $*"; "$@"; }
ros2 node list > /dev/null; sleep 2          # acorda a descoberta: a primeira consulta pode vir vazia
{
  r ros2 node list
  r timeout 6 ros2 topic hz /scan
  r timeout 6 ros2 topic hz /odom
  r ros2 topic list
} 2>&1 | tee "$PB_DIR/docs/evidencias/tp3/bringup.txt"
```

**Tem de aparecer:** na lista de nós, `/mundo`, `/piloto`, `/map_para_odom`, `/base_para_laser`, `/robot_state_publisher` **e os seus**; `average rate: 5.0` no `/scan` e `20.0` no `/odom` (perto disso); e, na lista de tópicos, `/scan`, `/odom`, `/tf`, `/tf_static`, `/cmd_vel`, `/deriva` e os tópicos dos seus nós. Se `ros2 node list` vier vazio logo depois de subir, espere dois segundos e repita.

Um nó seu morreu na subida? O erro está no Terminal A, logo acima do `process has died`. Os três mais comuns estão em [Se der errado](#se-der-errado).

## 4. A árvore de TF: uma só, de `map` até os sensores

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_DIR:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
cd "$PB_DIR/docs/evidencias/tp3"
ros2 run tf2_tools view_frames -o frames
grep -o '"[a-z_0-9]*" -> "[a-z_0-9]*"' frames.gv | tee arvore-tf.txt
timeout 4 ros2 run tf2_ros tf2_echo map camera_link | tail -8
```

**Tem de aparecer:** `Listening to tf data for 5.0 seconds...`, e os arquivos `frames.pdf` e `frames.gv`; as arestas — com o robô do exemplo, **seis**: `map → odom`, `odom → base_footprint`, `base_footprint → base_link`, `base_footprint → laser_frame`, `base_link → mastro`, `mastro → camera_link` —; e a transformação de `map` até a câmera, com a translação mudando a cada segundo (o robô anda).

O `-o frames` dá o nome ao arquivo; sem ele, o `view_frames` do Humble grava `frames_<data>_<hora>.pdf`.

Abra o `frames.pdf` (no WSL2: `explorer.exe frames.pdf`). **É uma árvore só?** Duas árvores separadas significam que falta uma aresta ligando as partes; um quadro solto é um sensor sem transformada. E saiba dizer **quem publica cada aresta** — é metade do que se confere:

| Aresta | Quem publica | O que ela diz |
|---|---|---|
| `map → odom` | hoje, um `static_transform_publisher` — **um substituto provisório** | a correção do erro acumulado da odometria. Hoje vale zero: o robô acredita na própria odometria |
| `odom → base_footprint` | o nó `mundo`, integrando a odometria | onde o robô **acha** que está |
| `base_footprint → base_link → … → camera_link` | o `robot_state_publisher`, lendo o seu URDF | onde cada peça está, em relação à base |
| `base_footprint → laser_frame` | um `static_transform_publisher` | onde o laser está: ele não se mexe em relação à base |

## 5. A deriva: o número que cresce

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_DIR:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
r() { echo "\$ $*"; "$@"; }
{
  r ros2 topic echo /deriva --once --field data
  sleep 25
  r ros2 topic echo /deriva --once --field data
  sleep 25
  r ros2 topic echo /deriva --once --field data
  r python3 -m ex08_mundo.simular --deriva 3 --quieto --saida "$PB_DIR/docs/evidencias/tp3/com-deriva.png"
  r python3 -m ex08_mundo.simular --deriva 0 --quieto --saida "$PB_DIR/docs/evidencias/tp3/sem-deriva.png"
} 2>&1 | tee "$PB_DIR/docs/evidencias/tp3/deriva.txt"
```

**Tem de aparecer:** três leituras de `/deriva`, em metros — a distância entre onde o robô **está** e onde a odometria **acha** que ele está. Elas **oscilam** (um giro pode reaproximar as duas poses por acaso), mas não voltam a zero, e num minuto passam de meio metro. Depois, as duas simulações de 90 segundos, sem ROS: com 3% de erro, `deriva final : 0.57 m` e `deriva maxima : 1.01 m` em 28,4 m percorridos; com 0%, zero. Nas figuras, a linha cinza é a verdade, e a vermelha, a odometria.

Esse erro **não é ruído**: é viés. Ruído se cancela com repetição; viés entra na conta sempre com o mesmo sinal, e cresce com a distância. Por isso nenhum filtro sobre `/odom` conserta — e é por isso que existe o SLAM, que é o assunto da aula seguinte: ele mede o erro contra as paredes, e publica a correção como `map → odom`.

Depois: `Ctrl+C` no Terminal A.

## 6. Adapte: o cenário, os nós, os quadros

**O cenário.** O mundo do exemplo tem 12 × 8 metros, duas salas ligadas por uma porta e três obstáculos. O seu deve se parecer com o lugar onde o seu robô trabalharia: um armazém tem corredores longos; uma estufa tem fileiras; uma garagem tem colunas. Edite a função `_construir`, em `ros2_ws/src/ex08_mundo/ex08_mundo/mapa.py`: paredes são retângulos (`self._retangulo(x0, y0, x1, y1)`, em metros), e obstáculos redondos são círculos (`self._circulo(cx, cy, raio)`). Mantenha **duas salas, ou mais, e algum obstáculo** — é o que faz o cenário servir para o mapeamento. Confira sem subir nada:

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_DIR:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
python3 -m ex08_mundo.simular --quieto --saida "$PB_DIR/docs/evidencias/tp3/cenario.png"
```

**Tem de aparecer:** `colisoes      : nenhuma`, a distância percorrida, e o arquivo `cenario.png` com o **seu** mundo e a trajetória. Se aparecer colisão, ou o robô não sair do lugar, a pose inicial (`pose_inicial`, em `ros2_ws/src/ex08_mundo/config/mundo.yaml`) caiu dentro de uma parede: mude-a para um ponto livre.

**Os nós.** A lista `NOS` do seu `bringup.launch.py` é a do passo 2. Se o seu projeto tem mais de um arquivo de parâmetros, o argumento `config` aceita outro caminho: `config:=/caminho/do/outro.yaml`.

**Os quadros.** O `camera_link` vem do seu URDF, feito no TP2 — o launch do mundo usa o pacote `meu_robo_description` que está no seu workspace, com as **suas** medidas. Se o seu projeto ganhou outro sensor, ele precisa de um quadro com o nome que os seus nós usam, e de uma transformada até a base: no URDF (uma junta fixa), ou com um `static_transform_publisher`, como o `base_para_laser` do launch do mundo.

Depois de adaptar, repita os passos 3 e 4: as evidências têm de ser as do **seu** cenário.

## 7. Verificação e commit

```bash
# ── Terminal B · com os terminais já parados ──────────
: "${PB_DIR:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
cd "$PB_DIR"
grep -c "^/" docs/evidencias/tp3/bringup.txt
grep -c "average rate" docs/evidencias/tp3/bringup.txt
grep -c "map\" -> \"odom" docs/evidencias/tp3/arvore-tf.txt
wc -l < docs/evidencias/tp3/arvore-tf.txt
ls docs/evidencias/tp3/
git add -A
git commit -m "Bringup do projeto: um comando sobe os nos, o mundo e a arvore de TF"
git push origin dev
```

**Tem de aparecer, na ordem:** um número de pelo menos `12` (os nós e os tópicos listados); `2`, ou mais (as taxas do `/scan` e do `/odom`); `1` (a aresta `map → odom` existe); o número de arestas da sua árvore (`6`, com o robô do exemplo); a pasta com `bringup.txt`, `frames.pdf`, `frames.gv`, `arvore-tf.txt`, `deriva.txt`, as duas figuras da deriva e o `cenario.png`; o commit e o push.

## Desafio (opcional): qual é o orçamento de deriva do seu projeto?

Uma métrica é uma decisão, e vem antes — foi a lição da régua. Aqui a decisão é outra: **quanto erro de posição o seu projeto tolera antes de fazer besteira?** Um robô que desvia de obstáculos tolera bem mais que um que encosta numa prateleira; um que conta frutos numa fileira tolera menos, porque a 30 cm de erro ele conta a fileira errada. Decida o seu número — e **decida antes de medir**.

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_DIR:?defina PB_USER, PB_DIR, PB_WS e PB_PKG — o bloco está no passo 1}"
cd "$PB_DIR/docs/evidencias/tp3"
for d in 0.5 1 2 3 5; do
  echo "--- deriva $d% ---"
  python3 -m ex08_mundo.simular --deriva "$d" --segundos 120 --quieto --saida "deriva-$d.png" | grep -e percorrido -e deriva
done
```

Escreva, em `docs/evidencias/tp3/orcamento-deriva.md`: o número que você escolheu, **a justificativa a partir do seu domínio**, a distância que o robô percorre até estourá-lo (em cada erro de odometria da tabela), e o que você faria se precisasse do dobro dessa distância. A última pergunta tem mais de uma resposta defensável — e uma delas é o assunto da próxima aula.

## O que esta tarefa adianta

No TP3, três coisas vêm antes de qualquer mapa: um comando que sobe o sistema inteiro, um cenário produzindo dado de sensor, e uma árvore de TF completa. Esta tarefa entrega as três. O mapeamento (SLAM) é construído **em cima** da árvore de TF — e não conserta uma árvore errada.

## Se der errado

| Sintoma | O que fazer |
|---|---|
| `file 'bringup.launch.py' was not found in the share directory` | o `setup.py` não instala a pasta `launch/`: repita o `registrar-launch.py` (passo 1) e compile de novo |
| `executable 'rastreador' not found on the libexec directory` | a lista `NOS` tem um executável que o seu pacote não tem: compare com `ros2 pkg executables "$PB_PKG"` |
| `package 'ex08_mundo' not found` | o mundo não foi compilado: o `colcon build` do passo 2, e o `source` |
| um nó seu morre com `modelo nao encontrado` | o modelo do detector não está em `~/pb-modelos/`: `python3 ex09-rastreamento/baixar_modelo.py`, na raiz do repositório |
| um nó seu sobe com os valores padrão, e não com os do YAML | a chave de cima do YAML não é o **nome do nó**. Use o nome exato, ou o curinga `/**:` — a explicação está na [página da Aula 10](../aulas/etapa06-aula10/index.md#o-yaml-que-ninguem-le) |
| `ros2 node list` vazio, ou `Node not found`, logo depois de subir | a descoberta leva um instante: espere dois segundos e repita |
| `view_frames` gera um PDF com `frame_yaml` vazio | o launch não está no ar: TF é fluxo, e não arquivo |
| `frames.pdf` mostra duas árvores | falta a aresta `map → odom` (você subiu com `mundo:=false`?), ou um sensor sem transformada até a base |
| `tf2_echo` diz `frame does not exist` na primeira linha, e depois funciona | normal: ele ainda não tinha recebido a árvore |
| `/deriva` sempre `0.0` | você subiu com `deriva:=0.0`, ou o robô não está andando (`ros2 topic hz /scan`: sem laser, o piloto não decide) |
| `No module named ex08_mundo` no `python3 -m` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal |
| `No module named 'cv2'` na simulação | `sudo apt install -y python3-opencv` (o OpenCV vem do apt, e não do pip) |
| `explorer.exe: command not found` | você não está no WSL2: abra o PDF pelo gerenciador de arquivos da máquina virtual |

Travou, e nada aqui bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está.
