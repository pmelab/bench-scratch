"""Small text helpers."""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def title_case(text: str) -> str:
    """Return text with the first letter of each word in upper case."""
    return " ".join(word[:1].upper() + word[1:] for word in text.split(" "))


def truncate(text: str, limit: int) -> str:
    """Return text cut to at most limit characters, ending in '…' when cut."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"


def reverse_words(text):
    """Return the words of text in reverse order."""
    words = text.split(" ")
    out = ""
    for i in range(len(words) - 1, 0, -1):
        out = out + words[i] + " "
    return out
