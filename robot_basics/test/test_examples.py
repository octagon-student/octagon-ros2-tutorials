"""Checks that the finished examples work."""
import math

import numpy as np
import pytest
from robot_basics.image_center import center
from robot_basics.nearest_obstacle import nearest_ahead
from robot_basics.there_and_back import command_at


def test_there_and_back_ends_with_a_stop():
    """Forward, back, stop."""
    assert [command_at(t).linear.x for t in (1, 5, 9)] == [0.3, -0.3, 0.0]


def test_nearest_ahead():
    """Only the front counts, and inf is not an obstacle."""
    step = math.radians(45)
    assert nearest_ahead([1.0, 2.0, 3.0, 2.0, 1.0], -2 * step, step) == pytest.approx(3.0)
    assert nearest_ahead([1.0, 2.0, math.inf, 2.0, 1.0], -2 * step, step) is None


def test_center():
    """The value in the middle of a table."""
    assert center(np.arange(15).reshape(3, 5)) == 7
