import pytest
from app import get_angles, get_rectangle_angles


def test_triangle():
    assert get_angles(3) == [60, 60, 60]


def test_square():
    assert get_angles(4) == [90, 90, 90, 90]


def test_rectangle():
    assert get_rectangle_angles() == [90, 90, 90, 90]


def test_invalid_sides():
    with pytest.raises(ValueError):
        get_angles(5)