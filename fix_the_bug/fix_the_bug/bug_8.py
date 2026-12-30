"""Bug 8: it should look only straight ahead, but it also reports the walls at the side.

    ros2 run fix_the_bug bug_8
"""
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

HALF_WIDTH = 10       # look up to 10 degrees to each side


def nearest_ahead(ranges, angle_min, angle_increment):
    """Return the shortest distance in front of the robot in meters, or None if nothing is there."""
    found = []
    for i, distance in enumerate(ranges):
        angle = angle_min + i * angle_increment
        if abs(angle) <= HALF_WIDTH and math.isfinite(distance):
            found.append(distance)
    return min(found) if found else None


class NearestAhead(Node):
    """Listens to the lidar, and prints the distance straight ahead."""

    def __init__(self):
        super().__init__('bug_8')
        self.create_subscription(LaserScan, '/lidar/scan', self.on_scan, 10)

    def on_scan(self, scan):
        """Run every time a new scan arrives."""
        self.get_logger().info(f'Ahead: {nearest_ahead(scan.ranges, scan.angle_min, scan.angle_increment)} m')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(NearestAhead())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
