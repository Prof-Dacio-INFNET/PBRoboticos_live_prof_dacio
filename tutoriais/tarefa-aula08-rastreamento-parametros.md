---
titulo: "Tarefa da Aula 8 — o detector e o rastreador no seu projeto, medidos; os parâmetros no arquivo"
aula: 8
etapa: 5
data_aula: 2026-12-07
prazo: 2026-12-18
obrigatoria: true
vira_no_tp: "TP2 — rastreamento, métrica, parâmetros dinâmicos e URDF"
---

# Tarefa da Aula 8 — o detector e o rastreador no seu projeto, medidos; os parâmetros no arquivo

**Publicada em 07/12/2026 · é a última tarefa do TP2: fecha junto com a entrega, sexta 18/12, 23h59 (adiada de 11/12) · push na `dev`**

!!! info "O rastreador e os parâmetros foram demonstrados na Aula 9 (14/12)"
    Os dois blocos não couberam na Aula 8. A [página da Aula 9](../aulas/etapa06-aula09/index.md) traz o roteiro do que foi mostrado; os comandos continuam na [página da Aula 8](../aulas/etapa05-aula08/index.md), blocos 3 e 4. Esta tarefa não mudou.

!!! danger "Antes: o seu pacote de interfaces"
    O nó desta tarefa publica a **sua** mensagem de detecção. Sem a [tarefa da Aula 4](tarefa-aula04-interfaces.md) (o pacote de interfaces, com a mensagem), não há o que publicar. Esta tarefa **não** depende do servidor da ação: se a [tarefa da Aula 6](tarefa-aula06-servidor-acao.md) ainda não fechou, faça-a primeiro — ela vem antes na ordem do que falta —, mas uma não trava a outra.

## Cenas dos últimos episódios

Na Aula 7 ficou combinada a régua: **taxa de alvo mantido** e **falso positivo**, medidos sobre um vídeo fixo. Na Aula 8 o detector por cor deu lugar a um **detector treinado** (YOLOv4-tiny, pelo OpenCV que você já tem), entrou um **rastreador** com filtro de Kalman, e os dois foram para a régua: o detector sozinho manteve o alvo em 32,9% dos quadros, sem inventar nada; com o rastreador, 65,2% — e 16,7% de falso positivo. Depois o mesmo código virou um **nó**, publicando a mensagem das Aulas 4 e 5, com os parâmetros num arquivo YAML e um deles trocado com o nó no ar. A [página da Aula 8](../aulas/etapa05-aula08/index.md) tem tudo isso, com os comandos.

## As quatro perguntas

**O que fazer.** O detector e o rastreador rodando sobre o **seu** objeto, medidos sem e com o filtro; o nó de rastreamento do **seu** pacote publicando a **sua** mensagem, com os parâmetros num YAML; um parâmetro trocado com o nó no ar; e o URDF do seu robô.

**O que usar.** O exemplo [`ex09-rastreamento`](../exemplos/ex09-rastreamento/index.md), copiado para o **seu** pacote pelo bloco do passo 1; a régua do [`ex05-banco-de-provas`](../exemplos/ex05-banco-de-provas/index.md); e o tutorial [URDF, TF e RViz2](urdf-tf-rviz2.md), com o exemplo `ex06-urdf`.

**Como adequar ao seu projeto.** Quatro decisões: qual **classe do modelo** é o seu objeto (ou a constatação de que nenhuma é); qual **rótulo** o seu nó publica; qual é o **vídeo** do seu objeto; e por **quantos quadros** vale a pena sustentar um alvo que o detector deixou de ver.

**Como saber que terminou.** Em `docs/evidencias/tp2/` existem `metrica-tracking.md` (sem nenhum `ESCREVA AQUI`), `rastreamento.png` (a caixa e a trilha), `rastreamento-topico.txt` (a sua mensagem), `parametros.txt` (uma troca aceita e uma recusada) e as evidências do URDF. O passo 7 confere.

**A ordem, se o tempo estiver curto:** passos 1 a 5 (uma hora e meia, sem o URDF); depois o passo 6. O que não ficar pronto se **declara** no relatório — é a regra do TP1, e ela continua valendo.

## 1. Copie o detector e o rastreador para o seu pacote

