from setuptools import setup
import os
from glob import glob

package_name = 'ex07_bringup'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Dacio Moreira de Souza',
    maintainer_email='dacioms@gmail.com',
    description='Bringup: um comando sobe o sistema inteiro.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'detector = ex07_bringup.detector:main',
            'supervisor = ex07_bringup.supervisor:main',
        ],
    },
)
