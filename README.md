# bench-scratch

A throw-away project for end-to-end tests of the workbench workflows (pmelab/workbench#335). Run the tests with `mise run test`.

## Helpers

- `scratch.numbers`: `is_even`, `percent`, `ordinal`, `sign`
- `scratch.text`: `word_count`, `title_case`, `truncate`, `reverse_words`, `slugify`, `word_counts`

## Command line

`scratch.numbers` has a small command line. The project is not installed, so put `src` on `PYTHONPATH`:

```sh
PYTHONPATH=src python -m scratch.numbers mean 1 2 3 4            # 2.5
PYTHONPATH=src python -m scratch.numbers median 1 3 5            # 3.0
PYTHONPATH=src python -m scratch.numbers percentile --p 25 1 2 3 4 5   # 2.0
PYTHONPATH=src python -m scratch.numbers mean -- -1e5 2          # use -- before values like -1e5
```

The result goes to stdout. Bad input (an unknown function, no numbers, a value that is not a finite number, a missing or bad `--p`, or `--p` with `mean` or `median`) prints one line on stderr and exits with 2.

<!-- bot note: sign() reviewed in E2E campaign 3 -->

Run the tests with `uvx pytest -q`.
