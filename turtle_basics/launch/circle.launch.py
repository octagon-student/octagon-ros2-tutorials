"""Lesson 6: start three programs with one command.

    ros2 launch turtle_basics circle.launch.py
"""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """List the programs to start."""
    return LaunchDescription([
        Node(package='turtlesim', executable='turtlesim_node'),
        Node(package='turtle_basics', executable='circle_params',
             parameters=[{'speed': 2.0, 'turn': 1.0}]),
        Node(package='turtle_basics', executable='wall_alarm', output='screen'),
    ])
