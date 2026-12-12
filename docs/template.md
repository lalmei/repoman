# The template

Repoman uses a single **Copier** template to generate Python projects. This page describes what the template is, how it is configured, what it generates, and how optional features work.

## What the template is

- **Single Copier template** used by `repoman create` and `repoman update`. When you run `repoman create --project_name my-project`, Copier runs against this template with your answers and writes the generated project to disk.
- **Location:** The template lives under `src/repoman/main_template/`. Copier is configured in `src/repoman/copier.yml` (in the repoman repo), which defines prompts, defaults, and `_subdirectory: main_template/` so Copier uses that directory as the template root.
- **Rendering:** All template files use the `.jinja` suffix. Copier + Jinja2 render them with your answers and repoman's custom Jinja extensions (e.g. `slugify`, `git_user_name`, `current_year`). Answers are stored in `.copier-answers.yml` in the generated project and are used again by `repoman update` to re-apply the template.

For the full list of prompts and defaults, see [Template prompts](template-prompts.md). For conditional structure and generated layout, see [Template structure](template-structure.md).

The installed CLI's `--version` reads the version from the wheel's distribution metadata. The distribution name can differ from the Python import name.

## Adding commands and feature overlays (generator add)

Generated projects that have a CLI can add new subcommands without editing repoman's core template:

- **Command:** `repoman generator add <command_name>`
- **What it does:** Uses a **Copier-backed command extension template** under `src/repoman/extentions/command_template/` (the directory is named `extentions` in the repo—historical spelling). It creates a new command module under `src/{{ package }}/cli/commands/<command_name>/`, a reusable `src/{{ package }}/<command_name>_operation.py` module, and a test file under `tests/test_cli/test_<command_name>.py`, and records extension lifecycle metadata in `.repoman/extensions.yml`.

From a generated project, `repoman generator add sample_command` creates a starter you can run with `uv run <cli-name> sample_command`. Add `--project-id example-project` to display a project ID. The generated tests call the command through the root CLI and check its output.

The generated CLI's `--debug-info` reports interpreter and platform versions, package information, and which relevant environment variables are set. It omits environment values and the Python executable path. Verbose logging reports whether configuration loaded and omits settings values.

## Custom Jinja extensions

During Copier render, repoman uses custom Jinja extensions (defined in `src/repoman/extensions.py` and referenced in copier `_jinja_extensions`):

- **SlugifyExtension:** Provides `slugify` (e.g. `slugify('_')` for Python import names). Used in defaults for package and CLI names.
- **GitExtension:** Provides `git_user_name` and `git_user_email` for author defaults when Git is configured.
- **CurrentYearExtension:** Provides `current_year` for copyright and other dates.

These are used in `copier.yml` defaults and in template files; you do not need to configure them when running `repoman create` or `repoman update`.

## Python and FastAPI versions

Generated Python projects default to Python 3.15 for local development via `.python-version`. Package metadata still supports Python 3.11 and later, and the GitHub and GitLab test matrices cover Python 3.11 through 3.15. To use an older supported interpreter locally, run `uv sync --python 3.11` and use the same `--python` option with `uv run`.

The FastAPI preset uses FastAPI 0.163.1 or later and runs its production container on Python 3.15.

## See also

- [Template prompts](template-prompts.md)
- [Template structure](template-structure.md)
