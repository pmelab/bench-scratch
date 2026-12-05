"""Small text helpers."""

import re


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


SMALL_WORDS = frozenset({"a", "an", "and", "of", "the"})


def title_case(text: str) -> str:
    """Return text with the first letter of each word in upper case.

    The small words "a", "an", "and", "of" and "the" stay lower-case,
    unless they are the first word. A word that is all upper case (an
    acronym such as "NASA") stays as it is.

    >>> title_case("the lord of the rings")
    'The Lord of the Rings'
    >>> title_case("the NASA api")
    'The NASA Api'
    """
    words = text.split(" ")
    first = next((i for i, word in enumerate(words) if word), 0)
    return " ".join(
        word if i != first and word in SMALL_WORDS else word[:1].upper() + word[1:]
        for i, word in enumerate(words)
    )


def truncate(text: str, limit: int, *, ellipsis: str = "…") -> str:
    """Return text cut to at most limit characters, ending in ellipsis when cut."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    if not isinstance(limit, int):
        raise TypeError("limit must be an int")
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if len(ellipsis) > limit:
        raise ValueError("ellipsis must not be longer than limit")
    if len(text) <= limit:
        return text
    return text[: limit - len(ellipsis)] + ellipsis


def reverse_words(text: str) -> str:
    """Return the words of text in reverse order, joined by single spaces.

    Leading spaces of text stay at the start of the result.
    Trailing sentence punctuation (".", "!" or "?") stays at the end of the result.
    """
    indent = text[: len(text) - len(text.lstrip(" "))]
    words = text.split()
    if not words:
        return indent
    last = words[-1].rstrip(".!?")
    punct = words[-1][len(last):]
    words[-1:] = [last] if last else []
    return indent + " ".join(reversed(words)) + punct


def slugify(text: str, max_length: int | None = None) -> str:
    """Return text in lower case, with runs of spaces and punctuation as one hyphen.

    With max_length, cut the slug at a hyphen boundary so it is at most that long.
    A first word longer than max_length is cut at max_length.
    """
    slug = re.sub(r"[\W_]+", "-", text.lower()).strip("-")
    if max_length is None or len(slug) <= max_length:
        return slug
    head = slug[: max_length + 1]
    if "-" in head:
        return head[: head.rindex("-")]
    return slug[:max_length]


def word_counts(text: str | None) -> dict[str, int]:
    """Return how often each word of text occurs, ignoring case; None gives {}.

    >>> word_counts("The cat saw the dog")
    {'the': 2, 'cat': 1, 'saw': 1, 'dog': 1}
    """
    counts: dict[str, int] = {}
    for word in (text or "").split():
        key = word.casefold()
        counts[key] = counts.get(key, 0) + 1
    return counts


def snake_case(text: str) -> str:
    """Return text as lower-case words joined by "_".

    Punctuation is dropped; runs of whitespace or "-" become one "_".

    >>> snake_case("Hello World-Again!")
    'hello_world_again'
    """
    kept = re.sub(r"[^\w\s-]", "", text.lower())
    return "_".join(word for word in re.split(r"[\s-]+", kept) if word)


def count_vowels(text: str) -> int:
    """Return the number of the letters a, e, i, o, u in text, ignoring case.

    >>> count_vowels("Hello World")
    3
    """
    return sum(1 for char in text.lower() if char in "aeiou")