Dois nomes, no primeiro bloco: o pacote dos **seus** nós e o seu pacote de interfaces. O bloco copia os dois exemplos de medição para dentro do seu repositório, leva o `rastreio.py`, o `rastreador.py` e o YAML para o seu pacote (trocando o `pb_interfaces` pelo seu pacote de interfaces), registra o executável no `setup.py` e baixa o modelo. Ele pode ser repetido: não sobrescreve o que você já editou.

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
export PB_PKG=visao_pomar                  # ← troque: o pacote dos SEUS nós
export PB_IFACE=pomar_interfaces           # ← troque: o SEU pacote de interfaces
source /opt/ros/humble/setup.bash

cd "$PB_DIR" && git checkout dev
rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
E=/tmp/PBRoboticos_live_prof_dacio/exemplos
R="$E/ex09-rastreamento/ex09_rastreamento"
ls "$PB_WS/src/$PB_IFACE/msg/Deteccao.msg" "$PB_WS/src/$PB_IFACE/msg/Deteccoes.msg" "$PB_WS/src/$PB_PKG/setup.py"
[ -d "$PB_DIR/ex05-banco-de-provas" ] || cp -r "$E/ex05-banco-de-provas" "$PB_DIR/"
[ -d "$PB_DIR/ex09-rastreamento" ] || cp -r "$E/ex09-rastreamento" "$PB_DIR/"
cd "$PB_WS/src/$PB_PKG"
mkdir -p config
[ -e "$PB_PKG/rastreio.py" ] || cp "$R/ex09_rastreamento/rastreio.py" "$PB_PKG/rastreio.py"
[ -e "$PB_PKG/rastreador.py" ] || sed "s/pb_interfaces/$PB_IFACE/g" "$R/ex09_rastreamento/rastreador.py" > "$PB_PKG/rastreador.py"
[ -e config/rastreador.yaml ] || cp "$R/config/rastreador.yaml" config/rastreador.yaml
grep -q "rastreador = " setup.py || sed -i "s|'console_scripts': \[|'console_scripts': [\n        'rastreador = $PB_PKG.rastreador:main',|" setup.py
grep -q "<depend>$PB_IFACE</depend>" package.xml || sed -i "s|  <export>|  <depend>$PB_IFACE</depend>\n  <export>|" package.xml
cd "$PB_DIR"
grep -q "saida_\*.avi" .gitignore 2>/dev/null || printf '%s\n' '' '# videos gerados pelos exemplos: grandes, e refeitos com um comando' 'saida_*.avi' 'cena.avi' >> .gitignore
python3 ex09-rastreamento/baixar_modelo.py
grep -n "rastreador = " "$PB_WS/src/$PB_PKG/setup.py"
grep -n "^from $PB_IFACE" "$PB_WS/src/$PB_PKG/$PB_PKG/rastreador.py"
```

**Tem de aparecer:** os três caminhos do `ls` (as duas mensagens do seu pacote de interfaces e o `setup.py` do seu pacote); quatro linhas do download (`baixando ...` na primeira vez; cerca de 32 MB, em `~/pb-modelos/`, **fora** do repositório); a linha do `setup.py` com `rastreador = `; e o `import` no nó: `from <o seu pacote de interfaces>.msg import Deteccao, Deteccoes`.

Se o `ls` der `No such file` numa das mensagens, a sua mensagem de detecção tem **outro nome**: o bloco funciona igual, e o passo 3 diz o que trocar no `rastreador.py`. Se der no `setup.py`, um dos dois nomes está errado.

Se o primeiro `grep` do fim não mostrar nada, o seu `setup.py` tem um formato diferente do padrão: acrescente à mão, em `console_scripts`, a linha `'rastreador = <o seu pacote>.rastreador:main',`.

## 2. Compile, e veja o rastreador no ar — ainda com o vídeo de teste

Rodar antes de mudar: se algo quebrar depois, você sabe que foi a sua alteração.

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_IFACE:?defina PB_USER, PB_DIR, PB_WS, PB_PKG e PB_IFACE — o bloco está no passo 1}"
cd "$PB_WS"
colcon build --packages-up-to "$PB_PKG" --symlink-install
source install/setup.bash
ros2 pkg executables "$PB_PKG" | grep rastreador
```

**Tem de aparecer:** `Summary: 2 packages finished` e a linha `<o seu pacote> rastreador`.

Pare qualquer launch de exemplo que esteja no ar: ele publica `/vision/deteccoes` com o tipo do `pb_interfaces`, e o seu nó publica com o tipo do **seu** pacote — um tópico não pode ter dois tipos.

