"""Automatic checks for the exercises of lessons 7 to 10. You don't need to change this file.

An exercise is skipped until its file exists. Check one exercise with, for example:

    python3 -m pytest -k square

They need no simulation: we make up sensor readings, and check your answers.
"""
import importlib
import inspect
import math
from pathlib import Path

from geometry_msgs.msg import Twist
import numpy as np
import pytest
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan

FOLDER = Path(__file__).resolve().parent.parent / 'robot_basics'


def load(exercise):
    """Import your file, or skip the test if it does not exist yet."""
    if not (FOLDER / f'{exercise}.py').exists():
        pytest.skip(f'{exercise}.py does not exist yet')
    return importlib.import_module(f'robot_basics.{exercise}')


def get_function(exercise, name):
    """Return your math function."""
    function = getattr(load(exercise), name, None)
    assert callable(function), f'{exercise}.py needs a function called {name}. See the lesson.'
    return function


@pytest.fixture
def ros():
    """Start ROS before a test, and stop it afterwards."""
    rclpy.init()
    yield
    rclpy.shutdown()


def make_node(exercise):
    """Start the node class in your file."""
    module = load(exercise)
    classes = [c for _, c in inspect.getmembers(module, inspect.isclass)
               if issubclass(c, Node) and c.__module__ == module.__name__]
    assert len(classes) == 1, f'{exercise}.py needs one node class, like the example'
    assert callable(getattr(module, 'main', None)), f'{exercise}.py needs a main function'
    return classes[0]()


def subscription(node, topic, kind):
    """Return the subscription of the node to this topic."""
    found = [s for s in node.subscriptions if s.topic_name == topic]
    assert found, f'the node must listen to {topic}'
    assert found[0].msg_type is kind, f'the message type must be {kind.__name__}'
    return found[0]


def publishes_commands(node):
    """Tell whether the node can send drive commands."""
    return '/cmd_vel' in {p.topic_name for p in node.publishers if p.msg_type is Twist}


def fake_scan(distance):
    """Make a lidar scan that sees the same distance everywhere."""
    return LaserScan(angle_min=-2.35619, angle_max=2.35619, angle_increment=2 * 2.35619 / 540, range_max=30.0,
                     ranges=[distance] * 541)


# ---------------------------------------------------------------- lesson 7: square

def drive(command_at, until, step=0.01):
    """Follow the commands like a perfect robot. Return every x, y, heading on the way."""
    x = y = heading = 0.0
    path = [(x, y, heading)]
    for i in range(int(until / step)):
        command = command_at(i * step)
        x += command.linear.x * math.cos(heading) * step
        y += command.linear.x * math.sin(heading) * step
        heading += command.angular.z * step
        path.append((x, y, heading))
    return path


def test_square_visits_the_corners():
    """The robot passes all corners of a square with sides of 1 meter, first ahead and then to the left."""
    path = drive(get_function('square', 'command_at'), 120)
    for corner in ((1, 0), (1, 1), (0, 1)):
        nearest = min(math.dist(corner, p[:2]) for p in path)
        assert nearest < 0.1, f'the closest you came to the corner {corner} was {nearest:.2f} m'


def test_square_ends_at_the_start():
    """After 120 seconds, the robot is back at the start, and stands still."""
    command_at = get_function('square', 'command_at')
    x, y, _ = drive(command_at, 120)[-1]
    assert math.hypot(x, y) < 0.1, f'you ended at x={x:.2f} y={y:.2f}'
    last = command_at(120.0)
    assert last.linear.x == 0 and last.angular.z == 0, 'the robot must stop at the end'


def test_square_is_not_too_fast():
    """The robot drives at most 0.5 m/s and turns at most 1.0 rad/s. Faster commands are cut off."""
    command_at = get_function('square', 'command_at')
    commands = [command_at(t / 10) for t in range(1200)]
    assert max(abs(c.linear.x) for c in commands) <= 0.5
    assert max(abs(c.angular.z) for c in commands) <= 1.0


def test_square_node(ros):
    """The node sends drive commands from a timer."""
    node = make_node('square')
    assert publishes_commands(node), 'the node must publish Twist messages to /cmd_vel'
    timers = list(node.timers)
    assert timers, 'the node needs a timer'
    for timer in timers:
        timer.callback()


# ---------------------------------------------------------------- lesson 8: stop_before_wall

@pytest.mark.parametrize('distance, moving', [(5.0, True), (1.2, True), (0.9, False), (0.3, False), (None, True)])
def test_stop_before_wall_speed(distance, moving):
    """Drive at 0.3 m/s while the way is free. Stop when an obstacle is closer than 1 meter."""
    speed = get_function('stop_before_wall', 'speed_for')(distance)
    assert speed == pytest.approx(0.3 if moving else 0.0), f'at a distance of {distance} the speed was {speed}'


def test_stop_before_wall_node(ros):
    """The node listens to the lidar and sends commands, near and far from a wall."""
    node = make_node('stop_before_wall')
    assert publishes_commands(node), 'the node must publish Twist messages to /cmd_vel'
    scan = subscription(node, '/lidar/scan', LaserScan)
    for distance in (5.0, 0.5, math.inf):
        scan.callback(fake_scan(distance))
        for timer in list(node.timers):
            timer.callback()


# ---------------------------------------------------------------- lesson 9: find_orange

def picture(orange_columns=None, color=(210, 85, 5)):
    """Make a gray image of 60 x 101 pixels, with a colored box in these columns."""
    table = np.full((60, 101, 3), 120, np.uint8)
    if orange_columns:
        table[20:40, slice(*orange_columns)] = color
    return table


@pytest.mark.parametrize('columns, expected', [((46, 55), 0.0), ((0, 11), -0.9), ((90, 101), 0.9), ((21, 30), -0.5)])
def test_find_orange_position(columns, expected):
    """-1 is the left edge, 0 is the middle, 1 is the right edge."""
    position = get_function('find_orange', 'orange_position')(picture(columns))
    assert position == pytest.approx(expected, abs=0.05)


@pytest.mark.parametrize('image', [picture(), picture((40, 60), (30, 70, 200)), picture((40, 60), (40, 150, 60))])
def test_find_orange_ignores_other_colors(image):
    """Without orange the answer is None. Gray, blue and green don't count."""
    assert get_function('find_orange', 'orange_position')(image) is None


def test_find_orange_node(ros):
    """The node handles images with and without orange."""
    camera = subscription(make_node('find_orange'), '/camera/image', Image)
    for table in (picture((40, 60)), picture()):
        camera.callback(Image(height=60, width=101, encoding='rgb8', step=303, data=table.tobytes()))


# ---------------------------------------------------------------- lesson 10: obstacle_position

@pytest.mark.parametrize('distance, degrees, expected', [
    (2.0, 0, (2.3, 0.0)),          # straight ahead
    (2.0, 90, (0.3, 2.0)),         # to the left
    (1.0, -90, (0.3, -1.0)),       # to the right
    (2.0, 60, (1.3, 1.732)),
])
def test_obstacle_position_in_base_link(distance, degrees, expected):
    """The lidar sits 0.30 m in front of base_link, so x gets 0.30 more."""
    x, y = get_function('obstacle_position', 'in_base_link')(distance, math.radians(degrees))
    assert (x, y) == pytest.approx(expected, abs=0.01)


def test_obstacle_position_node(ros):
    """The node handles scans that see something, and scans that see nothing."""
    node = make_node('obstacle_position')
    lidar = subscription(node, '/lidar/scan', LaserScan)
    for distance in (math.inf, 2.0):
        lidar.callback(fake_scan(distance))
        for timer in list(node.timers):
            timer.callback()
