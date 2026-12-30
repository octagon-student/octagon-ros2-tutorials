"""Bug 5: it should print where the turtle is, but it stays silent.

    ros2 run fix_the_bug bug_5
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose


class PrintPosition(Node):
    """Listens to the turtle, and prints its position."""

    def __init__(self):
        super().__init__('bug_5')
        self.create_subscription(Pose, '/turtle/pose', self.on_pose, 10)

    def on_pose(self, pose):
        """Run every time a new position arrives."""
        self.get_logger().info(f'x={pose.x:.1f} y={pose.y:.1f}')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(PrintPosition())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
