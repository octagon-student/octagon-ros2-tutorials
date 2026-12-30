"""Look at the robot model in RViz, without a simulation. Two sliders turn the wheels.

    ros2 launch octagon_sim view_robot.launch.py
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    """List everything that starts."""
    here = get_package_share_directory('octagon_sim')
    model = ParameterValue(Command(['xacro ', os.path.join(here, 'urdf', 'octagon.urdf.xacro')]), value_type=str)
    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': model}]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
        Node(package='rviz2', executable='rviz2', arguments=['-d', os.path.join(here, 'config', 'model.rviz')]),
    ])
