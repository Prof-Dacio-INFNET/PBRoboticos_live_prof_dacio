# Os exemplos mudaram de nome (30/11/2026)

**O que mudou.** As pastas e os pacotes dos exemplos tinham o número da aula da turma **presencial**, de onde vieram — e por isso apareciam coisas como `aula09-metrica` na Aula 7 desta turma. A partir de 30/11 eles têm uma **sequência própria desta turma**: `ex01`, `ex02`, … na ordem em que aparecem aqui, seguidos do que fazem. O conteúdo dos exemplos **não mudou**: só os nomes.

**O que você precisa fazer** depende de você já ter copiado algum exemplo. Na maioria dos casos é **nada**, ou **um bloco de comandos**. Nada do que você fez se perde.

## A tabela de nomes

| Aula(s) desta turma | Pasta antiga | Pasta nova | Pacote ROS antigo | Pacote ROS novo |
|---|---|---|---|---|
| Aula 2 | `exemplos/aula02-comunicacao` | `exemplos/ex01-comunicacao` | `aula02_comunicacao` | `ex01_comunicacao` |
| Aula 3 | `exemplos/aula03-visao` | `exemplos/ex02-visao-por-cor` | `aula03_visao` | `ex02_visao` |
| Aulas 4 e 5 | `exemplos/aula06-interfaces` | `exemplos/ex03-interfaces` | `aula06_percepcao` | `ex03_percepcao` |
| Aulas 4 e 5 | (a mesma pasta) | (a mesma pasta) | `pb_interfaces` | `pb_interfaces` — **não mudou** |
| Aulas 5 e 6 | `exemplos/aula07-acoes` | `exemplos/ex04-acoes` | `aula07_acoes` | `ex04_acoes` |
| Aula 7 | `exemplos/aula09-metrica` | `exemplos/ex05-banco-de-provas` | — (não é pacote ROS) | — |
| adiante | `exemplos/aula09-urdf` | `exemplos/ex06-urdf` | `meu_robo_description` | **não mudou** |
| adiante | `exemplos/aula10-bringup` | `exemplos/ex07-bringup` | `aula10_bringup` | `ex07_bringup` |
| adiante | `exemplos/aula11-mundo` | `exemplos/ex08-mundo` | `aula11_mundo` | `ex08_mundo` |
| extra | `exemplos/aula07-demo-visual` | `exemplos/extra-demo-visual` | `demo_visual` | **não mudou** |

Um comando antigo vira o novo trocando só o nome do pacote:

| Antes | Agora |
|---|---|
| `ros2 launch aula03_visao visao.launch.py` | `ros2 launch ex02_visao visao.launch.py` |
| `ros2 launch aula06_percepcao percepcao.launch.py classe:=tomate_maduro` | `ros2 launch ex03_percepcao percepcao.launch.py classe:=tomate_maduro` |
| `ros2 launch aula07_acoes varredura.launch.py classe:=tomate_maduro` | `ros2 launch ex04_acoes varredura.launch.py classe:=tomate_maduro` |
| `ros2 run aula07_acoes cliente_varredura ...` | `ros2 run ex04_acoes cliente_varredura ...` |

## O que NÃO mudou

- O pacote `pb_interfaces`, e tudo o que ele define: `Deteccao`, `Deteccoes`, `StatusVisao`, `VarrerCena`.
- Os nomes dos nós, dos tópicos, dos serviços e da ação (`/vision/deteccoes`, `/vision/status`, `/varrer_cena`), dos executáveis (`detector`, `servidor_varredura`, `cliente_varredura`) e dos arquivos de launch.
- Os nomes das páginas de aula, dos guias de estudo e das tarefas — esses sempre seguiram a numeração desta turma.
- **O seu pacote, o seu pacote de interfaces, a sua ação e as suas evidências.** Nada do que é seu muda de nome por causa disto.
- Os prazos.

## O que fazer, conforme o seu caso

### Caso 1 — nunca copiei um exemplo para o meu workspace

Nada. As páginas já estão com os nomes novos: siga-as como estão.

### Caso 2 — copiei e compilei exemplos com o nome antigo

É o caso de quem fez o guia de estudo da Aula 4, da Aula 5 ou da Aula 6. Os seus pacotes antigos **continuam funcionando** com os comandos antigos; mas as páginas agora usam os nomes novos, e misturar os dois confunde. O bloco troca os dois pacotes de exemplo pelos de nome novo, **guardando os antigos numa pasta fora do workspace** (não apaga nada do que você editou):

