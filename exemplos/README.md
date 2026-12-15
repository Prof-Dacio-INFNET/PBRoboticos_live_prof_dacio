# Exemplos

Pacotes ROS 2 prontos para rodar, usados em aula e pensados para serem **copiados e adaptados** ao seu projeto. Não são demonstrações de vitrine: cada um deles é o esqueleto de um item concreto de algum TP.

!!! info "Licença MIT — pode copiar"
    Tudo em `exemplos/` está sob **MIT** (ver `exemplos/LICENSE`), separado do restante do material, que é CC BY-NC-ND. Você pode copiar para o seu repositório, modificar à vontade e entregar como seu, mantendo apenas o aviso de copyright. Adaptar o exemplo **não** é considerado cópia indevida — é o uso pretendido. O que se avalia é o que você fez a partir dele.

## Exemplos, na ordem desta turma

| Exemplo | Aula(s) desta turma | O que demonstra | Vira o quê | Nome até 30/11 |
|---|---|---|---|---|
| [`ex01-comunicacao`](ex01-comunicacao/index.md) | Aula 2 | publisher, subscriber e serviço `/contagem`, com launch | estrutura de pacote do TP1 | `aula02-comunicacao` |
| [`ex02-visao-por-cor`](ex02-visao-por-cor/index.md) | Aula 3 | `câmera → segmentação HSV → contagem → serviço`, tudo parametrizado | itens 3 e 4 do TP1 | `aula03-visao` |
| [`ex03-interfaces`](ex03-interfaces/index.md) | Aulas 4 e 5 | pacote de interfaces próprias (`.msg`/`.srv`/`.action`) e um nó publicando nelas | vocabulário próprio do TP2 | `aula06-interfaces` |
| [`ex04-acoes`](ex04-acoes/index.md) | Aulas 5 e 6 | ação com feedback, sucesso antecipado, aborto e cancelamento real | a ação central do TP2 | `aula07-acoes` |
| [`ex05-banco-de-provas`](ex05-banco-de-provas/index.md) | Aulas 7 e 8 | banco de provas de detectores: vídeo rotulado, três detectores, uma régua | a métrica do rastreamento no TP2 | `aula09-metrica` |
| [`ex06-urdf`](ex06-urdf/index.md) | TP2 (tutorial) e Aula 10 | URDF mínimo com câmera, TF e RViz2 | o URDF do TP2 | `aula09-urdf` |
| [`ex07-bringup`](ex07-bringup/index.md) | Aula 10 | um comando sobe o sistema inteiro: launch composto, YAML que chega (e que não chega) | o bringup do TP3 | `aula10-bringup` |
| [`ex08-mundo`](ex08-mundo/index.md) | Aula 10 | mundo mínimo sem Gazebo: `/scan`, `/odom`, a árvore de TF e a deriva medida | o mundo do TP3 | `aula11-mundo` |
| [`ex09-rastreamento`](ex09-rastreamento/index.md) | Aula 8 | detector treinado (YOLOv4-tiny pelo `cv2.dnn`) e rastreador com filtro de Kalman, medidos na régua do `ex05`; nó com parâmetros em YAML e troca ao vivo | o rastreamento e a parametrização do TP2 | — (nasceu nesta turma) |
| [`extra-demo-visual`](extra-demo-visual/index.md) | extra | webcam real: setas de movimento e marcadores impressos disparando serviços | a ponte percepção → ação | `aula07-demo-visual` |

Os exemplos têm uma **sequência própria desta turma** (`ex01`, `ex02`, …), na ordem em que aparecem aqui. Até 30/11 eles tinham o número da aula da turma presencial; a tabela de nomes, e o que fazer se você já tinha copiado algum, está em [Os exemplos mudaram de nome](../recursos/nomes-dos-exemplos.md).

## Exemplos por TP

As pastas [`tp1`](tp1/index.md), [`tp2`](tp2/index.md), [`tp3`](tp3/index.md), [`tp4`](tp4/index.md) e [`tp5`](tp5/index.md) recebem exemplos específicos conforme cada TP se aproxima. Elas são publicadas mesmo quando ainda vazias, para que você saiba onde procurar.

## Como usar um exemplo sem se machucar

O caminho que funciona é sempre o mesmo: copie a pasta do pacote para o `src/` do **seu** workspace, compile com `--symlink-install`, rode como está, e só então comece a mudar. Rodar antes de modificar parece perda de tempo e é o contrário: quando algo quebrar depois da sua primeira alteração, você sabe que o problema é seu e não do exemplo.

```bash
# ── uma vez por terminal ──────────────────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

# 1) baixar o material (pode repetir sempre -- o rm evita o erro de pasta ja existente)
rm -rf /tmp/PBRoboticos_live_prof_dacio
cd /tmp && git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git

# 2) copiar o pacote para dentro do SEU projeto
cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex02-visao-por-cor/ex02_visao \
      "$PB_WS/src/"

# 3) compilar no SEU workspace
cd "$PB_WS"
colcon build --symlink-install && source install/setup.bash
```

Ao adaptar, **renomeie o pacote** (`ex02_visao` → `percepcao_meu_projeto`) — sempre em `src/`, nunca nas cópias de `build/` e `install/`. O nome precisa bater em quatro lugares (`package.xml`, `setup.py`, `resource/<nome>` e `setup.cfg`), e é o `setup.cfg` esquecido que produz o `libexec directory ... does not exist`. Passo a passo: [renomear um pacote ROS 2](../tutoriais/renomear-pacote-ros2.md).

## Nenhum exemplo exige hardware

Todos rodam sem webcam, sem robô e sem GPU. O exemplo da Aula 3, por exemplo, gera a cena em código por padrão e só usa a câmera se você pedir — e volta sozinho para a fonte sintética se a câmera falhar. Isso é intencional, e é também o padrão que você deve seguir no seu projeto: **o caminho simulado precisa continuar funcionando**, mesmo quando o hardware entra. Ver [simulação × hardware real](../recursos/simulado-vs-hardware.md).
