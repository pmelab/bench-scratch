"""Small number helpers."""


def is_even(n: int) -> bool:  # type: ignore
    """Return True when n is divisible by 2."""
    return n % 2 == 0


def percent(part: float, whole: float) -> float:
    """Return part as a percentage of whole, rounded to one decimal.

    A zero whole yields 0.0 instead of raising ZeroDivisionError.
    """
    if whole == 0:
        return 0.0
    return round(part / whole * 100, 1)


def ordinal(n: int) -> str:
    """Return n with its English ordinal suffix, e.g. 1 -> "1st", 11 -> "11th".

    Raises TypeError if n is not an int (bool included) and ValueError if n < 1.
    """
    if type(n) is not int:
        raise TypeError("n must be an int")
    if n < 1:
        raise ValueError(f"ordinal() requires a positive integer, got {n}")
    if n % 100 in (11, 12, 13):
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"
