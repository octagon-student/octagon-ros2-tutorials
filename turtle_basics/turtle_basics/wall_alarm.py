"""Lesson 5: listen to the turtle's position, and warn when it is close to a wall.

    ros2 run turtle_basics wall_alarm
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose

SIZE = 11.09      # width and height of the turtle's world
MARGIN = 1.0      # warn when a wall is closer than this


def near_wall(x, y):
    """Return True when the turtle is closer than MARGIN to any wall."""
    return min(x, y, SIZE - x, SIZE - y) < MARGIN


class WallAlarm(Node):
    """Listens to the position, and prints a line when the answer changes."""

    def __init__(self):
        super().__init__('wall_alarm')
        self.was_near = False
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)

    def on_pose(self, pose):
        """Run every time a new position arrives."""
        near = near_wall(pose.x, pose.y)
        if near and not self.was_near:
            self.get_logger().warning(f'Close to a wall! x={pose.x:.1f} y={pose.y:.1f}')
        if self.was_near and not near:
            self.get_logger().info('Safe again')
        self.was_near = near


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(WallAlarm())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
