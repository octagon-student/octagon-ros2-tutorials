"""Bug 10: the orange box starts 3.7 m in front of base_link, but this says about 3.1 m.

    ros2 run fix_the_bug bug_10
"""
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

LIDAR_X = 0.30        # the lidar sits this far in front of base_link, in meters


def in_base_link(distance, angle):
    """Return x and y of a lidar reading, measured from base_link."""
    return distance * math.cos(angle) - LIDAR_X, distance * math.sin(angle)


class BoxPosition(Node):
    """Listens to the lidar, and prints the point straight ahead."""

    def __init__(self):
        super().__init__('bug_10')
        self.create_subscription(LaserScan, '/lidar/scan', self.on_scan, 10)

    def on_scan(self, scan):
        """Run every time a new scan arrives."""
        x, y = in_base_link(scan.ranges[len(scan.ranges) // 2], 0.0)
        self.get_logger().info(f'Straight ahead: x={x:.2f} y={y:.2f}')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(BoxPosition())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
