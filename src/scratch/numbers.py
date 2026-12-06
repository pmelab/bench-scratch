"""Small number helpers."""

import argparse
import math
import sys
from typing import Iterable


def is_even(n: int) -> bool:  # type: ignore
    """Return True when n is divisible by 2."""
    return n % 2 == 0


def is_odd(n: int) -> bool:
    """Return True when n is not divisible by 2. Same rules as is_even()."""
    return not is_even(n)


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


def sign(x: float) -> int:
    """Return -1 for a negative number, 0 for zero and 1 for a positive number.

    Edge cases:

    - NaN: raises ValueError (no correct int answer exists).
    - Infinity: counts as a normal number: inf -> 1, -inf -> -1.
    - -0.0: counts as zero and returns 0.
    - Types: there is no type check. int and float (and so bool) work. A
      non-number such as None or "" raises Python's own TypeError from the
      comparison and never returns 0.
    """
    if x != x:
        raise ValueError("sign() is undefined for NaN")
    if x < 0:
        return -1
    if x > 0:
        return 1
    return 0


def clamp_int(value: int, low: int, high: int) -> int:
    """Return value limited to the range low..high (both ends included).

    Raises TypeError if value, low or high is not an int (bool and int
    subclasses included) and ValueError if low > high. The type check comes
    first, so a bad type always raises TypeError.

    Examples: clamp_int(5, 1, 10) -> 5, clamp_int(42, 1, 10) -> 10,
    clamp_int(5, 1, 2.0) raises TypeError, clamp_int(5, 10, 1) raises
    ValueError.
    """
    for name, arg in (("value", value), ("low", low), ("high", high)):
        if type(arg) is not int:
            raise TypeError(f"{name} must be an int")
    if low > high:
        raise ValueError(f"low ({low}) must not be greater than high ({high})")
    return min(max(value, low), high)


def cube(x: float) -> float:
    """Return x cubed (x ** 3) for an int or a float."""
    return x**3


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean of values.

    Takes any iterable, generators included. An empty input raises
    ValueError, like statistics.mean.
    """
    total = 0.0
    count = 0
    for v in values:
        total += v
        count += 1
    if count == 0:
        raise ValueError("mean() requires at least one value")
    return total / count


def median(values: Iterable[float]) -> float:
    """Return the median of values.

    For an even number of values, return the mean of the two middle values.
    An empty input raises ValueError, like mean().
    """
    s = sorted(values)
    n = len(s)
    if n == 0:
        raise ValueError("median() requires at least one value")
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2


def percentile(values: Iterable[float], p: float) -> float:
    """Return the p-th percentile of values, with p from 0 to 100.

    Method: linear interpolation between the two nearest ranks (the default
    of numpy.percentile, the same as Excel PERCENTILE.INC). The values are
    sorted into s; rank = p / 100 * (n - 1); the result is
    s[floor(rank)] + (s[ceil(rank)] - s[floor(rank)]) * (rank - floor(rank)).
    So p=0 gives the minimum, p=100 the maximum and p=50 the median.

    Takes any iterable, generators included; the input is not changed. The
    result is always a float.

    Raises TypeError if p is not an int or a float (bool included), like
    clamp_int(). The type check comes first, so a bad p always raises
    TypeError. Raises ValueError for an empty input, a p outside 0..100, a
    NaN p or a NaN in values. There is no type check on values: a non-number
    there raises Python's own TypeError.
    """
    if isinstance(p, bool) or not isinstance(p, (int, float)):
        raise TypeError("p must be an int or a float")
    if not 0 <= p <= 100:
        raise ValueError(f"p must be in 0..100, got {p}")
    s = sorted(values)
    if not s:
        raise ValueError("percentile() requires at least one value")
    if any(v != v for v in s):
        raise ValueError("percentile() is undefined for NaN values")
    rank = p / 100 * (len(s) - 1)
    lo = math.floor(rank)
    hi = math.ceil(rank)
    return float(s[lo] + (s[hi] - s[lo]) * (rank - lo))


def variance(values: Iterable[float]) -> float:
    """Return the population variance of values.

    Population variance divides by n, not n - 1:
    sum((x - m) ** 2 for x in values) / n, with m the mean and n the count.
    A single value gives 0.0.

    Takes any iterable, generators included; the input is not changed. The
    result is always a float.

    Raises ValueError for an empty input or a NaN in values. There is no type
    check on values: a non-number there raises Python's own TypeError.
    """
    xs = list(values)
    n = len(xs)
    if n == 0:
        raise ValueError("variance() requires at least one value")
    if any(v != v for v in xs):
        raise ValueError("variance() is undefined for NaN values")
    m = sum(xs) / n
    return float(sum((x - m) ** 2 for x in xs) / n)


def mode(values):
    """Return the most common value."""
    counts = {}
    for v in values:
        counts[v] = counts.get(v, 0) + 1
    if not counts:
        raise ValueError("mode() requires at least one value")
    return max(counts, key=counts.get)


class _UsageError(Exception):
    """Bad command-line input; main() reports it and returns 2."""


class _ArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise _UsageError(message)


def _finite_float(text: str) -> float:
    try:
        x = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a number: {text!r}") from None
    if not math.isfinite(x):
        raise argparse.ArgumentTypeError(f"not a finite number: {text!r}")
    return x


def main(argv=None) -> int:
    """Run the command line: python -m scratch.numbers <function> <numbers...>.

    Print the result on stdout and return 0. For bad input, print one line
    "scratch.numbers: error: <message>" on stderr and return 2.
    """
    parser = _ArgumentParser(
        prog="scratch.numbers",
        description="Compute mean, median or percentile of numbers.",
    )
    parser.add_argument("function", choices=["mean", "median", "percentile"])
    parser.add_argument("numbers", nargs="+", type=_finite_float)
    parser.add_argument(
        "--p", type=_finite_float, help="percentile from 0 to 100 (percentile only)"
    )
    try:
        try:
            args = parser.parse_intermixed_args(argv)
        except SystemExit as e:  # --help
            return e.code if isinstance(e.code, int) else 0
        if args.function == "percentile":
            if args.p is None:
                raise _UsageError("percentile requires --p")
            result = percentile(args.numbers, args.p)
        elif args.p is not None:
            raise _UsageError(f"--p is only valid for percentile, not {args.function}")
        elif args.function == "mean":
            result = mean(args.numbers)
        else:
            result = median(args.numbers)
    except (_UsageError, ValueError, TypeError) as e:
        print(f"scratch.numbers: error: {e}", file=sys.stderr)
        return 2
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
