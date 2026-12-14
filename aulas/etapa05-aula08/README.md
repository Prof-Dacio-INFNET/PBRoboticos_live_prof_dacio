# Aula 8 — A régua, o detector treinado e o rastreamento; os parâmetros no arquivo

**Segunda, 07/12/2026 · Zoom · 1h30 · Etapa 5 · turma live**

!!! info "Os blocos 3 e 4 não couberam em 07/12 — e a entrega do TP2 passou para sexta, 18/12"
    Na aula foram dados os blocos 1 e 2 (a régua e o detector treinado). O rastreador (bloco 3) e os parâmetros no grafo (bloco 4) foram dados na **[Aula 9](../etapa06-aula09/index.md)**, em 14/12. Esta página continua sendo a referência dos quatro blocos, com todos os comandos.

[:material-file-pdf-box: Slides da Aula 8 (PDF)](apresentacao-aula08.pdf){ .md-button .md-button--primary }
[:material-clipboard-check: Tarefa: o rastreamento do seu projeto](../../tutoriais/tarefa-aula08-rastreamento-parametros.md){ .md-button }
[:material-file-document-check: TP2 — enunciado, checklist e gates](../../recursos/tp2.md){ .md-button }
[:material-code-tags: Exemplo `ex09-rastreamento`](../../exemplos/ex09-rastreamento/index.md){ .md-button }
[:material-code-tags: Exemplo `ex05-banco-de-provas`](../../exemplos/ex05-banco-de-provas/index.md){ .md-button }

## Como esta página funciona

A aula **demonstra**; a tarefa **executa**. Tudo o que foi mostrado ao vivo está aqui, com os comandos e com o que tem de aparecer — dá para refazer a aula inteira no seu ambiente. O que vai para o **seu** projeto está na [tarefa](../../tutoriais/tarefa-aula08-rastreamento-parametros.md), que não depende de você ter refeito esta página.

Sobre os blocos de comando: cada bloco diz, na primeira linha, **em qual terminal** ele roda, e pode ser **colado inteiro de uma vez**. Abaixo de cada bloco, **Tem de aparecer** diz o que você deve ver. Os números desta página vêm do **Ubuntu 22.04 com o ROS 2 Humble e o OpenCV do apt** (4.5.4); os do detector treinado podem diferir em um ou dois pontos na sua máquina.

## Cenas dos últimos episódios

