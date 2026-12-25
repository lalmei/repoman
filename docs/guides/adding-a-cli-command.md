# Adding a CLI command

This page explains how to add a **new subcommand to a repoman-generated project’s CLI** (the project you created with `repoman create`), not how to add commands to repoman itself. Your generated project must have been created **with** a CLI (you set a CLI name when creating the project).

## Command: repoman generator add

From the **generated project** directory (or by passing `--project-dir`):

```bash
repoman generator add <command_name>
```

Example: `repoman generator add mycommand` creates a new CLI subcommand `mycommand` in your project.

- **`<command_name>`** must be a valid Python identifier (e.g. `mycommand`, `my_command`).
- Repoman uses a **Copier-backed command extension template** (under `src/repoman/extentions/command_template/` in the repoman repo) to generate files and track extension lifecycle metadata for future sync/update.

## What gets created

- A **command module** under `src/<your_package>/cli/commands/<command_name>/` (e.g. `__init__.py` and any template files).
- A framework-independent operation under `src/<your_package>/<command_name>_operation.py`. Python and HTTP callers can use `project_message()` directly. The command maps its validation error to a Typer parameter error.
- A **test file** under `tests/test_cli/test_<command_name>.py`.

The new subcommand is discovered by your project’s CLI (Typer) so it appears when you run your project’s entry point (e.g. `uv run my-app mycommand`).

## Options

| Option                | Description                                                                                               |
| --------------------- | --------------------------------------------------------------------------------------------------------- |
| `--project-dir`, `-d` | Project directory (default: current directory). Use this if you are not already in the generated project. |
| `--answers`, `-a`     | Path to the project’s `.copier-answers.yml` (so repoman can resolve the package name and paths).          |
| `--force`, `-f`       | Overwrite existing files if the command or test file already exists.                                      |
| `--dry-run`           | Show what would be created without writing files.                                                         |

## Example

```bash
cd my-repoman-generated-project
repoman generator add report --dry-run   # preview
repoman generator add report             # create
```

For more on the template and the command template location, see [The template — Adding new CLI commands](../template.md). For all repoman CLI options, see the [CLI reference](../cli.md).

## Example project diagnostic

Run `repoman generator add doctor` in a generated project to scaffold a
project-specific diagnostic. For a CLI that can read Parquet through an
optional PyArrow install, replace the generated command module with:

```python
import json
from importlib.util import find_spec

from typer import Typer, echo

app = Typer(invoke_without_command=True)


@app.callback()
def run() -> None:
    """Report whether the optional Parquet reader is installed."""
    echo(json.dumps({"pyarrow_installed": find_spec("pyarrow") is not None}))
```

Run `uv run <cli-name> doctor` and update the generated command test to
parse stdout as JSON and check the field. The probe works with PyArrow
present or absent and leaves the optional package unloaded. Use the built-in
`--debug-info` flag for Python and package version information.
