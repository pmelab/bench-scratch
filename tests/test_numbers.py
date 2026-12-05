from scratch.numbers import is_even, lerp, percent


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


def test_lerp():
    assert lerp(0, 10, 0) == 0
    assert lerp(0, 10, 1) == 10
    assert lerp(0, 10, 0.5) == 5
    assert lerp(10, 0, 0.25) == 7.5
    assert lerp(-2, 2, 0.5) == 0


def test_lerp_does_not_clamp_t():
    assert lerp(0, 10, 1.5) == 15
    assert lerp(0, 10, -0.5) == -5
