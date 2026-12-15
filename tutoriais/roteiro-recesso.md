---
titulo: "Roteiro do recesso — revisar o que foi, e adiantar o que vem (opcional)"
periodo: 2026-12-21 a 2027-01-24
obrigatoria: false
---

# Roteiro do recesso — revisar o que foi, e adiantar o que vem

**Recesso: de 21/12/2026 a 24/01/2027 · a próxima aula é na segunda, 25/01/2027 · tudo aqui é opcional**

!!! info "Nada neste roteiro é cobrado"
    Ninguém vai conferir se você fez. Ele existe porque o TP2 tomou mais aulas do que o previsto, e o TP3 vem com menos folga: quem revisar e adiantar no recesso chega em 25/01 com metade do caminho andada. Quem preferir descansar, descanse — a Aula 10 recomeça do ponto em que paramos.

## Como este roteiro funciona

São **duas trilhas**, independentes. Faça uma, as duas, ou pedaços.

| Trilha | Para quem | Quanto tempo | O que você ganha |
|---|---|---|---|
| **A — Revisar** | quem quer firmar o que foi dado, ou fechou o TP2 com partes declaradas | 4 sessões de 45 a 60 min | saber explicar cada peça do seu sistema — é o que a arguição do fim do curso pede |
| **B — Adiantar** | quem quer chegar na frente no TP3 | 3 sessões de cerca de 1 h | os três primeiros passos do TP3 vistos e rodados: o launch, o mundo, a árvore de TF |

Cada sessão tem três partes: **releia** (os links), **refaça** (um bloco de comandos, com o que tem de aparecer) e **responda** (perguntas, com a resposta escondida — tente antes de abrir).

Sobre os blocos de comando: cada bloco diz, na primeira linha, **em qual terminal** ele roda, e pode ser **colado inteiro de uma vez**. Os números vêm do **Ubuntu 22.04 com o ROS 2 Humble**; os de taxa e de tempo mudam um pouco de máquina para máquina.

**Um plano possível, para quem quiser um:** a primeira semana é de descanso; depois, uma sessão da trilha A por semana; e a trilha B nas duas últimas semanas, perto da volta, para chegar com ela fresca.

## Cenas dos últimos episódios

Em nove aulas, o seu projeto saiu de um repositório vazio para um sistema que **percebe** e **decide**:

| Aula(s) | O que entrou | Onde está no seu projeto |
|---|---|---|
| 1 e 2 | o ambiente, o repositório, nós, tópicos, serviços, launch | o pacote dos seus nós |
| 3 | a imagem no grafo, a segmentação por cor, parâmetros em YAML | o detector por cor do TP1 |
| 4 e 5 | interfaces próprias: mensagem, serviço e ação do **seu** domínio | o seu pacote de interfaces |
| 5 e 6 | a ação, por fora e por dentro: feedback, cancelamento, os três jeitos de terminar | o servidor e o cliente da sua ação |
| 7 e 8 | a régua: medir um detector com uma regra declarada antes | o `metrica-tracking.md` |
| 8 e 9 | o detector treinado, o rastreador com filtro, os parâmetros trocados com o nó no ar | o nó de rastreamento, e o `parametros.txt` |

O que **não** existe ainda: o sistema sobe terminal por terminal; o robô não sai do lugar; e ninguém sabe **onde** ele está. É isso que vem a seguir.

## Antes de tudo: o TP2 ficou com alguma coisa declarada?

Se o seu relatório do TP2 declarou algo como "não deu tempo", o recesso é uma boa hora para fechar isso: o TP3 é construído **em cima** do TP2, e o que ficou faltando lá vai fazer falta aqui. A ordem é a de sempre:

1. O **servidor da ação**, cancelando — [tarefa da Aula 6](tarefa-aula06-servidor-acao.md).
2. O **detector e o rastreador** no seu pacote, medidos — [tarefa da Aula 8](tarefa-aula08-rastreamento-parametros.md), passos 1 a 5.
3. O **URDF** — tutorial [URDF, TF e RViz2](urdf-tf-rviz2.md). Dos três, é o que o TP3 usa primeiro: a árvore de TF da próxima aula nasce dele.

---

## Trilha A — Revisar

### Sessão A1 — Nós, tópicos, serviços e launch

**Releia.** A [página da Aula 2](../aulas/etapa02-aula02/index.md) e o [guia de estudo da Aula 2](estudo-aula02-primeiros-nos.md).

