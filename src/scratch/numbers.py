"""Small number helpers."""


def is_even(n: int) -> bool:
    """Return True when n is divisible by 2."""
    return n % 2 == 0


def percent(part: float, whole: float) -> float:
    """Return part as a percentage of whole, rounded to one decimal."""
    return round(part / whole * 100, 1)
