from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
            Node(
                package='lab2',
                executable='numeric_talker',
                name='talker'
            ),
            Node(
                package='lab2',
                executable='numeric_listener',
                name='listener'
            ),
        ])
