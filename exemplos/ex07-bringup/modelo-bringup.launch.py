"""Um comando sobe o SEU projeto inteiro.

    ros2 launch PACOTE_DO_PROJETO bringup.launch.py
    ros2 launch PACOTE_DO_PROJETO bringup.launch.py --show-args
    ros2 launch PACOTE_DO_PROJETO bringup.launch.py mundo:=false     # so os seus nos
    ros2 launch PACOTE_DO_PROJETO bringup.launch.py deriva:=0.0      # odometria perfeita
    ros2 launch PACOTE_DO_PROJETO bringup.launch.py config:=/caminho/outro.yaml

Este arquivo nasceu do modelo `exemplos/ex07-bringup/modelo-bringup.launch.py`.
O que ele sobe:

  o mundo     /scan, /odom e a arvore map -> odom -> base_footprint -> sensores,
              incluindo o launch do `ex08_mundo` (IncludeLaunchDescription).
              Quando voce trocar o mundo por um simulador, e SO este bloco que muda.
  os seus nos a lista NOS, logo abaixo. E' ELA que voce edita.

O que ele NAO faz, de proposito: ordenar. Nada aqui espera nada -- cada no tem
de tolerar que o outro ainda nao subiu.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

PACOTE = 'PACOTE_DO_PROJETO'

# Os nos do SEU projeto que sobem com o sistema: (executavel, recebe o YAML?).
# Os nomes sao os de `ros2 pkg executables PACOTE_DO_PROJETO`. Apague a linha
# do que o seu projeto nao tem; acrescente a do que ele tem a mais.
NOS = [
    ('rastreador', True),
    ('servidor_acao', False),
]


def generate_launch_description():
    pkg = get_package_share_directory(PACOTE)
    # `config`, e nao `params`: o launch do mundo ja tem um argumento `params`,
    # e argumento de launch e' GLOBAL -- dois com o mesmo nome viram um so.
    config = LaunchConfiguration('config')
    mundo = LaunchConfiguration('mundo')
    deriva = LaunchConfiguration('deriva')

    acoes = [
        DeclareLaunchArgument('config',
                              default_value=os.path.join(pkg, 'config', 'rastreador.yaml'),
                              description='YAML de parametros dos nos do projeto'),
        DeclareLaunchArgument('mundo', default_value='true',
                              description='subir o mundo minimo (/scan, /odom e a TF)'),
        DeclareLaunchArgument('deriva', default_value='3.0',
                              description='erro sistematico da odometria do mundo, em %'),

        # O mundo e' um subsistema pronto: o bringup o INCLUI, e nao repete os nos dele.
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(
                get_package_share_directory('ex08_mundo'), 'launch', 'mundo.launch.py')),
            launch_arguments={'deriva': deriva}.items(),
            condition=IfCondition(mundo),
        ),
    ]

    for executavel, usa_yaml in NOS:
        acoes.append(Node(package=PACOTE, executable=executavel, output='screen',
                          parameters=[config] if usa_yaml else []))

    return LaunchDescription(acoes)