```bash
# ── Terminal A · o SEU rastreador (ocupa o terminal) ──
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
export PB_PKG=visao_pomar                  # ← troque: o pacote dos SEUS nós
source /opt/ros/humble/setup.bash
source "$PB_WS/install/setup.bash"
ros2 run "$PB_PKG" rastreador --ros-args --params-file "$PB_WS/src/$PB_PKG/config/rastreador.yaml"
```

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
ros2 topic info /vision/deteccoes
ros2 topic echo /vision/deteccoes --once
```

**Tem de aparecer:** no Terminal A, `rastreador no ar - YOLOv4-tiny, classes ['person'] -> 'pessoa' - limiar 0.25 - 5.0 Hz - publica /vision/deteccoes e /vision/alvo`, e a cada dois segundos `quadro N: 6 deteccao(oes); alvo detectado`; no Terminal B, `Type: <o seu pacote de interfaces>/msg/Deteccoes` e a lista de detecções, com `classe: pessoa`.

O `--params-file` aponta para o YAML **no seu pacote**: é esse arquivo que você vai editar, e não precisa compilar de novo depois de mexer nele. Depois: `Ctrl+C` no Terminal A.

## 3. Adapte: a classe, o rótulo, o vídeo — as decisões do seu domínio

**A classe.** O modelo conhece 80 classes de objetos do dia a dia, com os nomes em inglês. Qual delas é o seu objeto?

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no passo 1}"
cd "$PB_DIR/ex09-rastreamento"
python3 ver.py --listar-classes
```

Três respostas possíveis, e as três valem — desde que **ditas** no `metrica-tracking.md`:

| A sua situação | O que fazer |
|---|---|
| o objeto está na lista (`person`, `car`, `bottle`, `cup`, `apple`, `potted plant`...) | use essa classe |
| não está, mas uma classe **próxima** responde (`orange` para tomate, `sports ball` para uma fruta redonda) | use a próxima, e diga que é uma aproximação — com o número que ela dá |
| nada na lista serve | isso é um **achado**: registre o teste (qual classe tentou, quanto deu), mantenha o seu detector por cor da Aula 3 e meça-o. Treinar um modelo com fotos suas é o caminho certo, e não cabe nesta semana |

**O vídeo.** Dez a vinte segundos do seu objeto, gravados com o celular, bastam. Vídeo **não vai para o Git** (é a regra da disciplina para arquivos grandes): ele fica em `~/pb-modelos/`, ao lado do modelo, com o nome `alvo.mp4` — e o relatório diz de onde ele veio. No WSL2, o bloco abaixo abre essa pasta no Explorador de Arquivos do Windows: arraste o vídeo para lá.

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no passo 1}"
mkdir -p "$HOME/pb-modelos" && cd "$HOME/pb-modelos"
explorer.exe . || true
```

No VirtualBox, use a pasta compartilhada, ou grave com a webcam da própria máquina virtual. **Não tem como gravar até a entrega?** Use o vídeo de teste (`~/pb-modelos/vtest.avi`, com a classe `person`) e **declare** que o detector não foi testado sobre o seu objeto: é uma limitação dita, e não uma falha escondida.

**O teste.** Troque a classe na primeira linha, e rode:

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no passo 1}"
export PB_CLASSE=cup                       # ← troque: a classe do modelo que é o SEU objeto
export PB_VIDEO="$HOME/pb-modelos/alvo.mp4"   # ← troque, se o seu vídeo tem outro nome
cd "$PB_DIR/ex09-rastreamento"
du -h "$PB_VIDEO"
python3 ver.py --video "$PB_VIDEO" --classes "$PB_CLASSE"
```

**Tem de aparecer:** o tamanho do vídeo; e o resumo — `deteccoes: ... por quadro, em media` e `o alvo seguido: detectado em ... quadros, sustentado pelo filtro em ..., sem alvo em ...`. Abra um dos `saida_ver_*.png` (no WSL2: `explorer.exe saida_ver_075.png`): a caixa **verde** é o alvo visto pelo detector; a **âmbar**, o alvo sustentado só pelo filtro; a linha é a trilha.

Se saiu `detectado em 0 quadros`, o modelo não reconhece o seu objeto como essa classe: tente outra classe, baixe o limiar (`--limiar 0.15`), ou fique com a terceira linha da tabela acima.

