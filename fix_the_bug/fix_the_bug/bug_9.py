"""Bug 9: it should print the color near the right edge of the image, but it crashes.

    ros2 run fix_the_bug bug_9
"""
import numpy as np
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Image


def pixel_at(table, x, y):
    """Return the color x pixels from the left edge, and y pixels from the top."""
    return table[x, y]


class CornerColor(Node):
    """Listens to the camera, and prints one color."""

    def __init__(self):
        super().__init__('bug_9')
        self.create_subscription(Image, '/camera/image', self.on_image, 10)

    def on_image(self, msg):
        """Run every time a new image arrives."""
        table = np.frombuffer(msg.data, np.uint8).reshape(msg.height, msg.width, 3)
        self.get_logger().info(f'Color: {pixel_at(table, msg.width - 10, 10)}')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(CornerColor())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
