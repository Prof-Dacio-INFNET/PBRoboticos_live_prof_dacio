# Aula 10 — Um comando sobe tudo; o mundo, a árvore de TF e a deriva

**Segunda, 25/01/2027 · Zoom · 1h30 · Etapa 6 · turma live · primeira aula depois do recesso**

[:material-file-pdf-box: Slides da Aula 10 (PDF)](apresentacao-aula10.pdf){ .md-button .md-button--primary }
[:material-clipboard-check: Tarefa: o seu projeto sobe com um comando](../../tutoriais/tarefa-aula10-bringup-mundo-tf.md){ .md-button }
[:material-map-marker-path: Roteiro do recesso](../../tutoriais/roteiro-recesso.md){ .md-button }
[:material-code-tags: Exemplo `ex07-bringup`](../../exemplos/ex07-bringup/index.md){ .md-button }
[:material-code-tags: Exemplo `ex08-mundo`](../../exemplos/ex08-mundo/index.md){ .md-button }

!!! info "Esta página foi publicada antes do recesso"
    Ela está no ar desde 14/12/2026, junto com o [roteiro do recesso](../../tutoriais/roteiro-recesso.md): a trilha B do roteiro percorre os blocos 2, 3 e 4 desta aula, no seu ritmo. Quem fez a trilha chega em 25/01 tendo visto; quem não fez, vê na aula.

## Como esta página funciona

A aula **demonstra**; a tarefa **executa**. Tudo o que é mostrado ao vivo está aqui, com os comandos e com o que tem de aparecer. O que vai para o **seu** projeto está na [tarefa](../../tutoriais/tarefa-aula10-bringup-mundo-tf.md).

Sobre os blocos de comando: cada bloco diz, na primeira linha, **em qual terminal** ele roda, e pode ser **colado inteiro de uma vez**. Abaixo de cada bloco, **Tem de aparecer** diz o que você deve ver. Os números vêm do **Ubuntu 22.04 com o ROS 2 Humble**; os de taxa mudam um pouco de máquina para máquina.

## Cenas dos últimos episódios

**Onde paramos, antes do recesso.** O seu sistema **percebe** — um detector treinado, um rastreador com filtro, tudo medido numa régua — e **decide** — uma ação com feedback e cancelamento. Os números do sistema saíram do código e foram para um arquivo de parâmetros. Mas ele faz tudo isso **parado**: cada nó sobe num terminal, o robô não sai do lugar, e ninguém sabe onde ele está.

**As peças antigas que voltam hoje.**

| Peça | De onde vem | Onde entra hoje |
|---|---|---|
| O launch: um arquivo sobe vários nós | Aula 2 | hoje ele sobe o **projeto inteiro**, e inclui outros launches |
| Os parâmetros em YAML | Aulas 3, 8 e 9 | o arquivo que **não chega** ao nó, sem erro nenhum |
| O contrato fica, o miolo troca | Aulas 4, 5 e 8 | é o que permite trocar o simulador sem mexer no resto |
| O URDF e a árvore de TF | TP2 (tutorial de URDF) | a árvore ganha **duas arestas acima**: `odom` e `map` |
| A régua: o agregado esconde onde falhou | Aulas 7 e 8 | reaparece na deriva: o número final engana |

## A ideia em uma frase

**A odometria não erra por ruído; erra por viés** — e é por isso que nenhum filtro a conserta, e que o robô precisa de um mapa.

## O que você sai sabendo hoje, e o que isso vale no seu projeto

| Você sai sabendo | No seu projeto, isso vale |
|---|---|
| o que o TP3 pede, e em que ordem atacar | começar pelo launch e pela árvore de TF, e não pelo mapa |
| subir um sistema inteiro com um comando — e **provar** que subiu | o `bringup.launch.py` do seu projeto |
| por que um YAML pode não chegar ao nó, sem erro, e como conferir | os parâmetros do seu sistema, quando ele crescer |
| produzir `/scan` e `/odom` sem depender de um simulador | o cenário do seu projeto, hoje — e o simulador, depois, sem refazer nada |
| ler a árvore de TF, e dizer quem publica cada aresta | a base de tudo o que vem: mapa e navegação |
| medir a deriva, e explicar por que ela não se resolve medindo mais | a justificativa do mapeamento, com um número |