**O que a Aula 7 deixou.** O servidor da ação foi revisado com a turma — as três funções, a ordem dentro do laço, os três casos ao vivo — e o TP2 foi lido. **Um bloco não coube: a régua.** Ele abre a aula de hoje, porque sem régua o resto não se mede. O texto completo desse bloco continua na [página da Aula 7](../etapa05-aula07/index.md#bloco-4-o-passo-seguinte-a-regua-antes-do-detector); aqui ele aparece resumido, com os comandos.

**As peças antigas que voltam hoje.**

| Peça | De onde vem | Onde entra hoje |
|---|---|---|
| A segmentação por cor, e a oclusão | Aula 3 | é o que se mede primeiro — e o que o detector treinado substitui |
| O banco de provas `ex05-banco-de-provas` | publicado com a Aula 7 | a régua: o mesmo vídeo e a mesma regra para todos os detectores |
| A mensagem de detecção (`Deteccao`, `Deteccoes`) | Aulas 4 e 5 | é o que o nó novo publica — sem mudar um campo |
| O servidor da ação `VarrerCena` | Aulas 5 e 6 | continua funcionando com o detector novo, sem mudar uma linha |
| Parâmetros em YAML | Aula 3 | agora com troca ao vivo, e com o nó recusando valor sem sentido |

## A ideia em uma frase

O miolo da percepção **troca** — sai a cor, entra um detector treinado com um rastreador —, a mensagem **fica**, e cada troca ganha um **número**, na mesma régua.

## O que você sai sabendo hoje, e o que isso vale no seu projeto

| Você sai sabendo | No seu projeto, isso vale |
|---|---|
| medir um detector com uma regra declarada antes de rodar | a métrica do rastreamento, que o TP2 pede |
| rodar um detector treinado (YOLO) com o OpenCV que já está instalado | o detector do seu objeto, sem instalar nada |
| o que um rastreador faz: prever, corrigir, sustentar | o "filtro para suavizar a trajetória", com a trilha e a caixa |
| ler o que o filtro compra e o que ele cobra | a justificativa da sua escolha, com dois pares de números |
| pôr os parâmetros num YAML, e trocar um com o nó no ar | a parametrização dinâmica do TP2, com a evidência |
| a ordem do que falta para entregar | saber por onde começar, e o que declarar |

## Bloco 1 — A régua (o bloco que ficou da Aula 7)

A segmentação por cor responde "onde há vermelho?", e nunca respondeu "onde há um tomate?". Um detector treinado troca regras por exemplos — mas "ficou melhor" continua sendo impressão. Por isso a régua vem **antes**: um número, produzido sobre **dado fixo**, por uma regra declarada **antes** de rodar.

> **taxa de alvo mantido** = quadros em que o detector achou o alvo no lugar certo, dividido pelos quadros em que o alvo **realmente** estava na cena.

"No lugar certo" é a caixa detectada sobrepondo bem a verdadeira (IoU de 0,5 ou mais). A outra metade da conta é o **falso positivo**: o detector "achou", e o alvo nem estava lá. Qual dos dois erros dói mais depende do domínio: num robô que **freia**, é o falso positivo (a freada fantasma); num que **conta**, é perder o alvo (contar a menos).

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
[ -d "$PB_DIR/ex05-banco-de-provas" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex05-banco-de-provas "$PB_DIR/"
[ -d "$PB_DIR/ex09-rastreamento" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex09-rastreamento "$PB_DIR/"
cd "$PB_DIR/ex05-banco-de-provas"
python3 gerar_video.py
python3 avaliar.py
```

**Tem de aparecer:** `cena.avi   240 quadros, 640x480 @ 20 fps`; depois um bloco por detector, e o placar. Dois segundos.

| detector por cor | taxa de alvo mantido | falso positivo |
|---|---|---|
| `hsv_ingenuo` | 66,2% (139 de 210) | 43,3% (13 de 30) |
| `hsv_com_area` | 94,8% | 6,7% |
| `hsv_adaptativo` | 100,0% | 10,0% |

Duas leituras. **A média esconde o modo de falha:** os 66,2% do `hsv_ingenuo` são 100% na cena normal e **0%** quando entra uma mancha vermelha maior — ele não erra um pouco em todo lugar, erra sempre num caso. **Sensibilidade e falso positivo sobem juntos:** o `hsv_adaptativo` acha o alvo sempre, e inventa mais. Esses três são regras escritas à mão. O próximo aprendeu com exemplos — e entra na mesma régua.

## Bloco 2 — O detector treinado

### Um YOLO sem instalar nada

O modelo é o **YOLOv4-tiny**, treinado no conjunto COCO: 80 classes de objetos do dia a dia. Quem o executa é o `cv2.dnn`, do OpenCV que veio pelo apt com o ROS 2 — **sem `torch`, sem `pip`, sem venv**. Os pesos (24 MB) ficam **fora** do repositório, em `~/pb-modelos/`: no repositório vai o nome do modelo e de onde ele veio.

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no Bloco 1}"
cd "$PB_DIR/ex09-rastreamento"
python3 baixar_modelo.py
python3 ver.py --listar-classes
```

**Tem de aparecer:** quatro linhas `baixando ...` (cerca de 32 MB, uma vez; nas seguintes, `ja existe`), `modelo e video em /home/<você>/pb-modelos`, e as 80 classes numa linha: `person, bicycle, car, ... orange, ... cup, ... cell phone, ...`.

A primeira pergunta do seu projeto está nessa lista: **qual dessas 80 classes é o seu objeto?**

### O detector, em quatro passos

Do arquivo `ex09_rastreamento/ex09_rastreamento/rastreio.py`:

```python
self.modelo = cv2.dnn_DetectionModel(cfg, pesos)                       # 1. carrega
self.modelo.setInputParams(size=(tamanho, tamanho),                    # 2. como a imagem entra
                           scale=1 / 255.0, swapRB=True)
ids, confs, caixas = self.modelo.detect(img, confThreshold=self.limiar,   # 3. detecta
                                        nmsThreshold=self.nms)
if classes and nome not in classes:                                    # 4. filtra pela classe
    continue
```

A linha que mais se erra é a segunda: o modelo foi treinado com cores de 0 a 1, em RGB; o OpenCV entrega de 0 a 255, em BGR. Sem ela o modelo **roda — e erra tudo, sem reclamar**. E o `confThreshold` é o primeiro parâmetro do seu sistema: o limiar de confiança.

### Na régua

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no Bloco 1}"
cd "$PB_DIR/ex09-rastreamento"
python3 medir.py --video
```

**Tem de aparecer** (uns vinte segundos): a pasta da régua, as classes do alvo (`apple`, `orange`, `sports ball`), a linha `custo` (cerca de 70 ms por quadro, uns 14 quadros por segundo — **o seu número será outro**), e dois blocos. O primeiro:

```text
=== yolo (cru: a deteccao mais confiante de cada quadro) ===
  taxa de alvo mantido :  32.9%   (69 de 210 quadros com alvo)
  falso positivo       :   0.0%   (0 de 30 quadros SEM alvo)
  --- por trecho ---
    normal                23.3% mantido
    oclusao              alvo ausente; 0 falso(s) positivo(s) em 30
    distrator vermelho    41.7% mantido
    luz caindo            33.3% mantido
```

**32,9%.** O detector por cor mais ingênuo fazia 66,2%. O YOLO foi treinado em **fotos**, e a cena do banco de provas é um **desenho**: ele chama o círculo vermelho de laranja, de maçã ou de bola — quando chama. **Treinado não é sinônimo de melhor: um modelo reconhece o que estava nos exemplos de treino.** E o outro número: falso positivo **zero** — na oclusão, ele não inventou nada.

O que isso vira no seu projeto:

- Qual classe do modelo é o seu objeto? Se nenhuma for, isso é um **achado** — e vai para o relatório.
- Três saídas honestas: usar uma classe **próxima**, dizendo que é aproximação; **manter a cor**, medida; ou treinar com fotos suas — o caminho certo, que não cabe nesta semana.
- O custo também é medida: 70 ms por quadro são 14 quadros por segundo. O seu robô precisa de quantos?
- O que se confere no TP2 é o modelo **nomeado**, a medida **feita** e a limitação **dita** — e não a versão do modelo.

### E no terreno dele?

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no Bloco 1}"
cd "$PB_DIR/ex09-rastreamento"
python3 ver.py
```

**Tem de aparecer** (uns vinte e cinco segundos):

```text
video    : /home/<você>/pb-modelos/vtest.avi (768x576), 300 quadros processados
alvo     : classes ['person']   limiar 0.25   max_perdidos 10
deteccoes: 6.6 por quadro, em media
o alvo seguido: detectado em 280 quadros, sustentado pelo filtro em 19, sem alvo em 1
saida    : saida_ver.avi, e tres quadros em saida_ver_*.png
```

Pessoas numa praça, filmadas de verdade: seis detecções e meia por quadro. Abra um dos quadros (no WSL2: `explorer.exe saida_ver_150.png`): a caixa **verde** é o alvo que o rastreador escolheu seguir; a linha é a **trilha**; as caixas cinza são as outras pessoas. Para o **seu** vídeo e a **sua** classe: `python3 ver.py --video meu.mp4 --classes cup`. Este script **mostra**; o `medir.py` **mede**.

## Bloco 3 — O rastreador

### Detectar não é rastrear

O detector olha **um quadro por vez**: não sabe que o alvo de agora é o mesmo de um instante atrás, e quando falha num quadro, o alvo some. O rastreador guarda um **estado** — onde o alvo está, e para onde vai — e, a cada quadro, **prevê**. Chegou uma detecção perto da previsão? **Corrige.** Não chegou? **Sustenta** o alvo só com a previsão, por um tempo. O filtro que faz isso é o **filtro de Kalman**, com um modelo de velocidade constante (o estado é posição e velocidade); ele está pronto no OpenCV (`cv2.KalmanFilter`). É ele que faz as duas coisas que o TP2 pede: **suaviza a trajetória**, e atravessa as falhas do detector.

### O rastreador, em quatro passos

Da função `atualizar`, no mesmo `rastreio.py`:

```python
previsto = self.kf.predict()                          # 1. prevê onde o alvo deve estar
for c in centros:                                     # 2. a detecção mais próxima da previsão
    d = ((c[0] - px) ** 2 + (c[1] - py) ** 2) ** 0.5
    if d <= dist:
        melhor, dist = c, d
if melhor is not None:
    self.kf.correct(...)                              # 3. achou: corrige
    self.perdidos = 0
else:
    self.perdidos += 1                                # 4. não achou: sustenta, e conta
    if self.perdidos > self.max_perdidos:
        self.reiniciar()                              #    passou do limite: desiste
```

O que você decide são três números, comentados no arquivo: por quantos quadros **sustentar** (`max_perdidos`), quão **perto** da previsão aceitar uma detecção (`porta_px`), e quanto **alisar** (`suavizacao`).

### Quanto isso vale — na régua

O segundo bloco da saída do `medir.py --video`, que você já rodou:

```text
=== yolo + rastreador (filtro de Kalman, max_perdidos=5) ===
  taxa de alvo mantido :  65.2%   (137 de 210 quadros com alvo)
  falso positivo       :  16.7%   (5 de 30 quadros SEM alvo)

=== o que o rastreador comprou, e o que ele cobrou ===
  alvo mantido   :  32.9% ->  65.2%
  falso positivo :   0.0% ->  16.7%
  quadros sustentados so pelo filtro (sem deteccao): 87 de 240
```

O **mesmo detector**, e o dobro de alvo mantido. Em 87 quadros o detector não viu nada, e o filtro sustentou o alvo no lugar certo — abra o `saida_rastreador_120.png`: é a caixa **âmbar**. E a conta chega: falso positivo de 0% para 16,7% — são os quadros em que o alvo passou atrás da barra, e o filtro continuou dizendo que ele estava lá.

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no Bloco 1}"
cd "$PB_DIR/ex09-rastreamento"
python3 medir.py --max-perdidos 15 | tail -4
```

**Tem de aparecer:** `alvo mantido 32.9% -> 71.4%` e `falso positivo 0.0% -> 50.0%`. Sustentar por mais tempo compra um pouco mais de alvo mantido, e cobra muito mais em falso positivo. **Não existe almoço grátis.**

A decisão é **quantos quadros sustentar**: 5 quadros, a 20 por segundo, são um quarto de segundo. Quanto o **seu** alvo pode sumir? Para o relatório: qual filtro, por quê, e os dois pares de números — sem e com.

## Bloco 4 — Tudo isso, no grafo

Até aqui, scripts. Agora o mesmo detector e o mesmo rastreador dentro de um **nó**, publicando a mensagem das Aulas 4 e 5, com os parâmetros num arquivo.

### O arquivo

```yaml
rastreador:
  ros__parameters:
    limiar_confianca: 0.25      # 0 a 1. Abaixo disto o detector descarta a detecção
    frequencia_hz: 5.0          # quantos quadros por segundo o nó processa
    max_perdidos: 10            # quadros que o filtro sustenta o alvo sem detecção
    classes_alvo: ['person']    # classes do modelo que valem como "o meu objeto"
    classe_publicada: pessoa    # o rótulo do SEU domínio, que vai na mensagem
    pasta_modelo: ~/pb-modelos
    tamanho_entrada: 416
    video: ~/pb-modelos/vtest.avi
    publicar_imagem: false
```

Tudo o que foi número até agora virou uma linha: o limiar, a frequência, o modelo — os três que o TP2 nomeia. E **duas classes**: a do modelo (`person`) e a publicada (`pessoa`), que é o rótulo do seu domínio.

### No ar

O pacote usa as mensagens do `pb_interfaces`, do exemplo `ex03-interfaces` (Aulas 4 e 5); e o último passo deste bloco usa o servidor da ação do `ex04-acoes` (Aulas 5 e 6). O bloco copia o que faltar.

```bash
# ── Terminal B · o mesmo ──────────────────────────────
: "${PB_WS:?defina PB_USER, PB_DIR e PB_WS — o bloco está no Bloco 1}"
source /opt/ros/humble/setup.bash
M=/tmp/PBRoboticos_live_prof_dacio/exemplos
[ -d "$PB_WS/src/pb_interfaces" ] || cp -r "$M/ex03-interfaces/pb_interfaces" "$PB_WS/src/"
[ -d "$PB_WS/src/ex03_percepcao" ] || cp -r "$M/ex03-interfaces/ex03_percepcao" "$PB_WS/src/"
[ -d "$PB_WS/src/ex04_acoes" ] || cp -r "$M/ex04-acoes/ex04_acoes" "$PB_WS/src/"
[ -d "$PB_WS/src/ex09_rastreamento" ] || cp -r "$M/ex09-rastreamento/ex09_rastreamento" "$PB_WS/src/"
cd "$PB_WS"
colcon build --packages-up-to ex09_rastreamento ex04_acoes --symlink-install
source install/setup.bash
ros2 pkg executables ex09_rastreamento
```

**Tem de aparecer:** `Summary: 4 packages finished` e a linha `ex09_rastreamento rastreador`.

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
timeout 6 ros2 topic hz /vision/deteccoes
```

**Tem de aparecer:** no Terminal A, `rastreador no ar - YOLOv4-tiny, classes ['person'] -> 'pessoa' - limiar 0.25 - 5.0 Hz - publica /vision/deteccoes e /vision/alvo`; no Terminal B, a lista de detecções — `classe: pessoa`, confiança entre 0,5 e 0,98, `x`, `y`, `area` — e `average rate: 5.0` (perto disso).

O tópico é o mesmo das Aulas 4 e 5, e a mensagem é a mesma. Mudou o que está por dentro — e uma coisa visível: a confiança agora é a **do modelo**, e não uma aproximação.

### Trocar um parâmetro com o nó no ar

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 param set /rastreador limiar_confianca 0.99
ros2 topic echo /vision/deteccoes --once --field total
ros2 param set /rastreador limiar_confianca 2.0
ros2 param set /rastreador limiar_confianca 0.25
ros2 param set /rastreador frequencia_hz 10.0
timeout 6 ros2 topic hz /vision/deteccoes
ros2 param dump /rastreador
```

**Tem de aparecer, na ordem:** `Set parameter successful`; `0` (às vezes `1`: eram seis ou sete); `Setting parameter failed: limiar_confianca tem de estar entre 0 e 1`; `Set parameter successful` duas vezes; `average rate: 10.0` (perto disso); e o YAML do estado atual do nó.

Sem parar o nó: o limiar sobe, e as detecções somem. Pede-se 2,0 — e o nó **recusa**, dizendo por quê: **parâmetro também se valida**. Dobra-se a frequência, e o tópico dobra. É isso que o TP2 chama de **alteração dinâmica em tempo de execução**; a evidência são essas linhas, gravadas num arquivo. E o `dump` devolve o estado atual, pronto para virar o seu YAML.

No código, é uma função registrada com `add_on_set_parameters_callback`: ela é chamada **antes** de o valor valer, e devolver `successful=False` recusa a troca. Alguns parâmetros (`video`, `pasta_modelo`) não trocam ao vivo — trocar o modelo exige recarregar —, e o nó diz isso: também é uma decisão, e está escrita.

### A ação da Aula 6, sem mudar uma linha

```bash
# ── Terminal C · o servidor da ação (ocupa o terminal) ──
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
source /opt/ros/humble/setup.bash
source "$PB_WS/install/setup.bash"
ros2 run ex04_acoes servidor_varredura
```

```bash
# ── Terminal B · com os Terminais A e C no ar ─────────
ros2 action send_goal /varrer_cena pb_interfaces/action/VarrerCena "{duracao_s: 4.0, classe_alvo: 'pessoa', minimo_para_parar: 0}"
```

**Tem de aparecer:** `Goal accepted`, e quatro segundos depois `total_visto: 7` (ou perto disso), `quadros_analisados: 40` (o nó ficou a 10 Hz desde o bloco anterior: dez mensagens por segundo, durante quatro segundos; a 5 Hz seriam 20 — o parâmetro trocado ao vivo mudou o que a ação viu), `resumo: varredura completa de 4.0s` e `Goal finished with status: SUCCEEDED`.

O servidor de duas semanas atrás não sabe que a percepção trocou: assina o mesmo tópico, lê a mesma mensagem — e conta pessoas. **Foi para isto que a mensagem veio antes do detector: o miolo troca, o contrato fica.** Depois: `Ctrl+C` nos Terminais A e C.

## Bloco 5 — O que falta para entregar

**A ordem** — que é também a ordem de prioridade, para quem está atrás:

1. O **servidor da ação**, cancelando — [tarefa da Aula 6](../../tutoriais/tarefa-aula06-servidor-acao.md).
2. O **detector** sobre o seu objeto — ou o achado de que nenhuma classe serve.
3. O **rastreador**, com a trilha e os dois pares de números.
4. O **nó** publicando a sua mensagem, com os parâmetros no arquivo e uma troca ao vivo.
5. O **URDF**, e o relatório.

Os passos 2 a 5 são a [tarefa desta aula](../../tutoriais/tarefa-aula08-rastreamento-parametros.md).

**O URDF.** Links, juntas, a câmera e os sensores — coerente com o seu robô, sem enfeite. O exemplo `ex06-urdf` traz um robô mínimo com câmera, e o tutorial [URDF, TF e RViz2](../../tutoriais/urdf-tf-rviz2.md) faz os três passos, com a instalação: **validar** (`check_urdf`), **ver** (RViz2) e **ler a árvore de TF**. Adaptar é trocar medidas e posições.

**A entrega.** No **Moodle**, a entrega oficial: o PDF do relatório, o ZIP do código e os links. No **GitHub**, complementar e obrigatório: `main`, a branch de entrega e a tag. As evidências numa pasta só; o vídeo, de até cinco minutos. As datas e o roteiro estão em [TP2 — o que se entrega](../../recursos/tp2.md#o-que-se-entrega).

!!! tip "Não vai dar tempo de tudo?"
    A regra é a do TP1: entregue o que **funciona**, e **declare** o que não funciona — e por quê. Um relatório honesto sobre metade vale mais que um silêncio sobre o todo.

## Alternativa opcional: YOLOv8, pela `ultralytics`

!!! warning "Opcional, e não demonstrado em aula"
    Este caminho **não foi validado** no ambiente da disciplina: está aqui para quem já conhece a biblioteca e quer usá-la. O caminho demonstrado, medido e com suporte é o do Bloco 2 (`cv2.dnn` com o YOLOv4-tiny). O que se confere no TP2 é a medida e a justificativa, e não a versão do modelo.

A `ultralytics` traz modelos mais novos (YOLOv8, YOLO11) e um rastreador pronto (`model.track`). Ela instala o `torch` (centenas de megabytes) e uma versão do `numpy` mais nova que a do apt — por isso ela vai **num venv**, com `uv`, e nunca no Python do sistema (nunca `sudo`, nunca `--system`).

```bash
# ── Terminal B · OPCIONAL · não validado em aula ──────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no Bloco 1}"
cd "$PB_DIR"
uv venv --system-site-packages .venv-yolo
source .venv-yolo/bin/activate
uv pip install ultralytics
python3 -c "from ultralytics import YOLO; r = YOLO('yolov8n.pt').track(source='$HOME/pb-modelos/vtest.avi', classes=[0], persist=True, save=True, verbose=False); print(len(r), 'quadros')"
deactivate
```

Três avisos, para quem for por aqui: (1) acrescente `.venv-yolo/` e `runs/` ao `.gitignore` — venv e saídas não vão para o repositório; (2) o `numpy` novo, dentro do venv, pode conflitar com pacotes do ROS 2 compilados contra o `numpy` do apt (o `cv_bridge`, por exemplo): se o nó quebrar dentro do venv, use a biblioteca só para **medir e gerar o vídeo**, e mantenha o nó com o `cv2.dnn`; (3) no relatório, diga qual modelo, de onde veio, e meça — a régua do `ex05` continua valendo.

## A tarefa da semana

[O detector e o rastreador no seu projeto, medidos; os parâmetros no arquivo](../../tutoriais/tarefa-aula08-rastreamento-parametros.md) — a última tarefa do TP2.

**O que fazer.** O detector e o rastreador sobre o **seu** objeto, medidos sem e com o filtro; o nó do **seu** pacote publicando a **sua** mensagem, com os parâmetros num YAML e um deles trocado ao vivo; e o URDF do seu robô.

**O que usar.** O exemplo `ex09-rastreamento`, copiado para o **seu** pacote pelo bloco do passo 1; a régua do `ex05-banco-de-provas`; o tutorial de URDF.

**Como adequar ao seu projeto.** A classe do modelo que é o seu objeto; o rótulo que o seu nó publica; o seu vídeo; e por quantos quadros sustentar o alvo.

**Como saber que terminou.** A trilha está no quadro (`rastreamento.png`), os dois pares de números estão escritos e lidos (`metrica-tracking.md`), e um parâmetro foi trocado com o nó no ar, com uma troca recusada (`parametros.txt`) — tudo em `docs/evidencias/tp2/`.

## Socorro rápido

| Sintoma | O que fazer |
|---|---|
| `modelo nao encontrado: ...` | o download não foi feito, ou não terminou: `python3 baixar_modelo.py`, na pasta `ex09-rastreamento` |
| `nao achei o ex05-banco-de-provas`, ou `falta o cena.avi` | rode o bloco do Bloco 1 (ele copia o `ex05` e gera o vídeo) |
| `ModuleNotFoundError: No module named 'cv2'` | `sudo apt install -y python3-opencv` (o OpenCV vem do apt, e não do pip) |
| `module 'cv2' has no attribute 'dnn_DetectionModel'` | você está num venv com outro OpenCV: saia dele (`deactivate`) |
| os números do `medir.py` diferem dos da página em um ou dois pontos | é a máquina e a versão do OpenCV. Use os **seus**, e diga em que ambiente mediu |
| `Package 'ex09_rastreamento' not found` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal, depois do build |
| `ModuleNotFoundError: No module named 'pb_interfaces'` | o `pb_interfaces` não está no workspace: o bloco "No ar" o copia e compila |
| o `total` não caiu depois do `param set ... 0.99` | repita a linha do `echo`: o total varia de quadro para quadro |
| `Node not found` no `ros2 param` | o launch não está no ar no Terminal A |
| a ação termina `abortada: percepcao muda` | o rastreador não está no ar: sem ele, ninguém publica `/vision/deteccoes` |
| `explorer.exe: command not found` | você não está no WSL2: abra o PNG pelo gerenciador de arquivos da máquina virtual |

Travou, e nada aqui bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está.

## Próximo encontro: Aula 9, segunda 14/12

**Depois do recesso, o robô sai do lugar.** Um mundo simulado, a odometria que erra, e o mapa que corrige. Antes disso: a [Aula 9](../etapa06-aula09/index.md) (14/12), com o rastreador e os parâmetros, e a entrega do TP2, na sexta, 18/12, no Moodle.
