"""Small number helpers."""


def is_even(n: int) -> bool:  # noqa: D103
    """Return True when n is divisible by 2."""
    return n % 2 == 0


def percent(part: float, whole: float) -> float:
    """Return part as a percentage of whole, rounded to one decimal.

    A zero whole yields 0.0 instead of raising ZeroDivisionError.
    """
    if whole == 0:
        return 0.0
    return round(part / whole * 100, 1)
