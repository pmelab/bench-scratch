import pytest

from scratch.text import (
    count_vowels,
    slugify,
    snake_case,
    title_case,
    truncate,
    word_count,
    word_counts,
)


def test_word_count():
    assert word_count("one two  three") == 3
    assert word_count("") == 0


def test_title_case():
    assert title_case("hello world") == "Hello World"


def test_title_case_keeps_small_words_lower_case():
    assert title_case("the lord of the rings") == "The Lord of the Rings"
    assert title_case("war and peace") == "War and Peace"
    assert title_case("an apple a day") == "An Apple a Day"


def test_title_case_capitalizes_small_first_word():
    for word in ["a", "an", "and", "of", "the"]:
        assert title_case(word) == word.capitalize()
    assert title_case("  the end") == "  The End"


def test_title_case_small_words_match_whole_words_only():
    assert title_case("theory of andes") == "Theory of Andes"


def test_title_case_keeps_all_upper_case_words():
    assert title_case("the NASA api") == "The NASA Api"
    assert title_case("API docs") == "API Docs"
    assert title_case("use HTTP2 now") == "Use HTTP2 Now"
    assert title_case("NASA") == "NASA"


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


def test_reverse_words_keeps_trailing_punctuation():
    from scratch.text import reverse_words

    assert reverse_words("hello big world!") == "world big hello!"
    assert reverse_words("hello world.") == "world hello."
    assert reverse_words("is it you?") == "you it is?"
    assert reverse_words("hello.") == "hello."
    assert reverse_words("wait what?!") == "what wait?!"
    assert reverse_words("hello world !") == "world hello!"
    assert reverse_words("!") == "!"


def test_reverse_words_moves_only_trailing_punctuation():
    from scratch.text import reverse_words

    assert reverse_words("Hi. you there") == "there you Hi."
    assert reverse_words("hello, world") == "world hello,"


def test_reverse_words_collapses_whitespace_between_words():
    from scratch.text import reverse_words

    assert reverse_words("a   b\t\nc") == "c b a"
    assert reverse_words("a b  ") == "b a"


def test_reverse_words_keeps_leading_spaces():
    from scratch.text import reverse_words

    assert reverse_words("  a   b c") == "  c b a"
    assert reverse_words("    hello") == "    hello"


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


def test_word_counts_counts_words():
    result = word_counts("a b a")
    assert result == {"a": 2, "b": 1}
    assert type(result) is dict


def test_word_counts_empty_and_none():
    assert word_counts("") == {}
    assert word_counts(" \n\t") == {}
    assert word_counts(None) == {}


def test_word_counts_ignores_case_with_casefold():
    assert word_counts("The the THE") == {"the": 3}
    assert word_counts("Straße STRASSE") == {"strasse": 2}


def test_word_counts_splits_like_word_count():
    text = "one\ttwo\n\none  two"
    assert word_counts(text) == {"one": 2, "two": 2}
    for t in ["", "one two  three", text, "Hello, hello"]:
        assert sum(word_counts(t).values()) == word_count(t)


def test_word_counts_keeps_punctuation():
    assert word_counts("Hello, hello") == {"hello,": 1, "hello": 1}


def test_word_counts_keeps_first_appearance_order():
    assert list(word_counts("b a b")) == ["b", "a"]


def test_snake_case_example():
    assert snake_case("Hello World-Again!") == "hello_world_again"


def test_snake_case_lower_cases_words():
    assert snake_case("FooBar BAZ") == "foobar_baz"


def test_snake_case_drops_punctuation():
    assert snake_case("don't, stop.") == "dont_stop"
    assert snake_case("!?") == ""


def test_snake_case_collapses_whitespace_and_hyphen_runs():
    assert snake_case("a  \t b--c - d") == "a_b_c_d"
    assert snake_case("  -lead and trail-  ") == "lead_and_trail"


def test_count_vowels_example():
    assert count_vowels("Hello World") == 3


def test_count_vowels_ignores_case():
    assert count_vowels("AEIOU aeiou") == 10


def test_count_vowels_counts_only_aeiou():
    assert count_vowels("rhythm y Y") == 0
    assert count_vowels("") == 0
    assert count_vowels("äé 123!") == 0
