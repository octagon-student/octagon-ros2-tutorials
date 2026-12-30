"""Stops the robot when nobody sends commands any more. Real robots have this, too.

It passes every message from /cmd_vel on to the wheels. After half a second of silence, it sends a stop.
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

PATIENCE = 0.5      # seconds


class Watchdog(Node):
    """Listens to /cmd_vel and talks to the wheels."""

    def __init__(self):
        super().__init__('watchdog')
        self.wheels = self.create_publisher(Twist, '/wheels/cmd_vel', 10)
        self.create_subscription(Twist, '/cmd_vel', self.on_command, 10)
        self.timer = self.create_timer(PATIENCE, self.on_silence)

    def on_command(self, command):
        """Pass the command on, and start waiting again."""
        self.wheels.publish(command)
        self.timer.reset()

    def on_silence(self):
        """Stop: an empty Twist is all zeros."""
        self.wheels.publish(Twist())


def main():
    """Start the node and keep it running until Ctrl+C."""
    rclpy.init()
    try:
        rclpy.spin(Watchdog())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()
