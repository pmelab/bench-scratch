# CLI commands are derived from helper signatures

The `scratch` command-line interface has one command per helper, and every new helper must get one. So `scratch/cli.py` builds each command from the helper itself: it walks the public functions of `scratch.text` and `scratch.numbers` and builds the `argparse` subcommand from the function's signature and type annotations. We do not write one subcommand per helper by hand. A new helper gets its command with no change to the CLI. As a consequence, a helper's parameter names, defaults and annotations are now part of the CLI's interface: renaming a parameter renames a positional's metavar or an option such as `--max-length`.

## Considered Options

- One hand-written subcommand per helper. This is explicit, but every new helper needs an edit to the CLI, and only a coverage test catches a missed one.
