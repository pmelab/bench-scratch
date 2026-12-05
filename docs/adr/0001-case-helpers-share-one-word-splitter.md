# Case helpers share one word splitter that also splits on case changes

`snake_case()`, `kebab_case()`, `camel_case()` and `pascal_case()` find words in the same way and differ only in the join and the capitals, so each one can read the output of the others (`camel_case("foo_bar") == "fooBar"`, `snake_case("fooBar") == "foo_bar"`). For this, whitespace, `-` and `_` separate words, other punctuation is removed without a split, and a case boundary starts a new word. This changes the existing `snake_case()`: `"FooBar BAZ"` now gives `"foo_bar_baz"`, not `"foobar_baz"`, and `_` is no longer kept inside a word.

Words come out in lower case; `camel_case()` and `pascal_case()` make only the first character of a word upper case, with no acronym list (`pascal_case("HTTP server") == "HttpServer"`). This keeps the output independent of input case, at the cost of losing acronym capitals and of splitting a plural acronym such as `"IDs"` into `i`, `ds`. A word that starts with a digit cannot get a capital, so `camel_case("a 2b") == "a2b"` and the word boundary is lost in camel/pascal output.

## Considered Options

- Keep `snake_case()` as it was and give camel/pascal their own rules: rejected, because the helpers would then disagree on what a word is (the reason the first `kebab_case()`, PR #40, was dropped).
- Split on all punctuation, like `slugify()`: rejected, because `"don't"` would become two words.
- Keep all-capital words in capitals in camel/pascal output, or keep an acronym list: rejected, because the output then depends on input case or on a list we must maintain.
