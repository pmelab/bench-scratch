"""Small text helpers."""

import re


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def title_case(text: str) -> str:
    """Return text with the first letter of each word in upper case."""
    return " ".join(word[:1].upper() + word[1:] for word in text.split(" "))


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
    """Return the words of text in reverse order."""
    return " ".join(reversed(text.split()))


def slugify(text: str) -> str:
    """Return text in lower case, with runs of spaces and punctuation as one hyphen."""
    return re.sub(r"[\W_]+", "-", text.lower()).strip("-")


def word_frequencies(text: str | None) -> dict[str, int]:
    """Return how often each word of text occurs, ignoring case; None gives {}."""
    counts: dict[str, int] = {}
    for word in (text or "").split():
        key = word.casefold()
        counts[key] = counts.get(key, 0) + 1
    return counts
