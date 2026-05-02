from setuptools import setup
import os
from glob import glob

package_name = 'echo_robot'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hiba',
    maintainer_email='hiba@todo.todo',
    description='Robot Echo Intelligent - Mini Projet ROS2 Jazzy',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'cmd_parser = echo_robot.cmd_parser:main',
            'logger_node = echo_robot.logger_node:main',
        ],
    },
)
