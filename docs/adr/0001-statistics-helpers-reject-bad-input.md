# Statistics helpers raise on empty input, non-numbers, NaN and infinities

The statistics helpers of `scratch.numbers` (`mean`, `median`, `mode`) raise `ValueError` with a one-line message for empty input and for NaN or an infinity, and `TypeError` for any value that is not an `int` or a `float`, `bool` included. This is deliberately unlike `percent()`, which returns `0.0` for a zero whole: the mean of nothing has no value, and a made-up `0.0` would hide the mistake from a caller and from a later `scratch` CLI that prints the result. `bool` is rejected although Python treats it as an `int`, so that `mean([True, False])` cannot pass as a mean of numbers. NaN and infinities are rejected because they are `float` values that give no usable statistic: NaN makes `median` depend on the input order.

## Considered Options

- Return `0.0` or `None` for empty input, like `percent()`.
- Skip non-numbers, or convert numeric strings.
- Accept `bool` as `0`/`1`, like the stdlib `statistics` module.
- Let NaN and infinities pass through the float arithmetic.
