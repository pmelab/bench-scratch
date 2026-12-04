# bench-scratch

A throw-away project for end-to-end tests of the workbench workflows (pmelab/workbench#335). Run the tests with `mise run test`.

## Helpers

- `scratch.numbers`: `is_even`
- `scratch.text`: `word_count`, `title_case`, `truncate`, `reverse_words`, `slugify`, `word_counts`

## Usage

```python
from scratch.text import slugify
slugify("Hello, World!")  # "hello-world"
```
