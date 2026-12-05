# bench-scratch

A throw-away project for end-to-end tests of the workbench workflows (pmelab/workbench#335). Run the tests with `mise run test`.

## Helpers

- `scratch.numbers`: `is_even`, `percent`, `ordinal`, `sign`
- `scratch.text`: `word_count`, `title_case`, `truncate`, `reverse_words`, `slugify`, `word_counts`

<!-- bot note: sign() reviewed in E2E campaign 3 -->

Run the tests with `uvx pytest -q`.

## Contributing

Run `pytest -q` before you open a PR.
