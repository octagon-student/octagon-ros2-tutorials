"""Lesson 8: print the distance to the nearest obstacle in front of the robot.

    ros2 run robot_basics nearest_obstacle
"""
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

HALF_WIDTH = math.radians(30)       # "in front" means up to 30 degrees to each side


def nearest_ahead(ranges, angle_min, angle_increment):
    """Return the shortest distance in front of the robot in meters, or None if nothing is there."""
    found = []
    for i, distance in enumerate(ranges):
        angle = angle_min + i * angle_increment         # 0 is straight ahead, positive is left
        if abs(angle) <= HALF_WIDTH and math.isfinite(distance):
            found.append(distance)                      # inf means: nothing seen
    return min(found) if found else None


class NearestObstacle(Node):
    """Listens to the lidar, and prints a line every second."""

    def __init__(self):
        super().__init__('nearest_obstacle')
        self.nearest = None
        self.create_subscription(LaserScan, '/lidar/scan', self.on_scan, 10)
        self.create_timer(1.0, self.on_timer)

    def on_scan(self, scan):
        """Run every time a new scan arrives."""
        self.nearest = nearest_ahead(scan.ranges, scan.angle_min, scan.angle_increment)

    def on_timer(self):
        """Run once a second."""
        if self.nearest is None:
            self.get_logger().info('Nothing in front')
        else:
            self.get_logger().info(f'Nearest obstacle: {self.nearest:.2f} m')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(NearestObstacle())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