**Refaça.** O guia de estudo, do começo ao fim, com o exemplo `ex01-comunicacao` — desta vez sem olhar a página antes de cada comando: tente lembrar, e só então confira.

**Responda.**

??? question "1. Qual é a diferença entre um tópico e um serviço — e quando se usa cada um?"
    O **tópico** é um fluxo: quem publica não sabe quem ouve, nem espera resposta. Serve para dado contínuo (a imagem, a detecção, o laser). O **serviço** é uma pergunta com resposta: um pedido, uma resposta, e acabou. Serve para consulta rápida ("quantos você contou?"). O que demora, e precisa de acompanhamento e de cancelamento, não é nem um nem outro: é **ação** (sessão A3).

??? question "2. Por que o `source install/setup.bash` precisa ser repetido em cada terminal novo?"
    Porque ele só altera as variáveis de ambiente **daquele** terminal: é ele que diz ao ROS 2 onde estão os seus pacotes. Terminal novo, ambiente novo. O sintoma de esquecer é `Package '...' not found`, com o pacote compilado e no lugar.

??? question "3. `ros2 topic hz /um_topico` não imprime nada. Quais são as três causas mais prováveis?"
    Ninguém está publicando (o nó não subiu, ou morreu); o nome está errado (confira com `ros2 topic list`); ou quem publica e quem ouve têm **QoS incompatível** — o caso clássico da imagem, da Aula 3.

??? question "4. O que um arquivo de launch faz, e o que ele não faz?"
    Ele **sobe** vários nós com um comando, com nomes, parâmetros e argumentos. Ele **não** garante ordem, e não prova que o sistema funciona: subir sem erro e funcionar são afirmações diferentes. Esta segunda parte é o começo da trilha B.

### Sessão A2 — A imagem, a cor e a régua