## Bloco 1 — O TP3: o que vem, e em que ordem

O TP3 é o **terceiro terço** do sistema: até aqui ele percebe e decide; agora ele se **integra** (um comando sobe tudo), se **localiza** (a árvore de TF, o mapa) e percebe **melhor** (segmentação). O enunciado **oficial** é o do Moodle, lido em aula; a entrega é na sexta, **12/02/2027**. O que ele pede, em ordem de construção:

| Passo | O que tem de estar verdadeiro | De onde vem |
|---|---|---|
| 1 | um `bringup.launch.py` sobe o sistema **inteiro**, com um comando | **hoje**, bloco 2 |
| 2 | um cenário de simulação, com o robô e os sensores no lugar | **hoje**, bloco 3 |
| 3 | a árvore de TF completa: `map → odom → base → sensores` | **hoje**, blocos 3 e 4 |
| 4 | um mapa do cenário, produzido por SLAM e salvo em arquivo | Aula 11 |
| 5 | segmentação por instância, publicando as classes do seu domínio | a seguir |
| 6 | um módulo de percepção veicular, rodando e documentado | a seguir |

A lista completa, com a forma de provar cada item, está em [gates de cada TP](../../recursos/gates-tps.md#tp3-integracao-mapeamento-e-percepcao-avancada) (as datas daquela tabela ainda são as da turma presencial; as desta turma saem com a leitura do enunciado).

**A ordem importa.** Os três primeiros passos são a fundação, e a tarefa desta aula entrega os três. **O passo 3 é o que decide o TP:** quase todo problema de mapeamento e de navegação é um problema de TF disfarçado. Uma árvore quebrada não se conserta com SLAM — o SLAM é construído em cima dela.

## Bloco 2 — Um comando sobe o sistema inteiro

### Preparo: os três exemplos no seu workspace

A instalação, uma vez (pede a senha):

```bash
# ── Terminal A · instalação (pede a senha do sudo) ────
sudo apt update
sudo apt install -y ros-humble-joint-state-publisher-gui ros-humble-tf2-tools liburdfdom-tools python3-opencv
```

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
source /opt/ros/humble/setup.bash

rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
E=/tmp/PBRoboticos_live_prof_dacio/exemplos
[ -d "$PB_WS/src/meu_robo_description" ] || cp -r "$E/ex06-urdf/meu_robo_description" "$PB_WS/src/"
[ -d "$PB_WS/src/ex07_bringup" ] || cp -r "$E/ex07-bringup/ex07_bringup" "$PB_WS/src/"
[ -d "$PB_WS/src/ex08_mundo" ] || cp -r "$E/ex08-mundo/ex08_mundo" "$PB_WS/src/"
cd "$PB_WS"
colcon build --packages-select meu_robo_description ex07_bringup ex08_mundo --symlink-install
source install/setup.bash
ros2 pkg executables ex07_bringup
ros2 pkg executables ex08_mundo
```

**Tem de aparecer:** `Summary: 3 packages finished`; `ex07_bringup detector` e `ex07_bringup supervisor`; `ex08_mundo mundo`, `ex08_mundo piloto` e `ex08_mundo simular`. Se você já tem o `meu_robo_description` do TP2, ele é mantido.

Em todo terminal novo desta página:

```bash
# ── Terminais A e B · em todo terminal novo ───────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
source /opt/ros/humble/setup.bash
source "$PB_WS/install/setup.bash"
```

### Compor, parametrizar, condicionar

```bash
# ── Terminal A · o sistema do exemplo (o launch ocupa o terminal) ──
ros2 launch ex07_bringup bringup.launch.py
```

**Tem de aparecer:** quatro processos — `detector`, `supervisor`, `robot_state_publisher` e `joint_state_publisher` —; `no em /percepcao/detector | taxa_hz=4.0 limiar_confianca=0.6 classe=cone`; e `primeiro dado recebido: o sistema fechou o circuito`.

O arquivo `bringup.launch.py` do exemplo mostra os três mecanismos que o launch do **seu** projeto vai usar:

| Mecanismo | O que faz | No arquivo |
|---|---|---|
| **compor** | o bringup **inclui** o launch de um subsistema, em vez de repetir os nós dele | `IncludeLaunchDescription` |
| **parametrizar** | o YAML vem de fora: o **mesmo** launch sobe o sistema de teste e o de verdade | `DeclareLaunchArgument('params', ...)` |
| **condicionar** | liga e desliga pedaços do sistema | `IfCondition(modelo)` |

### Um launch que sobe sem erro não é um launch que funciona

Subir é o que o launch faz. Funcionar é outra afirmação, e ela precisa de prova. São três perguntas:

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 node list
ros2 param dump /percepcao/detector
ros2 topic echo /percepcao/alvo --once
```

**Tem de aparecer:** **quem subiu** — quatro nós, dois deles dentro de `/percepcao` —; **com que valores** — `taxa_hz: 4.0`, `classe: cone`, que são os do arquivo —; e **o dado passando** — `data: cone 0.8` (ou perto disso). Se a primeira resposta vier vazia, ou `Node not found`, espere dois segundos e repita.

A segunda pergunta é a que quase ninguém faz. E é ela que pega o erro a seguir.

### O YAML que ninguém lê

`Ctrl+C` no Terminal A, e suba de novo, com outro arquivo de parâmetros:

```bash
# ── Terminal A · o mesmo sistema, com o YAML defeituoso (ocupa o terminal) ──
ros2 launch ex07_bringup bringup.launch.py params:=$(ros2 pkg prefix ex07_bringup)/share/ex07_bringup/config/sistema-armadilha.yaml
```

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 param get /percepcao/detector taxa_hz
ros2 param get /percepcao/detector classe
ros2 node list | python3 /tmp/PBRoboticos_live_prof_dacio/exemplos/ex07-bringup/conferir-params.py $(ros2 pkg prefix ex07_bringup)/share/ex07_bringup/config/sistema-armadilha.yaml -
```

**Tem de aparecer:** `Double value is: 2.0` e `String value is: objeto`. O arquivo pedia `taxa_hz: 9.0` e `classe: NUNCA_APARECE`; o nó subiu com os valores **padrão do código**. No Terminal A, **nenhum erro foi impresso em lugar nenhum.** O conferidor diz o porquê: `este YAML NAO esta inteiramente chegando aos nos`.

A causa é a primeira linha do YAML: ela é o **nome do nó**. O arquivo diz `detector:`, que é o nó `/detector`, na raiz; o launch pôs o nó em `/percepcao/detector`. Os nomes não casam, e a regra do ROS 2 é **ignorar o que não casa — sem avisar**. Duas curas: escrever o nome inteiro (`/percepcao/detector:`), ou o curinga `/**:`, que casa com qualquer namespace. **Prefira o curinga**: ele sobrevive à mudança de namespace, e mudar namespace é o que acontece quando um sistema cresce.

No seu projeto: o `rastreador.yaml` começa por `rastreador:`. Funciona hoje, porque o nó está na raiz. No dia em que um launch o puser num namespace, ele para de chegar — em silêncio.

### Nada espera nada

Na subida, o `supervisor` quase sempre nasce antes do `detector`, avisa que não recebeu dado, e se recupera sozinho. Isso é **correto**. Em ROS 2 o grafo é **descoberto**, e não montado em ordem: o launch dispara todos os processos e segue em frente. Um nó que só funciona se subir depois de outro vai quebrar no dia em que a máquina estiver mais lenta — e esse dia costuma ser o da apresentação. A regra é o nó **tolerar a ausência** do outro.

Depois: `Ctrl+C` no Terminal A.

## Bloco 3 — O mundo é um produtor de dados, e não uma janela

O TP3 pede um cenário de simulação. A pergunta que importa é: **do que o seu sistema realmente depende?** Não de um simulador. Ele depende de um tópico `/scan`, de um tópico `/odom`, e de uma árvore de TF que ligue os dois ao robô. Qualquer coisa que produza esses três serve.

```bash
# ── Terminal A · o mundo (o launch ocupa o terminal) ──
ros2 launch ex08_mundo mundo.launch.py
```

**Tem de aparecer:** cinco processos — `mundo`, `piloto`, dois `static_transform_publisher` e o `robot_state_publisher` —; `piloto reativo no ar -- sem mapa e sem destino`; e `mundo 240x160 celulas | deriva 3.0% | pose [2.0, 4.0, 0.0]`. O aviso `Old-style arguments are deprecated` é inofensivo.

O mundo do exemplo tem 12 × 8 metros, duas salas ligadas por uma porta, e três obstáculos. O laser é calculado sobre uma grade de ocupação, em `numpy`. **Sem física, sem render e sem janela.**

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
timeout 6 ros2 topic hz /scan
ros2 topic echo /odom --once
```

**Tem de aparecer:** `average rate: 5.0` (perto disso); e uma mensagem de odometria, com `frame_id: odom`, `child_frame_id: base_footprint` e a posição do robô.

!!! tip "Isto não é desistir do Gazebo: é chegar nele com o esqueleto pronto"
    Trocar o nó `mundo` por um simulador publicando nos mesmos tópicos deixa **todo o resto valendo**: o launch, os quadros, o mapa, a navegação. É o mesmo movimento da mensagem que veio antes do detector — o contrato fica, o miolo troca. Quando quiser fazer a troca, o caminho está no tutorial [Gazebo para o TP3](../../tutoriais/gazebo-para-o-tp3.md), que começa pela armadilha da versão: leia a seção 1 **antes** de instalar.

### A árvore de TF, e quem publica cada aresta

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_DIR:?defina as variáveis — o bloco está no preparo do Bloco 2}"
mkdir -p "$PB_DIR/docs/evidencias/tp3" && cd "$PB_DIR/docs/evidencias/tp3"
ros2 run tf2_tools view_frames -o frames
grep -o '"[a-z_0-9]*" -> "[a-z_0-9]*"' frames.gv
timeout 4 ros2 run tf2_ros tf2_echo map camera_link | tail -8
```

**Tem de aparecer:** `Listening to tf data for 5.0 seconds...`, e os arquivos `frames.pdf` e `frames.gv`; as arestas da árvore — **seis**, com o robô do exemplo —; e a transformação de `map` até a câmera, mudando a cada segundo, porque o robô anda. (O `-o frames` dá o nome ao arquivo; sem ele, o `view_frames` do Humble grava `frames_<data>_<hora>.pdf`.)

```text
map ──────────► odom ──────────► base_footprint ──► base_link ──► mastro ──► camera_link
 │               │                    │
 │               │                    └──► laser_frame
 │               │
 │               └── o nó `mundo`, integrando a odometria
 └── um static_transform_publisher — e ele é um SUBSTITUTO PROVISÓRIO
```

| Aresta | Quem publica | O que ela diz |
|---|---|---|
| `map → odom` | hoje, um `static_transform_publisher` | a correção do erro acumulado da odometria. Hoje vale zero |
| `odom → base_footprint` | o nó `mundo`, integrando a odometria | onde o robô **acha** que está |
| `base_footprint → … → camera_link` | o `robot_state_publisher`, lendo o URDF | onde cada peça está, em relação à base |
| `base_footprint → laser_frame` | um `static_transform_publisher` | onde o laser está: ele não se mexe em relação à base |

A parte de baixo da árvore você já conhece: é o URDF do TP2. O que é novo são as **duas arestas de cima** — e a de cima de tudo está, neste momento, dizendo que a odometria não erra.

## Bloco 4 — A deriva: a aresta que mente

Com o mundo no ar:

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 topic echo /deriva --once --field data
sleep 25
ros2 topic echo /deriva --once --field data
sleep 25
ros2 topic echo /deriva --once --field data
```

**Tem de aparecer:** três números, em metros. `/deriva` é a distância entre onde o robô **está** e onde a odometria **acha** que ele está. Os números oscilam, mas não voltam a zero, e num minuto passam de meio metro.

A mesma coisa, sem ROS e em figura:

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina as variáveis — o bloco está no preparo do Bloco 2}"
cd "$PB_DIR/docs/evidencias/tp3"
python3 -m ex08_mundo.simular --deriva 3 --quieto --saida com-deriva.png
python3 -m ex08_mundo.simular --deriva 0 --quieto --saida sem-deriva.png
```

**Tem de aparecer:** com 3% de erro: `percorrido : 28.4 m`, `deriva final : 0.57 m (2.0% do caminho)` e `deriva maxima : 1.01 m`; com 0%, zero. Abra o `com-deriva.png` (no WSL2: `explorer.exe com-deriva.png`): a linha cinza é a verdade; a vermelha, a odometria — a mesma trajetória, **girada**.

### Viés não é ruído — e essa diferença decide tudo

O modelo aplica um erro de **escala** de 3%: o erro de quem mediu o raio da roda com régua. Ele não é aleatório: tem **sinal constante**.

| | Ruído | Viés |
|---|---|---|
| o que é | erro sem direção preferida | erro sempre para o mesmo lado |
| com mais medidas | **some**, na média | **acumula** |
| com o tempo | fica do mesmo tamanho | cresce com a distância percorrida |
| o que resolve | repetir, e tirar a média (ou a mediana) | medir contra **outra coisa** |

Daí a conclusão da aula: **nenhum filtro sobre `/odom` resolve.** O conserto não está em medir melhor a roda: está em medir contra algo que não se mexe — as paredes. O SLAM faz exatamente isso: compara o `/scan` de agora com o mapa que vem construindo, calcula quanto a odometria já errou, e publica essa correção como a aresta `map → odom`. Enquanto essa aresta for zero, como hoje, o robô acredita na própria odometria.

**E o número final engana.** A deriva **final** (0,57 m) é menor que a **máxima** (1,01 m): o erro de posição sobe e desce, porque um giro pode reaproximar as duas poses por acaso. É a lição da régua, em outro assunto — o agregado esconde onde falhou.

!!! note "Opcional: ver a deriva no RViz2"
    `ros2 launch ex08_mundo mundo.launch.py rviz:=true` abre o RViz2 já configurado: as paredes ficam paradas (a verdade, que o robô não tem), e o laser — desenhado a partir da odometria — escorrega para fora delas conforme a deriva cresce. Nada do que se confere depende dessa janela: `view_frames` e as figuras provam o mesmo.

Depois: `Ctrl+C` no Terminal A.

## Bloco 5 — O seu projeto, com um comando

Tudo o que foi mostrado roda nos pacotes de exemplo. A [tarefa](../../tutoriais/tarefa-aula10-bringup-mundo-tf.md) leva para o **seu** pacote: um bloco cria o `launch/bringup.launch.py` a partir de um modelo, e ajusta o `setup.py` para que a pasta `launch/` seja instalada. O arquivo tem uma lista — os **seus** nós — e um `IncludeLaunchDescription` — o mundo:

```python
NOS = [
    ('rastreador', True),        # (executável, recebe o YAML?)
    ('servidor_acao', False),
]
```

Com o projeto de demonstração da aula, um comando sobe **sete** processos: os cinco do mundo, o rastreador e o servidor da ação. E as três perguntas do bloco 2 continuam valendo: quem subiu, com que valores, e se o dado passa.

## O que o robô ainda não tem

O `piloto` do exemplo é o navegador mais simples que funciona: anda reto, e gira quando a frente fecha. Trinta linhas, e ele percorre o mundo inteiro. O que ele **não** tem é a lista do que vem a seguir:

| O piloto não sabe | O que vai acrescentar |
|---|---|
| onde está | o mapa, e a localização contra ele (a partir da Aula 11) |
| para onde vai | um objetivo, enviado como **ação** — com feedback e cancelamento, como a do TP2 |
| o que há além do que o laser vê agora | os mapas de custo, construídos a partir do mapa |
| o que fazer quando trava | os comportamentos de recuperação |

## A tarefa da semana

[O seu projeto sobe com um comando, com o mundo e a árvore de TF](../../tutoriais/tarefa-aula10-bringup-mundo-tf.md).

**O que fazer.** O seu projeto sobe inteiro com um `ros2 launch`: os seus nós, um mundo publicando `/scan` e `/odom`, e uma árvore de TF só, de `map` até os seus sensores.

**O que usar.** O modelo de launch do `ex07-bringup`, copiado para o seu pacote pelo bloco do passo 1; o mundo do `ex08-mundo`; e o URDF do TP2.

**Como adequar ao seu projeto.** Quais nós sobem; que cenário o seu robô percorre; e que nomes têm os quadros dos seus sensores.

**Como saber que terminou.** Com um launch no ar: os seus nós e os do mundo na lista; `/scan` a 5 Hz; e o `frames.pdf` com uma árvore só — tudo guardado em `docs/evidencias/tp3/`.

**Desafio (opcional).** O orçamento de deriva do seu projeto: quanto erro de posição ele tolera antes de fazer besteira — decidido **antes** de medir.

## Socorro rápido

| Sintoma | O que fazer |
|---|---|
| `Package '...' not found` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal |
| `package 'joint_state_publisher' not found` | faltou o `apt install` do preparo; ou suba com `modelo:=false` |
| `package 'meu_robo_description' not found` | repita o bloco do preparo; ou suba com `modelo:=false` |
| `ros2 node list` vazio, ou `Node not found`, logo depois de subir | a descoberta leva um instante: espere dois segundos e repita |
| o YAML não muda nada | a chave não casa com o nome do nó: use `/**:` |
| `view_frames` gera um PDF vazio | o launch não está no ar: TF é fluxo, e não arquivo |
| o arquivo saiu `frames_2027-...pdf` | faltou o `-o frames` |
| `frames.pdf` mostra duas árvores | falta a aresta `map → odom`, ou um sensor sem transformada até a base |
| `tf2_echo` reclama de `frame does not exist` na primeira linha, e depois funciona | normal: ele ainda não tinha recebido a árvore |
| `/deriva` sempre `0.0` | o mundo subiu com `deriva:=0.0`, ou o robô não está andando |
| o robô não anda | `ros2 topic hz /scan`: sem laser, o piloto não decide |
| `No module named ex08_mundo` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal |
| `No module named 'cv2'` | `sudo apt install -y python3-opencv` (o OpenCV vem do apt, e não do pip) |
| RViz2 abre vazio, ou não abre | nada do que se confere depende dele: `view_frames` e `tf2_echo` provam a árvore |

Travou, e nada aqui bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está.

## Próximo encontro: Aula 11, segunda 01/02/2027

**O mapa: a correção publicada.** A aresta `map → odom` deixa de valer zero e passa a ser calculada — e o mapa do cenário sai disso. Chegue com o seu launch subindo e a árvore de TF fechada: o mapeamento é construído sobre ela, e não conserta uma árvore errada.