**O YAML.** Abra `ros2_ws/src/<o seu pacote>/config/rastreador.yaml` e troque **três linhas**: `classes_alvo` (a classe do modelo, entre colchetes e aspas: `['cup']`), `classe_publicada` (o rótulo do **seu** domínio, o mesmo que o seu servidor da ação procura: `caneca`, `tomate_maduro`, `peca_ok`) e `video` (o caminho do seu vídeo: `~/pb-modelos/alvo.mp4`). Suba o nó de novo (o bloco do Terminal A do passo 2, com a seta para cima) e confira no Terminal B, com `ros2 topic echo /vision/deteccoes --once`, que a classe publicada é a sua.

**Se a sua mensagem tem outro nome ou outros campos.** No `rastreador.py` do seu pacote, a mensagem é montada num lugar só: a função `tick`. Troque o `import` do topo e as linhas que preenchem `classe`, `confianca`, `x`, `y`, `area` e `total` pelos campos da **sua** mensagem. Confira os nomes com `ros2 interface show <o seu pacote de interfaces>/msg/<a sua mensagem>`.

## 4. Meça: sem o filtro e com o filtro

Duas medidas. A primeira, **na régua** — a cena gerada, que tem a resposta certa quadro a quadro: é ela que dá a taxa de alvo mantido e o falso positivo. A segunda, **no seu vídeo** — que não tem resposta certa, e por isso mede outra coisa: em quantos quadros o alvo foi visto, e em quantos só o filtro o sustentou.

```bash
# ── Terminal B · herda as variáveis dos passos 1 e 3 ──
: "${PB_VIDEO:?defina PB_CLASSE e PB_VIDEO — o bloco está no fim do passo 3}"
cd "$PB_DIR/ex05-banco-de-provas" && python3 gerar_video.py
cd "$PB_DIR/ex09-rastreamento"
python3 medir.py --video | tee /tmp/medir.txt
python3 ver.py --video "$PB_VIDEO" --classes "$PB_CLASSE" | tee /tmp/ver.txt
mkdir -p "$PB_DIR/docs/evidencias/tp2"
cp "$(ls saida_ver_*.png | head -1)" "$PB_DIR/docs/evidencias/tp2/rastreamento.png"
M="$PB_DIR/docs/evidencias/tp2/metrica-tracking.md"
[ -e "$M" ] || cat > "$M" <<EOF
# Métrica do rastreamento — TP2

## O modelo

YOLOv4-tiny, pré-treinado no conjunto COCO (80 classes), executado pelo cv2.dnn do OpenCV $(python3 -c 'import cv2; print(cv2.__version__)').
Configuração e pesos: github.com/AlexeyAB/darknet (yolov4-tiny.cfg, yolov4-tiny.weights). Fora do repositório, em ~/pb-modelos/.
Classe do modelo usada como alvo: $PB_CLASSE.

ESCREVA AQUI: por que esta classe é o seu objeto, é uma aproximação dele, ou não serve.

## Na régua (cena gerada, com a resposta certa): sem o filtro e com o filtro

~~~text
$(cat /tmp/medir.txt)
~~~

## No meu vídeo (sem resposta certa): em quantos quadros o alvo foi visto, e em quantos foi sustentado

~~~text
$(cat /tmp/ver.txt)
~~~

## O que eu concluo

ESCREVA AQUI, em três ou quatro linhas: qual filtro suaviza a trajetória (Kalman, com modelo de velocidade constante) e o que ele faz; por quantos quadros o alvo é sustentado sem detecção (max_perdidos) e por que esse valor; e qual erro dói mais no seu domínio: perder o alvo, ou ver o que não existe.

## Limitações

ESCREVA AQUI: o que o detector não vê; em que ambiente os números foram medidos; e o que eles não medem.
EOF
ls -la "$PB_DIR/docs/evidencias/tp2/"
```

**Tem de aparecer:** as duas medições na tela (a primeira leva uns vinte segundos; na régua, perto de 32,9% → 65,2% de alvo mantido e 0,0% → 16,7% de falso positivo — **use os seus números**, que podem diferir em um ou dois pontos); e, na pasta de evidências, `metrica-tracking.md` e `rastreamento.png`.

Agora **abra o `metrica-tracking.md` e escreva** os três trechos marcados com `ESCREVA AQUI`. Os números já estão lá; o que se confere é a leitura que você faz deles. Uma boa conclusão cabe em quatro linhas: *"O filtro de Kalman dobrou a taxa de alvo mantido na régua (32,9% → 65,2%), ao custo de 16,7% de falso positivo durante a oclusão. No meu domínio — contar frutos —, perder o alvo é contar a menos, então aceito sustentar por 5 quadros; mais do que isso, o robô contaria frutos que saíram da cena."*

