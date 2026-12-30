"""Automatic checks for the exercises of lessons 4 and 5. You don't need to change this file.

An exercise is skipped until its file exists. Check one exercise with, for example:

    python3 -m pytest -k figure_eight
"""
import importlib
import inspect
from pathlib import Path

from geometry_msgs.msg import Twist
import pytest
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose

FOLDER = Path(__file__).resolve().parent.parent / 'turtle_basics'


def load(exercise):
    """Import your file, or skip the test if it does not exist yet."""
    if not (FOLDER / f'{exercise}.py').exists():
        pytest.skip(f'{exercise}.py does not exist yet')
    return importlib.import_module(f'turtle_basics.{exercise}')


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


def test_figure_eight_always_moves_forward():
    """The turtle never stops or drives backward."""
    command_at = get_function('figure_eight', 'command_at')
    assert all(command_at(t / 2).linear.x > 0 for t in range(60))


@pytest.mark.parametrize('seconds, direction', [
    (0.5, 1), (5.5, 1),        # first circle: left
    (7.0, -1), (12.0, -1),     # second circle: right
    (13.5, 1), (20.0, -1),     # and again
])
def test_figure_eight_changes_direction(seconds, direction):
    """Left for one full circle, then right for one full circle, and so on."""
    turn = get_function('figure_eight', 'command_at')(seconds).angular.z
    assert turn * direction == pytest.approx(1.0), f'after {seconds} seconds the turn was {turn}'


def test_figure_eight_node(ros):
    """The node sends drive commands to the turtle."""
    node = make_node('figure_eight')
    assert '/turtle1/cmd_vel' in {p.topic_name for p in node.publishers if p.msg_type is Twist}
    timers = list(node.timers)
    assert timers, 'the node needs a timer'
    for timer in timers:
        timer.callback()


@pytest.mark.parametrize('total, old, new, expected', [
    (0.0, (1.0, 1.0), (1.0, 1.0), 0.0),       # did not move
    (0.0, (1.0, 1.0), (4.0, 1.0), 3.0),       # to the right
    (0.0, (4.0, 1.0), (1.0, 1.0), 3.0),       # to the left: a distance is never negative
    (0.0, (1.0, 1.0), (4.0, 5.0), 5.0),       # diagonal: 3 across, 4 up
    (10.0, (1.0, 1.0), (4.0, 5.0), 15.0),     # adds to what was there
])
def test_distance_meter_adds(total, old, new, expected):
    """The new total is the old total plus the length of this step."""
    add_distance = get_function('distance_meter', 'add_distance')
    assert add_distance(total, *old, *new) == pytest.approx(expected)


def test_distance_meter_node(ros):
    """The node listens to the position, and handles messages without an error."""
    node = make_node('distance_meter')
    found = [s for s in node.subscriptions if s.topic_name == '/turtle1/pose']
    assert found, 'the node must listen to /turtle1/pose'
    assert found[0].msg_type is Pose, 'the message type must be Pose from turtlesim'
    for x in (5.0, 6.0, 7.0):
        found[0].callback(Pose(x=x, y=5.0))
    for timer in list(node.timers):
        timer.callback()
