from setuptools import setup
import os
from glob import glob

package_name = 'ex08_mundo'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Dacio Moreira de Souza',
    maintainer_email='dacioms@gmail.com',
    description='Mundo minimo sem Gazebo, com deriva de odometria mensuravel.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'mundo = ex08_mundo.mundo:main',
            'piloto = ex08_mundo.piloto:main',
            'simular = ex08_mundo.simular:main',
        ],
    },
)
