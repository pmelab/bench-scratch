import pytest

from scratch.text import slugify, title_case, truncate, word_count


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
