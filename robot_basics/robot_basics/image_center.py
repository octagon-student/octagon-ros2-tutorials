"""Lesson 9: print the color and the distance in the middle of the camera image.

    ros2 run robot_basics image_center
"""
import numpy as np
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Image


def color_table(msg):
    """Return the image as a table: table[row, column] is red, green and blue, each from 0 to 255."""
    return np.frombuffer(msg.data, np.uint8).reshape(msg.height, msg.width, 3)


def depth_table(msg):
    """Return the depth image as a table: table[row, column] is a distance in meters."""
    return np.frombuffer(msg.data, np.float32).reshape(msg.height, msg.width)


def center(table):
    """Return the value in the middle of a table."""
    return table[table.shape[0] // 2, table.shape[1] // 2]


class ImageCenter(Node):
    """Listens to both images, and prints a line every second."""

    def __init__(self):
        super().__init__('image_center')
        self.color = None
        self.depth = None
        self.create_subscription(Image, '/camera/image', self.on_color, 10)
        self.create_subscription(Image, '/camera/depth_image', self.on_depth, 10)
        self.create_timer(1.0, self.on_timer)

    def on_color(self, msg):
        """Run every time a new color image arrives."""
        self.color = center(color_table(msg))

    def on_depth(self, msg):
        """Run every time a new depth image arrives."""
        self.depth = center(depth_table(msg))

    def on_timer(self):
        """Run once a second."""
        if self.color is None or self.depth is None:
            self.get_logger().info('Waiting for the camera')
            return
        red, green, blue = self.color
        self.get_logger().info(f'red {red}, green {green}, blue {blue}, distance {self.depth:.2f} m')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(ImageCenter())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
