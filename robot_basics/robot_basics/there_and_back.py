"""Lesson 7: drive forward, drive back, and stop.

    ros2 run robot_basics there_and_back
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.parameter import Parameter


def command_at(seconds):
    """Return the command for this moment: 4 seconds forward, 4 seconds back, then stop."""
    command = Twist()                   # all zeros: stop
    if seconds < 4.0:
        command.linear.x = 0.3          # meters per second
    elif seconds < 8.0:
        command.linear.x = -0.3
    return command


class ThereAndBack(Node):
    """Publishes a drive command ten times a second."""

    def __init__(self):
        # Use the clock of the simulation, which can be slower than a real one
        super().__init__('there_and_back', parameter_overrides=[Parameter('use_sim_time', value=True)])
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.start = None
        self.create_timer(0.1, self.on_timer)

    def on_timer(self):
        """Run ten times a second."""
        now = self.get_clock().now()
        if self.start is None:
            self.start = now
        seconds = (now - self.start).nanoseconds / 1e9
        self.publisher.publish(command_at(seconds))


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(ThereAndBack())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
