"""Sobe o rastreador com os parametros do YAML.

    ros2 launch ex09_rastreamento rastreador.launch.py
    ros2 launch ex09_rastreamento rastreador.launch.py config:=/caminho/do/meu.yaml
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    padrao = os.path.join(get_package_share_directory('ex09_rastreamento'), 'config', 'rastreador.yaml')
    return LaunchDescription([
        DeclareLaunchArgument('config', default_value=padrao,
                              description='arquivo YAML com os parametros do rastreador'),
        Node(package='ex09_rastreamento', executable='rastreador', name='rastreador',
             output='screen', parameters=[LaunchConfiguration('config')]),
    ])
