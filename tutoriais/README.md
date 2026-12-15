# Tutoriais

Guias passo a passo da disciplina. Dois tipos convivem aqui: os **guias de ambiente**, que você segue uma vez e volta a consultar quando algo quebra, e as **tarefas semanais**, que acompanham cada aula e vão virando pedaços do seu TP.

Todos os guias de setup **validam os pré-requisitos antes de instalar** e fixam as versões alvo. Isso é deliberado: a maior parte dos problemas de ambiente nesta disciplina vem de instalar a coisa certa na versão errada, e o erro só aparece três passos depois.

**Antes de tudo, escolha a sua rota de ambiente — uma por máquina.** A rota padrão é [WSL2](setup-ros2-humble-wsl2.md), em Windows 10/11. Se a máquina não aceita WSL2 (Windows Home antigo, política corporativa, virtualização bloqueada), a rota é [VirtualBox](setup-ros2-humble-virtualbox.md). O **Ubuntu 22.04 nativo** também é rota oficial, e nele os dois guias servem só a partir da instalação do ROS 2. **Mac com chip Apple (M1–M4)** é rota *best-effort*: UTM com Ubuntu 22.04 **arm64** (o `ros-humble-desktop` existe para arm64) — diga isso no formulário de cadastro para o professor acompanhar de perto. **Do `apt install ros-humble-desktop` em diante, tudo é igual nas três rotas** — o que muda é como você chega ao Ubuntu, como a webcam entra e onde os arquivos moram.

## Ambiente

| Guia | Quando usar |
|---|---|
| [Ambiente: ROS 2 Humble no WSL2](setup-ros2-humble-wsl2.md) | primeira instalação em Windows 10/11 Pro com WSL2 — **rota padrão** |
| [Ambiente alternativo: ROS 2 Humble no VirtualBox](setup-ros2-humble-virtualbox.md) | Windows Home sem WSL2, política corporativa, Mac Intel |
| [Workspace e colcon](workspace-colcon.md) | criar pacotes, compilar, entender `source install/setup.bash` |
| [Renomear um pacote ROS 2](renomear-pacote-ros2.md) | adotar um exemplo da aula como seu — os 4 lugares do nome, o `setup.cfg` e o erro de `libexec` |
| [Câmera USB no WSL2 (usbipd)](camera-wsl2-usbipd.md) | passar a webcam do Windows para o Linux (Etapa 2 em diante) |
| [URDF, TF e RViz2](urdf-tf-rviz2.md) | modelar o robô e validar a árvore de transformadas (G2.5, e base do G3.2) |
| [Gazebo para o TP3](gazebo-para-o-tp3.md) | antes de instalar o Gazebo — a armadilha da versão, a ponte, e o critério de desistência |

## Processo e entregas

| Guia | Quando usar |
|---|---|
| [Manual do aluno: GitHub e entregas](manual-do-aluno-github.md) | receber o repositório (convite), branches, tags, o que entregar onde |
| [Uso de IA na disciplina](orientacao-uso-ia.md) | antes de usar qualquer assistente — as regras de declaração |

## Tarefas semanais

| Tarefa | Aula | Vira o quê no TP |
|---|---|---|
| [Semana 1 — ambiente pronto e repositório no ar](tarefa-semana01-ambiente-e-repositorio.md) | Aula 1 (semana de 12/10, sem aula) | o G1.0 do TP1: ambiente operante e repositório inicializado |
| [Primeiros nós — tópicos e serviços](tarefa-aula02-primeiros-nos.md) | Aula 2 | estrutura de pacote e o serviço do TP1 |
| [Pipeline de visão — Parte A (01/11) e Parte B (08/11)](tarefa-aula03-visao.md) · [guia de estudo](estudo-aula03-visao.md) | Aula 3 (+ semana de 02/11, sem aula) | itens 1, 3 e 4 do TP1: gates G1.1 a G1.4 |
| [As interfaces do seu projeto (22/11)](tarefa-aula04-interfaces.md) · [guia de estudo](estudo-aula04-interfaces.md) | Aula 4 — depois da entrega do TP1 | pacote de interfaces, `.msg` e `.srv` do domínio: os primeiros gates do TP2 |
| [A ação do seu projeto (29/11)](tarefa-aula05-acoes.md) · [guia de estudo](estudo-aula05-acoes.md) | Aula 5 | o arquivo `.action` do projeto |
| [O servidor da sua ação (06/12)](tarefa-aula06-servidor-acao.md) · [guia de estudo](estudo-aula06-servidor-acao.md) | Aulas 6 e 7 | a ação central do TP2, com servidor, cliente e cancelamento |
| [Rastreamento, métrica e parâmetros (com a entrega, 18/12)](tarefa-aula08-rastreamento-parametros.md) | Aulas 8 e 9 | o rastreamento com filtro e métrica, os parâmetros com troca ao vivo e o URDF: o fecho do TP2 |
| [Roteiro do recesso — revisar e adiantar](roteiro-recesso.md) | recesso (21/12 a 24/01) | **opcional**: quatro sessões de revisão, e três que adiantam o começo do TP3 |
| [O seu projeto sobe com um comando (31/01)](tarefa-aula10-bringup-mundo-tf.md) | Aula 10 | o launch do sistema inteiro, o cenário e a árvore de TF: a fundação do TP3 |

## Uma regra que economiza horas

Sempre que um comando falhar, leia a mensagem **inteira** antes de procurar solução — em ROS 2 a linha útil raramente é a última. E antes de pedir ajuda, tenha em mãos: o comando exato que você rodou, a saída completa do erro, o que você já tentou e o resultado de `lsb_release -a`. Pergunta com diagnóstico costuma ser resolvida em minutos; "não está funcionando" leva a semana.
