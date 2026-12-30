"""Bug 7: the robot should drive smoothly, but it stops and starts all the time.

    ros2 run fix_the_bug bug_7
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class StopAndGo(Node):
    """Turns the simulated robot slowly on the spot."""

    def __init__(self):
        super().__init__('bug_7')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_timer(1.0, self.on_timer)

    def on_timer(self):
        """Send one command."""
        command = Twist()
        command.angular.z = 0.5
        self.publisher.publish(command)


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(StopAndGo())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
