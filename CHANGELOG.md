# Changelog

- Initial text helpers.
- `truncate()` takes an `ellipsis` keyword argument and raises `ValueError` when the ellipsis is longer than `limit`.
- `truncate()` raises `TypeError` for a non-`str` text or a non-`int` limit.
- Add is_even() in scratch.numbers.
- `slugify()` takes a `max_length` argument and cuts the slug at a hyphen boundary.
- Add `word_frequencies()` in `scratch.text`.
