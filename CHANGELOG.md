# Changelog

- Initial text helpers.
- `truncate()` takes an `ellipsis` keyword argument and raises `ValueError` when the ellipsis is longer than `limit`.
- `truncate()` raises `TypeError` for a non-`str` text or a non-`int` limit.
- Add is_even() in scratch.numbers.
- Add percent() in scratch.numbers; a zero whole returns 0.0.
- `slugify()` takes a `max_length` argument and cuts the slug at a hyphen boundary.
- Add `word_counts()` in `scratch.text`.
- Add `snake_case()` in `scratch.text`.
- `reverse_words()` keeps trailing `.`, `!` or `?` at the end of the result.
- Add `ordinal()` in `scratch.numbers`; zero or a negative number raises `ValueError`; a non-`int` value such as `None` (or a `bool`) raises `TypeError`.
- Add `sign()` in `scratch.numbers`; NaN raises `ValueError`.
- Add `count_vowels()` in `scratch.text`.
- Document the release process in `CHANGELOG.md`.
- `title_case()` keeps words that are all upper case (such as "NASA") as they are.
- `title_case()` keeps "a", "an", "and", "of" and "the" lower-case unless they are the first word.
- Add `clamp_int()` in `scratch.numbers`; a non-`int` argument (also `bool` or `float`) raises `TypeError`; `low > high` raises `ValueError`.
- Add `cube()` in `scratch.numbers`.
