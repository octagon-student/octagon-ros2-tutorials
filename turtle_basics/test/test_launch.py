"""Starts launch files for real, without a window, and looks at what they do."""
import os
from pathlib import Path
import signal
import subprocess
import time

from geometry_msgs.msg import Twist
import pytest
import rclpy
from turtlesim.msg import Pose

LAUNCH = Path(__file__).resolve().parent.parent / 'launch'


def run(launch_file, seconds=20.0):
    """Start a launch file. Return its drive commands and positions, and stop it again."""
    # A channel of our own, so that a turtle you have open is not disturbed
    os.environ['ROS_DOMAIN_ID'] = '88'
    os.environ['ROS_AUTOMATIC_DISCOVERY_RANGE'] = 'LOCALHOST'
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'
    commands, poses = [], []
    process = subprocess.Popen(['ros2', 'launch', str(launch_file)], start_new_session=True)
    rclpy.init()
    try:
        node = rclpy.create_node('checker')
        node.create_subscription(Twist, '/turtle1/cmd_vel', commands.append, 10)
        node.create_subscription(Pose, '/turtle1/pose', poses.append, 10)
        end = time.monotonic() + seconds
        while time.monotonic() < end and not (len(commands) >= 10 and len(poses) >= 60):
            rclpy.spin_once(node, timeout_sec=0.1)
    finally:
        rclpy.shutdown()
        os.killpg(process.pid, signal.SIGINT)
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
    return commands, poses


def test_circle_launch():
    """The example starts the turtle and drives it."""
    commands, poses = run(LAUNCH / 'circle.launch.py')
    assert poses, 'the turtle simulator did not start'
    assert commands, 'nothing drives the turtle'
    assert (commands[-1].linear.x, commands[-1].angular.z) == (2.0, 1.0)
    assert poses[-1].linear_velocity == pytest.approx(2.0)


def test_small_circle():
    """Exercise of lesson 6: speed 1 and turn 2."""
    file = LAUNCH / 'small_circle.launch.py'
    if not file.exists():
        pytest.skip('small_circle.launch.py does not exist yet')
    commands, poses = run(file)
    assert poses, 'the launch file must start turtlesim_node from the package turtlesim'
    assert commands, 'the launch file must start circle_params from the package turtle_basics'
    assert commands[-1].linear.x == 1.0, 'set the parameter speed to 1.0'
    assert commands[-1].angular.z == 2.0, 'set the parameter turn to 2.0'