Os scripts medem com a cópia do `rastreio.py` que está em `ex09-rastreamento/`. Se você alterar o `rastreio.py` do **seu** pacote, copie-o por cima dessa cópia antes de medir de novo.

## 5. Troque um parâmetro com o nó no ar — e guarde a evidência

Com o **seu** rastreador no ar no Terminal A (o bloco do passo 2, com a seta para cima):

```bash
# ── Terminal B · com o Terminal A no ar ───────────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no passo 1}"
r() { echo "\$ $*"; "$@"; }
{
  r ros2 param get /rastreador limiar_confianca
  r ros2 topic echo /vision/deteccoes --once --field total
  r ros2 param set /rastreador limiar_confianca 0.99
  sleep 2
  r ros2 topic echo /vision/deteccoes --once --field total
  r ros2 param set /rastreador limiar_confianca 2.0
  r ros2 param set /rastreador limiar_confianca 0.25
  r ros2 param dump /rastreador
} 2>&1 | tee "$PB_DIR/docs/evidencias/tp2/parametros.txt"
ros2 topic echo /vision/deteccoes --once > "$PB_DIR/docs/evidencias/tp2/rastreamento-topico.txt"
```

**Tem de aparecer:** o limiar atual; o total de detecções; `Set parameter successful`; um total **menor** (com o limiar em 0,99 quase nada passa); `Setting parameter failed: limiar_confianca tem de estar entre 0 e 1` — o nó **recusa** o valor sem sentido, e diz por quê; `Set parameter successful` de novo; e o YAML do estado atual do nó. No Terminal A, a cada troca aceita: `parametro trocado ao vivo: limiar_confianca = 0.99`.

Se os dois totais saíram iguais, repita o bloco: o total varia de quadro para quadro. Continuou igual (o seu vídeo pode ter uma detecção só, muito confiante)? Troque de parâmetro: `ros2 param set /rastreador frequencia_hz 10.0`, e confira com `ros2 topic hz /vision/deteccoes` antes e depois. O que a evidência tem de mostrar é **efeito visível**: um número que mudou porque o parâmetro mudou.

Depois: `Ctrl+C` no Terminal A.

## 6. O URDF do seu robô

O caminho inteiro, com a instalação, está no tutorial [URDF, TF e RViz2](urdf-tf-rviz2.md). O mínimo para esta entrega:

