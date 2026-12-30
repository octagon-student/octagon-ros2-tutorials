"""Automatic checks for "fix the bug". You don't need to change this file.

A bug is skipped until you change its file. Check one with, for example:

    python3 -m pytest -k bug_5
"""
import hashlib
import importlib
import math
from pathlib import Path
import re

from geometry_msgs.msg import Twist
import numpy as np
import pytest
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter

FOLDER = Path(__file__).resolve().parent.parent
BROKEN = {
    'bug_5': '52cb2f6924193067',
    'bug_6': 'e762d5980506430a',
    'bug_7': 'bc560d56e8691467',
    'bug_8': '38787dd19ead50fe',
    'bug_9': 'c19f40c905af3bd5',
    'bug_10': '3a6a7b0227093865',
}


def load(name):
    """Import a program, or skip the test while it is still the broken original."""
    file = FOLDER / 'fix_the_bug' / f'{name}.py'
    if hashlib.sha256(file.read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:16] == BROKEN[name]:
        pytest.skip(f'{name}.py is not changed yet')
    return importlib.import_module(f'fix_the_bug.{name}')


@pytest.fixture
def start():
    """Start ROS and the node of a program, and stop them afterwards."""
    rclpy.init()

    def make(module):
        classes = [c for c in vars(module).values() if isinstance(c, type) and issubclass(c, Node) and c is not Node]
        assert len(classes) == 1, 'the file needs exactly one node class'
        return classes[0]()
    yield make
    rclpy.shutdown()


def test_bug_4():
    """The command must be in setup.py."""
    lines = [line.split('#')[0] for line in (FOLDER / 'setup.py').read_text().splitlines()]
    if not any('bug_4' in line for line in lines):
        pytest.skip('bug_4 is not fixed yet')
    commands = re.findall(r"""['"]\s*(\w+)\s*=\s*([\w.]+):(\w+)\s*['"]\s*,""", '\n'.join(lines))
    assert ('bug_4', 'fix_the_bug.bug_4', 'main') in commands, 'compare your line with the one of bug_5, also the comma'
    assert len(commands) >= 7, 'one of the other commands is missing now. Is there a comma after each line?'


def test_bug_5(start):
    """The node must listen to the topic that turtlesim uses."""
    node = start(load('bug_5'))
    assert '/turtle1/pose' in {s.topic_name for s in node.subscriptions}, 'still the wrong topic'


def test_bug_6(start):
    """The speed must accept 1.5."""
    node = start(load('bug_6'))
    result = node.set_parameters([Parameter('speed', value=1.5)])[0]
    assert result.successful, result.reason
    assert node.get_parameter('speed').value == 1.5


def test_bug_7(start):
    """The commands must come faster than the watchdog's half second."""
    node = start(load('bug_7'))
    assert '/cmd_vel' in {p.topic_name for p in node.publishers if p.msg_type is Twist}
    periods = [timer.timer_period_ns / 1e9 for timer in node.timers]
    assert periods and min(periods) <= 0.25, 'the commands still come too slowly'


def test_bug_8():
    """A wall at the side must not count."""
    nearest_ahead = load('bug_8').nearest_ahead
    ranges = [1.0] * 541
    for i in range(240, 301):               # 15 degrees to each side
        ranges[i] = 5.0
    step = math.radians(0.5)
    assert nearest_ahead(ranges, -270 * step, step) == 5.0, 'the wall at the side still counts'
    ranges[270 + 16] = 2.0                  # 8 degrees to the left
    assert nearest_ahead(ranges, -270 * step, step) == 2.0, 'something 8 degrees to the side must count'


def test_bug_9():
    """The first number is the row."""
    pixel_at = load('bug_9').pixel_at
    table = np.zeros((240, 424, 3), np.uint8)
    table[10, 414] = [1, 2, 3]
    assert list(pixel_at(table, 414, 10)) == [1, 2, 3]


def test_bug_10():
    """The lidar sits in front, so the obstacle is farther from base_link."""
    x, y = load('bug_10').in_base_link(2.0, math.pi / 2)
    assert (x, y) == pytest.approx((0.30, 2.0))
    assert load('bug_10').in_base_link(3.4, 0.0) == pytest.approx((3.7, 0.0))
