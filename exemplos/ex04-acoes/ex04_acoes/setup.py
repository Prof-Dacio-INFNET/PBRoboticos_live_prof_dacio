from setuptools import setup
import os
from glob import glob

package_name = 'ex04_acoes'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Dacio Moreira de Souza',
    maintainer_email='dacioms@gmail.com',
    description='Acoes ROS 2: tarefa longa, feedback e cancelamento -- Aulas 5 e 6.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'servidor_varredura = ex04_acoes.servidor_varredura:main',
            'cliente_varredura  = ex04_acoes.cliente_varredura:main',
        ],
    },
)
