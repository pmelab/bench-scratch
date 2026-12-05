# scratch

Small, dependency-free helpers for text and numbers, used as a throw-away project for workflow tests.

## Text cases

**Case helper**:
A helper that rewrites text as a sequence of words in one fixed case style (`snake_case`, `kebab-case`, `camelCase` or `PascalCase`). All case helpers find the same words in a text; they differ only in how they join the words and which letters they make upper case.
_Avoid_: case converter, identifier helper

**Word** (in a case helper):
A run of letters and digits that the case helpers keep together. Punctuation inside a word is removed, not kept.
_Avoid_: token, part, segment

**Separator**:
A character that ends one word and starts the next: whitespace, `-` or `_`. A run of separators counts as one.
_Avoid_: delimiter

**Case boundary**:
A place inside a run of letters and digits where a new word starts because of letter case: before a capital that follows a lower-case letter or a digit (`fooBar`, `html5Parser`), and before the last capital of a run of capitals that a lower-case letter follows (`HTTPServer`). Digits alone never make a case boundary.
_Avoid_: hump, camel break

**Slug**:
The output of `slugify()`: a lower-case, URL-friendly text with an optional length limit. A slug is not a case helper output.
