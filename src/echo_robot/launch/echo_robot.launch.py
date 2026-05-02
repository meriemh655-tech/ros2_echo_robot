from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='echo_robot',
            executable='cmd_parser',
            name='cmd_parser',
            output='screen',
        ),
        Node(
            package='echo_robot',
            executable='logger_node',
            name='logger_node',
            output='screen',
        ),
    ])
