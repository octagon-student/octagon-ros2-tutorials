"""Bug 4: this program is fine, but ROS 2 can't find it.

    ros2 run fix_the_bug bug_4
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class Counter(Node):
    """Counts upward, once a second."""

    def __init__(self):
        super().__init__('bug_4')
        self.count = 0
        self.create_timer(1.0, self.on_timer)

    def on_timer(self):
        """Run once a second."""
        self.count += 1
        self.get_logger().info(f'Count: {self.count}')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(Counter())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
