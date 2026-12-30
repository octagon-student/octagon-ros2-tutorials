"""Lesson 4: make the turtle drive in a circle.

    ros2 run turtle_basics circle
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


def circle_command():
    """Return the message that drives a circle: go forward and turn left at the same time."""
    command = Twist()
    command.linear.x = 2.0      # forward, units per second (the window is about 11 units wide)
    command.angular.z = 1.0     # turn left, radians per second
    return command


class Circle(Node):
    """Publishes a drive command ten times a second."""

    def __init__(self):
        super().__init__('circle')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.on_timer)

    def on_timer(self):
        """Run ten times a second."""
        self.publisher.publish(circle_command())


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(Circle())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
