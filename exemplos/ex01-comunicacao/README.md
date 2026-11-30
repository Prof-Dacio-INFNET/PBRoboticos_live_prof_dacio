# ex01-comunicacao — publisher + subscriber + serviço

!!! warning "Este exemplo mudou de nome em 30/11"
    Até 30/11 ele se chamava `aula02-comunicacao` (pacote ROS `aula02_comunicacao`, agora `ex01_comunicacao`). O conteúdo é o mesmo. Se você já tinha copiado ou compilado com o nome antigo, veja [a tabela de nomes e o que fazer](../../recursos/nomes-dos-exemplos.md) — nada do que você fez se perde.

Exemplo da Aula 2. Mostra os três tijolos de comunicação do ROS 2 que o TP1 vai pedir:
`publicador` → publica em `/camera/status`; `assinante` → escuta e conta; `servico_contagem` → responde `/contagem` (pergunta/resposta).

```bash
# ── uma vez por terminal ──────────────────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

# 1) baixar o material (pode repetir sempre -- o rm evita o erro de pasta ja existente)
rm -rf /tmp/PBRoboticos_live_prof_dacio
cd /tmp && git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git

# 2) copiar o pacote para dentro do SEU projeto
cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex01-comunicacao/ex01_comunicacao \
      "$PB_WS/src/"
cd "$PB_WS" && colcon build --symlink-install && source install/setup.bash
ros2 launch ex01_comunicacao comunicacao.launch.py                  # sobe os 3 nós
# noutro terminal:
ros2 topic echo /camera/status
ros2 service call /contagem std_srvs/srv/Trigger "{}"
rqt_graph
```
Adapte: troque o conteúdo publicado pela lógica do seu projeto; renomeie o pacote. É o esqueleto do seu TP1.

## Onde editar, e a sequência de comandos

Toda alteração é em `src/` — `build/`, `install/` e `log/` são gerados pelo `colcon build` e sobrescritos a cada compilação. Depois de editar:

```bash
cd "$PB_WS"

# opcional, quando houver muita sujeira de build anterior
rm -rf build/<nome_do_pacote> install/<nome_do_pacote> log/latest_build

colcon build --packages-select <nome_do_pacote> --symlink-install
source install/setup.bash
ros2 launch <nome_do_pacote> comunicacao.launch.py
```

!!! warning "Ao clonar ou renomear o pacote, alinhe os nomes"
    Em pacotes `ament_python`, ao renomear pacote, alinhar `<name>` em `package.xml`, `package_name` em `setup.py`, arquivo `resource/<package_name>` e `setup.cfg` (`script_dir`/`install_scripts` em `$base/lib/<package_name>`).

    - Se `setup.cfg` ficar com nome antigo, `ros2 launch` falha com: `libexec directory .../lib/<package_name> does not exist`.

    Passo a passo e o teste de conferência: [renomear um pacote ROS 2](../../tutoriais/renomear-pacote-ros2.md).

Se aparecer erro ao sair com `Ctrl+C` (`rcl_shutdown already called`), normalmente é ruído de encerramento e não quebra a execução principal — fechar com `if rclpy.ok(): rclpy.shutdown()` resolve.
