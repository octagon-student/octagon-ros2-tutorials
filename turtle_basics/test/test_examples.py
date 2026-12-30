"""Tests of the examples from the lessons. They are a pattern for your own tests."""
from turtle_basics.circle import circle_command
from turtle_basics.wall_alarm import near_wall


def test_circle_goes_forward_and_turns():
    """A circle needs both: forward alone is a line, turning alone is a spin."""
    assert circle_command().linear.x > 0
    assert circle_command().angular.z > 0


def test_middle_is_safe():
    """The turtle starts in the middle."""
    assert not near_wall(5.5, 5.5)


def test_every_wall_gives_a_warning():
    """Left, right, bottom and top."""
    assert near_wall(0.5, 5.5)
    assert near_wall(10.8, 5.5)
    assert near_wall(5.5, 0.5)
    assert near_wall(5.5, 10.8)