**Releia.** A [página da Aula 3](../aulas/etapa02-aula03/index.md), o [bloco da régua na Aula 7](../aulas/etapa05-aula07/index.md#bloco-4-o-passo-seguinte-a-regua-antes-do-detector) e o [bloco 1 da Aula 8](../aulas/etapa05-aula08/index.md#bloco-1-a-regua-o-bloco-que-ficou-da-aula-7).

**Refaça.** O banco de provas: três detectores por cor, a mesma cena, a mesma regra. Não precisa de ROS 2.

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
[ -d "$PB_DIR/ex05-banco-de-provas" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex05-banco-de-provas "$PB_DIR/"
cd "$PB_DIR/ex05-banco-de-provas"
python3 gerar_video.py
python3 avaliar.py
```

**Tem de aparecer:** `cena.avi   240 quadros, 640x480 @ 20 fps`; um bloco por detector, com o detalhe por trecho; e o placar — `hsv_adaptativo 100.0%`, `hsv_com_area 94.8%`, `hsv_ingenuo 66.2%`.

**Responda.**

??? question "1. O que é a taxa de alvo mantido, e o que é o falso positivo?"
    **Taxa de alvo mantido:** dos quadros em que o alvo **estava** na cena, em quantos o detector o achou no lugar certo (a caixa detectada e a verdadeira se sobrepõem bem: IoU de 0,5 ou mais). **Falso positivo:** dos quadros em que o alvo **não** estava, em quantos o detector "achou" alguma coisa. São dois números porque são dois erros diferentes — e qual dói mais depende do que o seu robô faz com a detecção.

??? question "2. O `hsv_ingenuo` marca 66,2%. Por que esse número, sozinho, engana?"
    Porque ele é uma média de comportamentos muito diferentes: 100% na cena normal, **0%** quando entra uma mancha vermelha maior, 87,8% quando a luz cai. Ele não erra um pouco em todo lugar: funciona perfeitamente, até o caso em que erra sempre. O agregado esconde **onde** falhou — e é o modo de falha que você precisa conhecer.

??? question "3. O `hsv_adaptativo` acha o alvo em 100% dos quadros. Por que ele não é, automaticamente, o melhor?"
    Porque o falso positivo dele (10,0%) é maior que o do `hsv_com_area` (6,7%). Um detector mais sensível enxerga mais — inclusive o que não existe. Onde ficar nesse par é decisão de projeto, e não de programação.

??? question "4. Por que a régua tem de vir antes do detector — e sobre o mesmo dado?"
    Porque "ficou melhor" sem número é impressão, e porque dois detectores medidos em filmagens diferentes não foram comparados. A regra é declarada **antes** de rodar, para que o resultado não escolha a regra.

### Sessão A3 — Interfaces próprias e ações

**Releia.** As páginas das Aulas [4](../aulas/etapa03-aula04/index.md), [5](../aulas/etapa04-aula05/index.md) e [6](../aulas/etapa04-aula06/index.md).

**Refaça.** O [guia de estudo da Aula 6](estudo-aula06-servidor-acao.md): os três casos do servidor — abortar, o servidor surdo, e a cura. É o roteiro mais importante desta trilha: quem refaz os três casos entende o servidor da própria ação.

**Responda.**

??? question "1. Por que as interfaces moram num pacote separado do pacote dos nós?"
    Porque elas são um **contrato**: quem publica e quem ouve dependem da mesma definição, e não um do outro. O pacote de interfaces é compilado antes (ele gera código), e qualquer nó — seu, de um colega, de uma ferramenta — pode depender só dele. É também o que permite trocar o miolo de um nó sem tocar em quem o consome.

??? question "2. Quais são as três partes de uma ação, e para que serve cada uma?"
    O **objetivo** (o que se pede), o **feedback** (o andamento, enquanto a tarefa roda) e o **resultado** (o que se obteve, no fim). O feedback é o que distingue a ação de um serviço lento: quem pediu sabe que a tarefa está viva, e pode cancelá-la.

??? question "3. De quantos jeitos uma tarefa aceita pode terminar — e o que é rejeitar?"
    De três: **concluída** (`succeed`), **cancelada** (`canceled`, quando o cliente pediu para parar) e **abortada** (`abort`, quando a tarefa ficou impossível — a percepção emudeceu, por exemplo). **Rejeitar** acontece antes: o servidor recusa o pedido sem começar, porque ele não faz sentido.

??? question "4. O servidor compila, roda, aceita o pedido — e não cancela. O que falta?"
    As duas linhas: o `ReentrantCallbackGroup` e o `MultiThreadedExecutor`. Sem elas, o servidor executa uma coisa por vez: enquanto o laço da tarefa roda, o pedido de cancelamento (e as mensagens da percepção) ficam na fila. No exemplo, o efeito visível é a tarefa **abortar** aos três segundos, com "percepção muda": o servidor ficou surdo.

??? question "5. Dentro do laço do servidor, o que vem primeiro: trabalhar, dar feedback, ou conferir o cancelamento?"
    Conferir o **cancelamento**, depois trabalhar, e por último dar feedback. É essa ordem que faz o robô parar na hora em que mandam, e não um ciclo depois.

### Sessão A4 — O detector treinado, o rastreador e os parâmetros

**Releia.** A [página da Aula 8](../aulas/etapa05-aula08/index.md), blocos 2 a 4, e a [página da Aula 9](../aulas/etapa06-aula09/index.md).

**Refaça.** A medição do detector e do rastreador, na mesma régua da sessão A2.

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
python3 medir.py
python3 medir.py --max-perdidos 15 | tail -4
```

**Tem de aparecer:** as quatro linhas do modelo (`ja existe`, se você já baixou); a medição — `alvo mantido 32.9% -> 65.2%`, `falso positivo 0.0% -> 16.7%`, `87 de 240` —; e, com `--max-perdidos 15`, `32.9% -> 71.4%` e `0.0% -> 50.0%`. A linha `custo` é a única que muda de máquina para máquina.

**Responda.**

??? question "1. O detector treinado mede 32,9% na régua, contra 66,2% do detector por cor mais ingênuo. O modelo é ruim?"
    **Nesta cena.** O YOLO foi treinado em fotos, e a cena do banco de provas é um desenho: ele chama o círculo vermelho de laranja, de maçã ou de bola — quando chama. Num vídeo de verdade (pessoas numa praça) o mesmo modelo acha seis ou sete por quadro. Um modelo treinado reconhece o que estava nos exemplos de treino, e nada além. Daí a pergunta do seu projeto: qual das 80 classes é o **seu** objeto?

??? question "2. O que o rastreador faz que o detector não faz?"
    O detector olha um quadro por vez. O rastreador guarda um **estado** — onde o alvo está e para onde vai — e, a cada quadro, **prevê**; se chega uma detecção perto da previsão, **corrige**; se não chega, **sustenta** o alvo só com a previsão, por um número limitado de quadros. Isso suaviza a trajetória e atravessa as falhas do detector.

??? question "3. Com o rastreador, o falso positivo sai de 0,0% para 16,7%. De onde vem esse erro, se o detector não inventou nada?"
    Do **filtro**. Quando o alvo passa atrás da barra (a oclusão), o detector para de vê-lo — corretamente —, e o filtro continua dizendo que ele está lá. É o preço da continuidade. Com `max_perdidos=15` o preço sobe para 50,0%: sustentar por mais tempo compra pouco e cobra muito.

??? question "4. Você pede `ros2 param set /rastreador limiar_confianca 2.0`, e o nó responde `Setting parameter failed`. Por quê — e por que isso é bom?"
    Porque o nó registrou uma função que é chamada **antes** de o valor valer, e ela recusa o que não faz sentido (um limiar de confiança fica entre 0 e 1), dizendo o motivo. É bom porque um parâmetro errado aceito em silêncio é um erro que aparece longe da causa. Parâmetro também se valida.

??? question "5. O servidor da ação continuou funcionando quando o detector por cor foi trocado pelo treinado. Por quê?"
    Porque o servidor não depende do detector: depende da **mensagem**. O nó novo publica no mesmo tópico, com a mesma interface. O miolo trocou, o contrato ficou — e é por isso que a mensagem veio antes do detector.

---

## Trilha B — Adiantar (opcional)

O TP3 começa por três coisas, nesta ordem: **um comando que sobe o sistema inteiro**, **um mundo produzindo dado de sensor**, e **uma árvore de TF completa**. Só depois vem o mapa. As três sessões abaixo mostram as três, com exemplos prontos — sem câmera, sem simulador e sem janela gráfica.

### Preparo da trilha B (uma vez)

Dois pacotes do sistema, que talvez você já tenha do tutorial de URDF (a instalação pede a senha):

```bash
# ── Terminal A · instalação (pede a senha do sudo) ────
sudo apt update
sudo apt install -y ros-humble-joint-state-publisher-gui ros-humble-tf2-tools liburdfdom-tools python3-opencv
```

E os três exemplos, no seu workspace:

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

**Tem de aparecer:** `Summary: 3 packages finished`; `ex07_bringup detector` e `ex07_bringup supervisor`; `ex08_mundo mundo`, `ex08_mundo piloto` e `ex08_mundo simular`. Se você já fez o URDF no TP2, o seu `meu_robo_description` é mantido — e é o **seu** robô que os exemplos vão usar.

Em todo terminal novo desta trilha, as variáveis e os dois `source`:

```bash
# ── Terminais A e B · em todo terminal novo ───────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
source /opt/ros/humble/setup.bash
source "$PB_WS/install/setup.bash"
```

### Sessão B1 — Um comando sobe o sistema inteiro

**A ideia.** Até aqui, cada nó subiu num terminal. Um sistema de verdade sobe com **um** comando — e o arquivo que faz isso precisa de três mecanismos: **compor** (incluir o launch de um subsistema), **parametrizar** (o YAML vem de fora) e **condicionar** (ligar e desligar pedaços). Exemplo: [`ex07-bringup`](../exemplos/ex07-bringup/index.md).

```bash
# ── Terminal A · o sistema do exemplo (o launch ocupa o terminal) ──
ros2 launch ex07_bringup bringup.launch.py
```

**Tem de aparecer:** quatro processos — `detector`, `supervisor`, `robot_state_publisher` e `joint_state_publisher` —; a linha do detector, `no em /percepcao/detector | taxa_hz=4.0 limiar_confianca=0.6 classe=cone`; e a do supervisor, `primeiro dado recebido: o sistema fechou o circuito`.

**Um launch que sobe sem erro não é um launch que funciona.** Subir é o que o launch faz. Funcionar é outra afirmação, e ela se prova com três perguntas:

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 node list
ros2 param dump /percepcao/detector
ros2 topic echo /percepcao/alvo --once
```

**Tem de aparecer:** os quatro nós — dois deles dentro de `/percepcao` —; os parâmetros do detector, com `taxa_hz: 4.0` e `classe: cone` (os valores do arquivo, e não os do código); e uma mensagem, `data: cone 0.8` (ou perto disso). Se a primeira resposta vier vazia, ou `Node not found`, espere dois segundos e repita: a descoberta leva um instante.

**Agora, a armadilha.** Pare o launch (`Ctrl+C` no Terminal A) e suba de novo, com outro arquivo de parâmetros:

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

**Tem de aparecer:** `Double value is: 2.0` e `String value is: objeto` — os valores **padrão do código**, e não os `9.0` e `NUNCA_APARECE` que o arquivo pedia; e o veredito do conferidor: `este YAML NAO esta inteiramente chegando aos nos`, com a cura. **Nenhum erro foi impresso em lugar nenhum** no Terminal A.

A causa: a chave de cima do YAML é o **nome do nó**. O arquivo diz `detector:`, que é o nó `/detector`, na raiz; o launch pôs o nó em `/percepcao/detector`. Os nomes não casam, e a regra do ROS 2 é ignorar o que não casa — sem avisar. A cura é o curinga `/**:`, que casa com qualquer namespace.

Depois: `Ctrl+C` no Terminal A.

**Responda.**

??? question "1. Quais são as três perguntas que provam que um sistema subiu de verdade?"
    **Quem subiu** (`ros2 node list`), **com que valores** (`ros2 param dump`) e **o dado está passando** (`ros2 topic echo`, ou `hz`). A segunda é a que quase ninguém faz, e é a que pega o YAML que não chegou.

??? question "2. O seu nó `rastreador` lê o `rastreador.yaml`, cuja primeira linha é `rastreador:`. O que acontece se um launch puser o nó dentro de um namespace `percepcao`?"
    O nó passa a se chamar `/percepcao/rastreador`, a chave `rastreador:` deixa de casar, e ele sobe com os valores padrão do código — sem erro. Trocar a chave por `/**:` resolve, e continua resolvendo se o namespace mudar de novo.

??? question "3. O supervisor quase sempre sobe antes do detector, reclama que não há dado, e se recupera sozinho. Isso é um defeito?"
    Não: é o comportamento correto. Em ROS 2 o grafo é **descoberto**, e não montado em ordem: o launch dispara todos os processos e segue em frente. Um nó que só funciona se subir depois de outro vai quebrar no dia em que a máquina estiver mais lenta. A regra é o nó **tolerar a ausência** do outro.

### Sessão B2 — O mundo, e a árvore de TF

**A ideia.** O TP3 pede um cenário de simulação. A pergunta que importa é: do que o seu sistema **realmente** depende? Não de um simulador: de um tópico `/scan`, de um tópico `/odom`, e de uma árvore de TF que ligue os dois ao robô. Qualquer coisa que produza esses três serve. O [`ex08-mundo`](../exemplos/ex08-mundo/index.md) produz os três — sem física, sem render e sem janela: 12 × 8 metros, duas salas ligadas por uma porta, três obstáculos.

```bash
# ── Terminal A · o mundo (o launch ocupa o terminal) ──
ros2 launch ex08_mundo mundo.launch.py
```

**Tem de aparecer:** cinco processos — `mundo`, `piloto`, dois `static_transform_publisher` e o `robot_state_publisher` —; `piloto reativo no ar -- sem mapa e sem destino`; e `mundo 240x160 celulas | deriva 3.0% | pose [2.0, 4.0, 0.0]`. O aviso `Old-style arguments are deprecated` é inofensivo.

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_DIR:?defina as variáveis — o bloco está no preparo da trilha B}"
mkdir -p "$PB_DIR/docs/evidencias/tp3" && cd "$PB_DIR/docs/evidencias/tp3"
timeout 6 ros2 topic hz /scan
ros2 topic echo /odom --once
ros2 run tf2_tools view_frames -o frames
grep -o '"[a-z_0-9]*" -> "[a-z_0-9]*"' frames.gv
timeout 4 ros2 run tf2_ros tf2_echo map camera_link | tail -8
```

**Tem de aparecer:** `average rate: 5.0` (perto disso) — o laser publica cinco varreduras por segundo —; uma mensagem de odometria, com `frame_id: odom`, `child_frame_id: base_footprint` e a posição do robô; os arquivos `frames.pdf` e `frames.gv`; as arestas da árvore — **seis**, com o robô do exemplo —; e a transformação de `map` até a câmera, mudando a cada segundo, porque o robô anda.

Abra o `frames.pdf` (no WSL2: `explorer.exe frames.pdf`): é **uma árvore só**, com `map` na raiz. Esta é a árvore que o TP3 pede — e saber **quem publica cada aresta** é metade do trabalho:

| Aresta | Quem publica | O que ela diz |
|---|---|---|
| `map → odom` | por enquanto, um `static_transform_publisher` — **um substituto provisório** | a correção do erro acumulado da odometria. Hoje vale zero: o robô acredita na própria odometria |
| `odom → base_footprint` | o nó `mundo`, integrando a odometria | onde o robô **acha** que está |
| `base_footprint → base_link → mastro → camera_link` | o `robot_state_publisher`, lendo o URDF | onde cada peça do robô está, em relação à base |
| `base_footprint → laser_frame` | um `static_transform_publisher` | onde o laser está: ele não se mexe em relação à base |

Deixe o Terminal A no ar: a sessão B3 continua daqui.

**Responda.**

??? question "1. O `view_frames` gerou um PDF vazio. O que aconteceu?"
    O launch não estava no ar. TF não é um arquivo: é um **fluxo** de mensagens, e só existe enquanto alguém publica. O `view_frames` escuta por cinco segundos e desenha o que ouviu — se ninguém falou, ele desenha nada, sem reclamar.

??? question "2. A árvore saiu em dois pedaços separados. O que falta?"
    Uma aresta ligando as partes: um sensor sem transformada até a base, ou a `map → odom` ausente. Duas árvores são o achado mais comum — e nenhuma ferramenta que cruze dado de dois sensores funciona enquanto elas não forem uma só.

??? question "3. O mundo mínimo não tem física, nem render. Em que sentido ele serve de simulador?"
    No sentido que importa para o resto do sistema: ele publica `/scan` e `/odom`, com os mesmos tipos e os mesmos quadros que um simulador publicaria. Trocar o nó `mundo` por um Gazebo, nos mesmos tópicos, deixa todo o resto valendo — o launch, os quadros, o mapa. É a mesma ideia da mensagem que veio antes do detector: o contrato fica, o miolo troca.

### Sessão B3 — A deriva: o erro que não se cancela

**A ideia.** A odometria é o robô contando as próprias rodas para saber onde está. Ela erra — e erra de um jeito que medir mais vezes **não** conserta.

Com o mundo no ar (o Terminal A da sessão B2):

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_DIR:?defina as variáveis — o bloco está no preparo da trilha B}"
ros2 topic echo /deriva --once --field data
sleep 25
ros2 topic echo /deriva --once --field data
sleep 25
ros2 topic echo /deriva --once --field data
```

**Tem de aparecer:** três números, em metros — a distância entre onde o robô **está** e onde a odometria **acha** que ele está. Eles oscilam (um giro pode reaproximar as duas posições por acaso), mas não voltam a zero, e num minuto passam de meio metro.

A mesma coisa, sem ROS e em figura (pode parar o Terminal A com `Ctrl+C`):

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina as variáveis — o bloco está no preparo da trilha B}"
cd "$PB_DIR/docs/evidencias/tp3"
python3 -m ex08_mundo.simular --deriva 3 --quieto --saida com-deriva.png
python3 -m ex08_mundo.simular --deriva 0 --quieto --saida sem-deriva.png
for d in 1 3 5; do python3 -m ex08_mundo.simular --deriva "$d" --segundos 120 --quieto --saida "deriva-$d.png" | grep -e percorrido -e "deriva "; done
```

**Tem de aparecer:** com 3% de erro, em 90 segundos: `percorrido : 28.4 m`, `deriva final : 0.57 m` e `deriva maxima : 1.01 m`; com 0%, zero. E, em 120 segundos (37,7 m): deriva máxima de `0.34 m` com 1% de erro, `1.01 m` com 3%, e `1.69 m` com 5%. Abra o `com-deriva.png`: a linha cinza é a verdade; a vermelha, a odometria — a mesma trajetória, **girada**.

**Por que isso não se resolve medindo mais vezes.** O modelo aplica um erro de **escala** de 3% — o de quem mediu o raio da roda com régua. Não é ruído: tem sinal constante. Ruído se cancela com repetição (foi por isso que as medidas de tempo usaram mediana). **Viés não se cancela**: ele entra na conta toda vez com o mesmo sinal, e o erro cresce com a distância. Rodar mais tempo piora.

A conclusão é o assunto das próximas aulas: **nenhum filtro sobre `/odom` resolve.** O conserto não está em medir melhor a roda: está em medir contra outra coisa, que não se mexe — as paredes. Quem faz isso é o SLAM, e a correção que ele publica tem nome: é a aresta `map → odom`, a que hoje vale zero.

**Responda.**

??? question "1. Qual é a diferença entre ruído e viés — e por que ela decide tudo aqui?"
    **Ruído** é erro sem direção preferida: some na média, e medir mais vezes ajuda. **Viés** é erro com sinal constante: acumula, e medir mais vezes só acumula mais. A odometria erra por viés, e por isso nenhuma filtragem dela mesma a conserta.

??? question "2. A deriva final (0,57 m) é menor que a máxima (1,01 m). O que isso ensina sobre olhar só o número final?"
    Que o erro de posição sobe e desce — um giro pode reaproximar as duas poses por acaso —, enquanto o erro de orientação só cresce. Quem olha só o fim conclui que a deriva foi menor do que chegou a ser. É a lição da régua, em outro assunto: o agregado esconde onde falhou.

??? question "3. O que a aresta `map → odom` vai passar a carregar, quando deixar de ser um substituto?"
    A **correção**: quanto a odometria já errou, medido contra o mapa. Enquanto ela vale zero, o robô acredita na própria odometria, e o laser "escorrega" para fora das paredes. Quando o SLAM a publica, o robô passa a saber onde está **em relação ao mapa**, e não só em relação ao ponto de partida.

### Para quem quiser ir até o fim

- **A [tarefa da Aula 10](tarefa-aula10-bringup-mundo-tf.md)** leva tudo isso para o **seu** projeto: um bloco cria o launch no seu pacote, e os seus nós sobem junto com o mundo. Ela está publicada, e pode ser feita no recesso.
- **Vai querer o Gazebo?** Leia a seção 1 do tutorial [Gazebo para o TP3](gazebo-para-o-tp3.md) **antes** de instalar qualquer coisa: a armadilha da versão custa uma tarde a quem instala primeiro e lê depois.
- **O orçamento de deriva do seu projeto** — quanto erro de posição ele tolera antes de fazer besteira — é o desafio da tarefa da Aula 10. Vale pensar nele com calma: é uma decisão de projeto, e não um cálculo.

## O que guardar, se você fez a trilha B

Os arquivos que as sessões B2 e B3 gravaram em `docs/evidencias/tp3/` (`frames.pdf`, `frames.gv`, as figuras da deriva) já são material do TP3. Guarde-os no repositório:

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina as variáveis — o bloco está no preparo da trilha B}"
cd "$PB_DIR" && git checkout dev
ls docs/evidencias/tp3/
git add docs/evidencias/tp3
git commit -m "Recesso: a arvore de TF e a deriva, com o mundo minimo"
git push origin dev
```

## Se der errado

| Sintoma | O que fazer |
|---|---|
| `Package '...' not found` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal |
| `package 'joint_state_publisher' not found`, no launch do `ex07` | faltou o `apt install` do preparo; ou suba sem o modelo: acrescente `modelo:=false` ao comando |
| `package 'meu_robo_description' not found` | o pacote não está no workspace: repita o preparo da trilha B; ou `modelo:=false` |
| `ros2 node list` vazio, ou `Node not found`, logo depois de subir | a descoberta leva um instante: espere dois segundos e repita |
| o YAML não muda nada | a chave não casa com o nome do nó: use `/**:` |
| `view_frames` gera um PDF vazio | o launch não está no ar: TF é fluxo, e não arquivo |
| o arquivo saiu `frames_2027-...pdf`, e não `frames.pdf` | faltou o `-o frames` |
| `tf2_echo` reclama de `frame does not exist` na primeira linha, e depois funciona | normal: ele ainda não tinha recebido a árvore |
| `/deriva` sempre `0.0` | o mundo subiu com `deriva:=0.0`, ou o robô não está andando |
| `No module named ex08_mundo` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal |
| `No module named 'cv2'` | `sudo apt install -y python3-opencv` (o OpenCV vem do apt, e não do pip) |
| `explorer.exe: command not found` | você não está no WSL2: abra o arquivo pelo gerenciador de arquivos da máquina virtual |

Travou, e nada aqui bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está. No recesso as respostas podem demorar mais — por isso cada bloco diz o que tem de aparecer.

## Na volta: Aula 10, segunda 25/01/2027

**O robô sai do lugar.** Um comando sobe o sistema inteiro; um mundo produz o dado dos sensores; e aparece o erro que não se cancela. Quem fez a trilha B chega tendo visto os três; quem não fez, vê na aula. Bom descanso.
