import pytest

from scratch.numbers import clamp, is_even, percent


def test_is_even():
    assert is_even(0)
    assert is_even(2)
    assert is_even(-4)
    assert not is_even(1)
    assert not is_even(-3)


def test_percent():
    assert percent(1, 3) == 33.3
    assert percent(2, 3) == 66.7
    assert percent(1, 2) == 50.0
    assert percent(0, 5) == 0.0
    assert percent(3, 2) == 150.0


def test_percent_of_zero_whole_is_zero():
    assert percent(1, 0) == 0.0
    assert percent(0, 0) == 0.0


def test_clamp_inside_range_returns_value():
    assert clamp(5, 0, 10) == 5
    assert clamp(0.5, 0.0, 1.0) == 0.5


def test_clamp_limits_to_bounds():
    assert clamp(-3, 0, 10) == 0
    assert clamp(42, 0, 10) == 10
    assert clamp(0, 0, 10) == 0
    assert clamp(10, 0, 10) == 10
    assert clamp(7, 3, 3) == 3


def test_clamp_rejects_low_greater_than_high():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)
