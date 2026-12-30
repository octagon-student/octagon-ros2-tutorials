"""Lesson 6: the circle again, with settings you can change while it runs.

    ros2 run turtle_basics circle_params --ros-args -p speed:=1.0
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class CircleParams(Node):
    """Publishes a drive command that uses two parameters."""

    def __init__(self):
        super().__init__('circle_params')
        self.declare_parameter('speed', 2.0)    # forward, units per second
        self.declare_parameter('turn', 1.0)     # turn left, radians per second
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.on_timer)

    def on_timer(self):
        """Run ten times a second, and read the newest settings each time."""
        command = Twist()
        command.linear.x = self.get_parameter('speed').value
        command.angular.z = self.get_parameter('turn').value
        self.publisher.publish(command)


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(CircleParams())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
