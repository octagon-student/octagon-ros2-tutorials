"""Lesson 10: ask ROS 2 where the robot is, and print it once a second.

    ros2 run robot_basics robot_position
"""
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.time import Time
from tf2_ros import Buffer, TransformException, TransformListener


def heading(q):
    """Return the direction in degrees, from the four numbers of a quaternion."""
    return math.degrees(math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z)))


class RobotPosition(Node):
    """Listens to the frames, and prints where base_link is in odom."""

    def __init__(self):
        super().__init__('robot_position')
        self.buffer = Buffer()                                      # remembers all frames
        self.listener = TransformListener(self.buffer, self)        # fills the buffer
        self.create_timer(1.0, self.on_timer)

    def on_timer(self):
        """Run once a second."""
        try:
            found = self.buffer.lookup_transform('odom', 'base_link', Time())      # Time() means: the newest
        except TransformException:
            self.get_logger().info('Waiting for the frames')
            return
        move, turn = found.transform.translation, found.transform.rotation
        self.get_logger().info(f'x={move.x:.2f} y={move.y:.2f} heading={heading(turn):.0f} degrees')


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(RobotPosition())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
