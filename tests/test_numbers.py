from enum import IntEnum

import pytest

from scratch.numbers import clamp_int, cube, is_even, is_odd, ordinal, percent, sign


def test_is_even():
    assert is_even(0)
    assert is_even(2)
    assert is_even(-4)
    assert not is_even(1)
    assert not is_even(-3)


@pytest.mark.parametrize("n", [-4, -3, -1, 0, 1, 2, 3, 7, 10])
def test_is_odd(n):
    assert is_odd(n) is (n in (-3, -1, 1, 3, 7))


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
    ("value", "low", "high", "expected"),
    [
        (5, 1, 10, 5),  # inside the range
        (-3, 1, 10, 1),  # below the range
        (42, 1, 10, 10),  # above the range
        (1, 1, 10, 1),  # low end included
        (10, 1, 10, 10),  # high end included
        (7, 3, 3, 3),  # low == high
        (0, -10, -5, -5),  # negative range
        (-20, -10, -5, -10),
    ],
)
def test_clamp_int(value, low, high, expected):
    result = clamp_int(value, low, high)
    assert result == expected
    assert type(result) is int


class _Color(IntEnum):
    RED = 1


class _MyInt(int):
    pass


@pytest.mark.parametrize("bad", [True, False, 1.0, None, "1", _Color.RED, _MyInt(1)])
@pytest.mark.parametrize("position", ["value", "low", "high"])
def test_clamp_int_rejects_non_int(bad, position):
    args = {"value": 5, "low": 1, "high": 10}
    args[position] = bad
    with pytest.raises(TypeError, match=f"^{position} must be an int$"):
        clamp_int(**args)


def test_clamp_int_rejects_low_greater_than_high():
    with pytest.raises(
        ValueError, match=r"^low \(10\) must not be greater than high \(1\)$"
    ):
        clamp_int(5, 10, 1)


def test_clamp_int_checks_types_before_range():
    with pytest.raises(TypeError, match="^high must be an int$"):
        clamp_int(5, 10, 1.0)


def test_clamp_int_docstring_examples():
    doc = " ".join(clamp_int.__doc__.split())
    assert "low..high (both ends included)" in doc
    assert "clamp_int(5, 1, 2.0) raises TypeError" in doc
    assert "clamp_int(5, 10, 1) raises ValueError" in doc


@pytest.mark.parametrize(
    ("x", "expected"),
    [(0, 0), (2, 8), (-3, -27), (1.5, 3.375), (-0.5, -0.125)],
)
def test_cube(x, expected):
    result = cube(x)
    assert result == expected
    assert type(result) is type(x)


def test_mean():
    import pytest
    from scratch.numbers import mean
    assert mean([1, 2, 3]) == 2.0
    assert mean([2.5]) == 2.5
    assert mean([-1, 1]) == 0.0
    assert mean(x for x in [1, 3]) == 2.0
    with pytest.raises(ValueError):
        mean([])


def test_median():
    from scratch.numbers import median
    assert median([3, 1, 2]) == 2
    assert median([1, 2, 3, 4]) == 2.5
    with pytest.raises(ValueError):
        median([])


def test_percentile_interpolates_linearly():
    from scratch.numbers import percentile
    assert percentile([1, 2, 3, 4], 25) == 1.75
    assert percentile([1, 2, 3, 4], 50) == 2.5
    assert percentile([1, 2, 3, 4], 75) == 3.25


def test_percentile_ends_are_min_and_max():
    from scratch.numbers import percentile
    xs = [5, -2.5, 9, 0, 3]
    assert percentile(xs, 0) == min(xs)
    assert percentile(xs, 100) == max(xs)


@pytest.mark.parametrize("p", [0, 25, 37.5, 50, 100])
def test_percentile_single_value_is_that_value_as_float(p):
    from scratch.numbers import percentile
    result = percentile([7], p)
    assert result == 7.0
    assert type(result) is float


def test_percentile_returns_float_for_whole_int_result():
    from scratch.numbers import percentile
    result = percentile([1, 2, 3], 50)
    assert result == 2.0
    assert type(result) is float


def test_percentile_ignores_input_order_and_keeps_input():
    from scratch.numbers import percentile
    xs = [4, 1, 3, 2]
    assert percentile(xs, 25) == percentile([1, 2, 3, 4], 25) == 1.75
    assert xs == [4, 1, 3, 2]


def test_percentile_accepts_generator():
    from scratch.numbers import percentile
    assert percentile((x for x in [4, 1, 3, 2]), 50) == 2.5


def test_percentile_empty_raises():
    from scratch.numbers import percentile
    with pytest.raises(ValueError):
        percentile([], 50)


@pytest.mark.parametrize("p", [-0.001, -1, 100.001, 101])
def test_percentile_p_out_of_range_raises(p):
    from scratch.numbers import percentile
    with pytest.raises(ValueError):
        percentile([1, 2, 3], p)


def test_percentile_nan_raises():
    from scratch.numbers import percentile
    nan = float("nan")
    with pytest.raises(ValueError):
        percentile([1, nan, 3], 50)
    with pytest.raises(ValueError):
        percentile([1, 2, 3], nan)


@pytest.mark.parametrize("p", [True, False, None, "50", [50], 1j])
def test_percentile_rejects_bool_and_non_number_p(p):
    from scratch.numbers import percentile
    with pytest.raises(TypeError, match="^p must be an int or a float$"):
        percentile([1, 2], p)


def test_percentile_checks_p_type_before_values():
    from scratch.numbers import percentile
    with pytest.raises(TypeError, match="^p must be an int or a float$"):
        percentile([], True)


def test_variance_is_population_variance():
    from scratch.numbers import variance
    assert variance([1, 2, 3, 4]) == 1.25
    assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0


@pytest.mark.parametrize("xs", [[5], [7, 7, 7]])
def test_variance_without_spread_is_zero(xs):
    from scratch.numbers import variance
    result = variance(xs)
    assert result == 0.0
    assert type(result) is float


def test_variance_returns_float_for_int_input():
    from scratch.numbers import variance
    result = variance([2, 4, 4, 4, 5, 5, 7, 9])
    assert type(result) is float


def test_variance_accepts_generator():
    from scratch.numbers import variance
    xs = [2, 4, 4, 4, 5, 5, 7, 9]
    assert variance(x for x in xs) == variance(xs) == 4.0


def test_variance_keeps_input():
    from scratch.numbers import variance
    xs = [4, 1, 3, 2]
    variance(xs)
    assert xs == [4, 1, 3, 2]


def test_variance_empty_raises():
    from scratch.numbers import variance
    with pytest.raises(ValueError):
        variance([])


def test_variance_nan_raises():
    from scratch.numbers import variance
    with pytest.raises(ValueError):
        variance([1, float("nan"), 3])


@pytest.mark.parametrize("xs", [[1, None], [1, "2"], ["a"]])
def test_variance_non_number_raises_type_error(xs):
    from scratch.numbers import variance
    with pytest.raises(TypeError):
        variance(xs)


def test_mode():
    from scratch.numbers import mode
    assert mode([1, 2, 2, 3]) == 2
    assert mode([5]) == 5
    with pytest.raises(ValueError):
        mode([])
