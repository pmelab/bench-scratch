import pytest

from scratch.text import slugify, title_case, truncate, word_count, word_frequencies


def test_word_count():
    assert word_count("one two  three") == 3
    assert word_count("") == 0


def test_title_case():
    assert title_case("hello world") == "Hello World"


def test_truncate():
    assert truncate("abcdef", 4) == "abc…"
    assert truncate("abc", 4) == "abc"
    with pytest.raises(ValueError):
        truncate("abc", 0)


def test_truncate_rejects_non_str_text():
    with pytest.raises(TypeError):
        truncate(123, 4)
    with pytest.raises(TypeError):
        truncate(None, 4)


def test_truncate_rejects_non_int_limit():
    with pytest.raises(TypeError):
        truncate("abc", 4.0)
    with pytest.raises(TypeError):
        truncate("abc", "4")


def test_truncate_type_check_precedes_limit_check():
    with pytest.raises(TypeError):
        truncate(123, 0)


def test_truncate_custom_ellipsis():
    assert truncate("abcdef", 5, ellipsis="...") == "ab..."
    assert truncate("abcdef", 3, ellipsis="...") == "..."
    assert truncate("abcdef", 4, ellipsis="") == "abcd"
    assert truncate("abc", 5, ellipsis="...") == "abc"
    with pytest.raises(ValueError):
        truncate("abcdef", 2, ellipsis="...")


def test_reverse_words():
    from scratch.text import reverse_words

    assert reverse_words("a b c") == "c b a"
    assert reverse_words("hello") == "hello"
    assert reverse_words("") == ""


def test_slugify():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("  Many   spaces -- and_dots... ") == "many-spaces-and-dots"
    assert slugify("!?") == ""


def test_slugify_max_length_cuts_at_hyphen():
    assert slugify("Hello big world", max_length=10) == "hello-big"
    assert slugify("Hello big world", max_length=9) == "hello-big"
    assert slugify("Hello big world", max_length=8) == "hello"


def test_slugify_max_length_keeps_short_slug():
    assert slugify("Hello World", max_length=11) == "hello-world"
    assert slugify("Hello World", max_length=50) == "hello-world"
    assert slugify("Hello World", max_length=None) == "hello-world"


def test_slugify_max_length_long_first_word():
    assert slugify("Supercalifragilistic word", max_length=5) == "super"


def test_slugify_max_length_is_never_exceeded():
    title = "The quick, brown fox jumps over the lazy dog!"
    for n in range(0, 50):
        slug = slugify(title, max_length=n)
        assert len(slug) <= n
        assert not slug.endswith("-")


def test_word_frequencies_counts_words():
    result = word_frequencies("a b a")
    assert result == {"a": 2, "b": 1}
    assert type(result) is dict


def test_word_frequencies_empty_and_none():
    assert word_frequencies("") == {}
    assert word_frequencies(" \n\t") == {}
    assert word_frequencies(None) == {}


def test_word_frequencies_ignores_case_with_casefold():
    assert word_frequencies("The the THE") == {"the": 3}
    assert word_frequencies("Straße STRASSE") == {"strasse": 2}


def test_word_frequencies_splits_like_word_count():
    text = "one\ttwo\n\none  two"
    assert word_frequencies(text) == {"one": 2, "two": 2}
    for t in ["", "one two  three", text, "Hello, hello"]:
        assert sum(word_frequencies(t).values()) == word_count(t)


def test_word_frequencies_keeps_punctuation():
    assert word_frequencies("Hello, hello") == {"hello,": 1, "hello": 1}


def test_word_frequencies_keeps_first_appearance_order():
    assert list(word_frequencies("b a b")) == ["b", "a"]
