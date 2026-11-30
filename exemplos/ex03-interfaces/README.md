# Exemplo — `ex03-interfaces`

!!! warning "Este exemplo mudou de nome em 30/11"
    Até 30/11 ele se chamava `aula06-interfaces` (pacote ROS `aula06_percepcao`, agora `ex03_percepcao`). O conteúdo é o mesmo. Se você já tinha copiado ou compilado com o nome antigo, veja [a tabela de nomes e o que fazer](../../recursos/nomes-dos-exemplos.md) — nada do que você fez se perde.

**Turma live: Aulas 4 e 5.** Dois pacotes: um que só define mensagens e serviços, e outro que os usa. É a arquitetura padrão de qualquer projeto ROS 2 que cresce.

```
ex03-interfaces/
├── pb_interfaces/        # ament_cmake -- SÓ interfaces, nenhum nó
│   ├── msg/Deteccao.msg
│   ├── msg/Deteccoes.msg
│   ├── srv/StatusVisao.srv
│   └── action/VarrerCena.action   # acrescentada na Aula 5
└── ex03_percepcao/     # ament_python -- os nós, dependendo do de cima
    ├── detector.py       # segmenta e publica Deteccoes; serve StatusVisao
    ├── monitor.py        # lê /vision/deteccoes e imprime uma linha legível
    └── cena.py           # cena sintética + conversão Image→numpy sem cv_bridge
```

## Rodar

A ordem importa: interface compilada e `source` **antes** do nó que a importa.

```bash
# ── uma vez por terminal ──────────────────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

# 1) baixar o material (pode repetir sempre)
rm -rf /tmp/PBRoboticos_live_prof_dacio
cd /tmp && git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git

# 2) copiar os DOIS pacotes para dentro do SEU projeto
cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex03-interfaces/pb_interfaces \
      /tmp/PBRoboticos_live_prof_dacio/exemplos/ex03-interfaces/ex03_percepcao \
      "$PB_WS/src/"

# 3) compilar -- a ORDEM importa
cd "$PB_WS"

colcon build --packages-select pb_interfaces
source install/setup.bash

colcon build --packages-select ex03_percepcao --symlink-install
source install/setup.bash

ros2 launch ex03_percepcao percepcao.launch.py classe:=tomate_maduro
```

Noutro terminal:

```bash
ros2 interface show pb_interfaces/msg/Deteccoes
ros2 topic echo /vision/deteccoes --once
ros2 service call /vision/status pb_interfaces/srv/StatusVisao "{}"
```

**Não precisa de câmera.** O padrão é `fonte:=sintetico`, que gera a cena internamente. Para encadear com o publicador da Aula 3, use `fonte:=topico` e o nó assina `/camera/image_raw`.

## O que observar

Deixe o `monitor` rodando e acompanhe a linha impressa. Os dois objetos vermelhos orbitam e, periodicamente, se encostam: **a contagem cai de 2 para 1**, a área passa a ser a soma das duas, e a confiança costuma cair (de 0,85 a 0,98). E há um terceiro objeto, azul, que de vez em quando passa na frente de um vermelho: aí a contagem **continua 2**, mas a área encolhe e a confiança cai bastante (0,75 no ensaio, e pode ir abaixo disso). O primeiro caso é o experimento de oclusão da Aula 3 visto pela mensagem nova; o segundo era invisível com um `Int32` — só a mensagem com área e confiança o denuncia, o que é uma informação diferente e mais útil.

A `confianca` aqui é a **solidez** do contorno (área ÷ área do fecho convexo), não uma probabilidade. O código diz isso no comentário, de propósito: um substituto honesto e declarado vale mais do que um número inventado com cara de probabilidade. Trocar esse miolo por um detector treinado, mantendo a mesma mensagem, é o assunto da Etapa 4.

## O que copiar para o seu projeto

Renomeie `pb_interfaces` para `<seuprojeto>_interfaces` e troque os rótulos pelos do seu domínio. O `Deteccao.msg` já tem a forma certa para quase qualquer projeto de percepção — classe, confiança, posição, área —, e é justamente por ser genérico na *forma* e específico no *conteúdo* que ele sobrevive até o TP5.

Ao renomear o pacote de interfaces, o nome precisa bater em três lugares: `package.xml` (`<name>`), `CMakeLists.txt` (`project(...)`) e a pasta. É menos lugar do que num pacote Python, mas o esquecimento tem o mesmo efeito.

## Licença

MIT, como todo o diretório `exemplos/`. Copie, modifique e entregue como seu, mantendo o aviso de copyright.