```bash
# ── Terminal B · uma vez ──────────────────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"
source /opt/ros/humble/setup.bash

rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
M=/tmp/PBRoboticos_live_prof_dacio/exemplos
G="$HOME/pb-exemplos-antigos-$(date +%Y%m%d-%H%M%S)" && mkdir -p "$G"
cd "$PB_WS/src"
for p in aula06_percepcao aula07_acoes; do [ -d "$p" ] && mv "$p" "$G/"; done
[ -d pb_interfaces ] || cp -r "$M/ex03-interfaces/pb_interfaces" .
[ -d ex03_percepcao ] || cp -r "$M/ex03-interfaces/ex03_percepcao" .
[ -d ex04_acoes ] || cp -r "$M/ex04-acoes/ex04_acoes" .
cd "$PB_WS" && rm -rf build/aula06_percepcao build/aula07_acoes install/aula06_percepcao install/aula07_acoes
colcon build --packages-up-to ex03_percepcao ex04_acoes --symlink-install
source install/setup.bash
ros2 pkg executables ex03_percepcao
ros2 pkg executables ex04_acoes
ls "$G"
```

**Tem de aparecer:** `Summary: 3 packages finished`; os executáveis `ex03_percepcao detector` e `ex03_percepcao monitor`; `ex04_acoes cliente_varredura` e `ex04_acoes servidor_varredura`; e, no `ls`, os pacotes antigos que foram guardados (a lista fica vazia se você não tinha nenhum). **Abra terminais novos** depois disso: os antigos ainda guardam o `source` dos pacotes que saíram, e mostram avisos de `AMENT_PREFIX_PATH` — são inofensivos.

Se o seu repositório tinha os pacotes antigos commitados, o `git status` vai mostrar as pastas antigas como removidas e as novas como não rastreadas: é o esperado. Um commit resolve: `git add -A ros2_ws/src && git commit -m "Exemplos com os nomes novos (ex03_percepcao, ex04_acoes)"`.

### Caso 3 — o meu pacote de visão ainda se chama `aula03_visao`

Esse pacote é **seu** desde a tarefa da Aula 3 — é nele que estão os seus nós. Ele **não precisa mudar** por causa desta troca, e os seus comandos continuam valendo. Onde as páginas mostram `ex02_visao`, use o nome do seu pacote.

A tarefa da Aula 3 já pedia um nome do seu domínio (`visao_pomar`, `percepcao_estoque`); se você ainda não trocou, este é um bom momento, e o caminho é o do tutorial [renomear um pacote ROS 2](../tutoriais/renomear-pacote-ros2.md). Não renomeie para `ex02_visao`: esse é o nome do exemplo, e não do seu projeto.

### Caso 4 — editei arquivos dentro de um exemplo

Por exemplo: você tirou as duas linhas do `servidor_varredura.py` (o caso 2 da Aula 6), ou mudou o `PERIODO_S` no desafio. O bloco do caso 2 **não apaga** a sua versão: ela está na pasta `~/pb-exemplos-antigos-...`, e o exemplo novo vem no estado original. Para ver o que você tinha mudado:

```bash
# ── Terminal B · depois do bloco do caso 2 ────────────
G=$(ls -d "$HOME"/pb-exemplos-antigos-* | tail -1)
diff "$G/aula07_acoes/aula07_acoes/servidor_varredura.py" "$HOME/pb-live-$PB_USER/ros2_ws/src/ex04_acoes/ex04_acoes/servidor_varredura.py"
```

**Tem de aparecer:** só diferenças em **comentários** (o nome dos pacotes, e uma explicação que foi reescrita) — e, se você tinha editado o arquivo, as suas edições. O que é trabalho seu de verdade (o `servidor_acao.py` e o `cliente_acao.py` da tarefa da Aula 6) está no **seu** pacote, e não foi tocado.

### Caso 5 — as minhas evidências e os meus commits têm os nomes antigos

Valem como estão. **Não refaça** evidência por causa do nome: `docs/evidencias/tp2/acao-exemplo.txt` com `ros2 run aula07_acoes ...` continua sendo a prova de que você rodou os três casos. Se o seu relatório cita um exemplo, cite com o nome que ele tinha quando você usou, ou com o novo — os dois são entendidos.

### Caso 6 — copiei o `aula09-metrica` para dentro do meu repositório

```bash
# ── Terminal B ────────────────────────────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
[ -d "$PB_DIR/aula09-metrica" ] && [ ! -e "$PB_DIR/ex05-banco-de-provas" ] && mv "$PB_DIR/aula09-metrica" "$PB_DIR/ex05-banco-de-provas"
ls "$PB_DIR/ex05-banco-de-provas"
```

**Tem de aparecer:** `README.md`, `avaliar.py`, `detectores.py` e `gerar_video.py` (e o `cena.avi` com o `rotulos.csv`, se você já tinha rodado).

## Os slides

Os PDFs das Aulas 4 a 7 foram gerados de novo, com os nomes novos. Os das **Aulas 2 e 3** ainda mostram `aula02_comunicacao` e `aula03_visao`: leia-os com a tabela acima ao lado. As gravações das aulas também mostram os nomes antigos.

## Se algo não bater

**Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está. Diga também se você tinha os exemplos antigos compilados — é a primeira pergunta que vou fazer.
