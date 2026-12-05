import pytest

from scratch.numbers import cube, is_even, ordinal, percent, sign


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


def test_ordinal():
    assert ordinal(1) == "1st"
    assert ordinal(2) == "2nd"
    assert ordinal(3) == "3rd"
    assert ordinal(4) == "4th"
    assert ordinal(11) == "11th"
    assert ordinal(12) == "12th"
    assert ordinal(13) == "13th"
    assert ordinal(21) == "21st"
    assert ordinal(22) == "22nd"
    assert ordinal(23) == "23rd"
    assert ordinal(101) == "101st"
    assert ordinal(111) == "111th"
    assert ordinal(112) == "112th"
    assert ordinal(113) == "113th"


@pytest.mark.parametrize("n", [0, -1])
def test_ordinal_rejects_non_positive(n):
    with pytest.raises(ValueError):
        ordinal(n)


@pytest.mark.parametrize("n", [None, "", True, False, 1.0])
def test_ordinal_rejects_non_int(n):
    with pytest.raises(TypeError):
        ordinal(n)


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        (-5, -1),
        (-0.5, -1),
        (0, 0),
        (0.0, 0),
        (-0.0, 0),
        (0.5, 1),
        (7, 1),
        (float("inf"), 1),
        (float("-inf"), -1),
        (True, 1),
        (False, 0),
    ],
)
def test_sign(x, expected):
    result = sign(x)
    assert result == expected
    assert type(result) is int


def test_sign_rejects_nan():
    with pytest.raises(ValueError):
        sign(float("nan"))


@pytest.mark.parametrize("x", [None, "", "1"])
def test_sign_rejects_non_number(x):
    with pytest.raises(TypeError):
        sign(x)


@pytest.mark.parametrize(
    ("x", "expected"),
    [(0, 0), (2, 8), (-3, -27), (1.5, 3.375), (-0.5, -0.125)],
)
def test_cube(x, expected):
    result = cube(x)
    assert result == expected
    assert type(result) is type(x)