1. **Passos 1 a 5** do tutorial: instalar, copiar o exemplo `ex06-urdf` para o seu workspace, validar com `check_urdf`, ver no RViz2, e gerar a árvore de TF.
2. A seção [Adapte para o seu projeto](urdf-tf-rviz2.md#adapte-para-o-seu-projeto): as medidas do **seu** robô, a câmera onde ela fica, e os sensores que o seu projeto usa — sem enfeite.
3. As evidências, em `docs/evidencias/tp2/`: o `frames.pdf` (a árvore de TF, **uma árvore só**) e um print do RViz2 com o modelo e a TF visíveis, salvo como `urdf-rviz.png`.

Se o RViz2 não abrir no seu ambiente, o tutorial tem uma [seção para isso](urdf-tf-rviz2.md#se-as-janelas-abrem-vazias-wsl2); e o `frames.pdf` sozinho, com a explicação, é evidência aceita — dita no relatório.

## 7. Verificação e commit

```bash
# ── Terminal B · com os terminais já parados ──────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no passo 1}"
cd "$PB_DIR"
grep -c "ESCREVA AQUI" docs/evidencias/tp2/metrica-tracking.md
grep -c "Set parameter successful" docs/evidencias/tp2/parametros.txt
grep -c "Setting parameter failed" docs/evidencias/tp2/parametros.txt
grep -c "classe:" docs/evidencias/tp2/rastreamento-topico.txt
ls docs/evidencias/tp2/
git status --short | grep -c "\.avi"
git add -A
git commit -m "Rastreamento do projeto: detector treinado e filtro, medidos; parametros em YAML com troca ao vivo"
git push origin dev
```

**Tem de aparecer, na ordem:** `0` (nenhum `ESCREVA AQUI` sobrando); `2` (duas trocas aceitas); `1` (uma recusada); `1` ou mais (a sua mensagem tem detecções); a pasta com `metrica-tracking.md`, `rastreamento.png`, `rastreamento-topico.txt` e `parametros.txt`, ao lado das evidências das tarefas anteriores (e do `frames.pdf` e do `urdf-rviz.png`, se o passo 6 já foi feito); `0` (nenhum vídeo gerado indo para o repositório); o commit e o push.

Se isso apareceu, a tarefa terminou — e o que falta é a **entrega**: o relatório, o vídeo, a branch `entrega-tp2` e a tag `tp2`. O roteiro está em [O que se entrega](../recursos/tp2.md#o-que-se-entrega), e o caminho do Git é o do [checklist de entrega](checklist-entrega-tp1.md), trocando `tp1` por `tp2`.

## Desafio (opcional): por quanto tempo acreditar?

O `max_perdidos` é a decisão mais cara do rastreador. Meça três valores na régua, e escolha um para o **seu** domínio — com os números na mão.

```bash
# ── Terminal B · herda as variáveis do passo 1 ────────
: "${PB_DIR:?defina PB_USER, PB_DIR e PB_WS — o bloco está no passo 1}"
cd "$PB_DIR/ex09-rastreamento"
python3 medir.py --max-perdidos 5 | tail -3
python3 medir.py --max-perdidos 15 | tail -3
python3 medir.py --max-perdidos 30 | tail -3
```

Acrescente ao `metrica-tracking.md` uma tabela com os três pares (alvo mantido, falso positivo) e duas frases: qual valor você escolhe, e o que ele custa. A cena tem 20 quadros por segundo: 5 quadros são um quarto de segundo; 30, um segundo e meio. Há um valor a partir do qual sustentar **piora** as duas medidas — a tabela mostra qual.

## O que esta tarefa adianta

Com esta tarefa, as quatro tarefas do [TP2](../recursos/tp2.md) estão cobertas: as interfaces (Aula 4), a ação com servidor e cliente (Aulas 5 e 6), o rastreamento com a métrica, e os parâmetros com o URDF. Falta juntar: o relatório, o vídeo e a entrega.

## Se der errado

| Sintoma | O que fazer |
|---|---|
| `No such file` no `ls` do passo 1, no `setup.py` | um dos dois nomes está errado: `ls "$PB_WS/src"` mostra os seus pacotes |
| `No such file` no `ls` do passo 1, nas mensagens | a sua mensagem tem outro nome: siga, e veja o fim do passo 3 |
| o download falha, ou para no meio | confira a rede, e repita `python3 ex09-rastreamento/baixar_modelo.py`: o que já baixou não é baixado de novo |
| `modelo nao encontrado: ...` | o download não terminou: `cd "$PB_DIR" && python3 ex09-rastreamento/baixar_modelo.py` |
| `ModuleNotFoundError: No module named '<o seu pacote de interfaces>'` | faltou o `source "$PB_WS/install/setup.bash"` neste terminal, depois do build |
| `No executable found` no `ros2 run` | o `setup.py` não tem a linha do `rastreador` (`grep -n rastreador setup.py`), ou faltou compilar e dar `source` |
| `AttributeError: 'Deteccao' object has no attribute ...` | a sua mensagem tem outros campos: é o fim do passo 3 |
| `nao abri o video ...` | o caminho no YAML está errado: confira com `ls`; o `~` vale, e aspas não são necessárias |
| `classe(s) que o modelo nao conhece` | o nome tem de ser idêntico ao da lista, em inglês: `python3 ver.py --listar-classes` |
| `detectado em 0 quadros` no seu vídeo | o modelo não vê o seu objeto como essa classe: outra classe, `--limiar 0.15`, ou a terceira linha da tabela do passo 3 |
| o nó sobe, mas com `classes ['person']`, e não com as suas | o `--params-file` aponta para outro arquivo, ou a primeira linha do YAML não é `rastreador:` (é o nome do nó) |
| o `ros2 topic echo` reclama de tipos incompatíveis no `/vision/deteccoes` | há um launch de exemplo no ar, publicando com o tipo do `pb_interfaces`: pare-o |
| `Node not found` no `ros2 param` | o rastreador não está no ar no Terminal A, ou o nó tem outro nome: `ros2 node list` |
| `explorer.exe: command not found` | você não está no WSL2: copie o vídeo pela pasta compartilhada da máquina virtual |

Travou, e nada aqui bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está.
