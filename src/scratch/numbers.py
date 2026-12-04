"""Small number helpers."""


def is_even(n: int) -> bool:
    """Return True when n is divisible by 2."""
    return n % 2 == 0


def percent(part: float, whole: float) -> float:
    """Return part as a percentage of whole, rounded to one decimal.

    A zero whole yields 0.0 instead of raising ZeroDivisionError.
    """
    if whole == 0:
        return 0.0
    return round(part / whole * 100, 1)


def clamp(value: float, low: float, high: float) -> float:
    """Return value limited to the range [low, high].

    Raise ValueError when low > high.
    """
    if low > high:
        raise ValueError(f"low ({low}) must not be greater than high ({high})")
    return max(low, min(value, high))
