"""Bug 6: it works, but its speed can't be set to 1.5.

    ros2 run fix_the_bug bug_6
    ros2 param set /bug_6 speed 1.5
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class OneSpeed(Node):
    """Drives the turtle in a circle, with a speed you can change."""

    def __init__(self):
        super().__init__('bug_6')
        self.declare_parameter('speed', 2)
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.on_timer)

    def on_timer(self):
        """Run ten times a second."""
        command = Twist()
        command.linear.x = float(self.get_parameter('speed').value)
        command.angular.z = 1.0
        self.publisher.publish(command)


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(OneSpeed())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
