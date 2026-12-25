# CLI Reference

Repoman provides a command-line interface for generating and managing Python projects from templates.

## Running repoman

From the project root (with dependencies installed):

```bash
uv run repoman [COMMAND] [OPTIONS]
# or
uv run python -m repoman [COMMAND] [OPTIONS]
```

If repoman is installed (e.g. `pip install` or `uv pip install -e .`):

```bash
repoman [COMMAND] [OPTIONS]
```

## Global options

These options apply to the main `repoman` command and can be used with any subcommand:

| Option                 | Short | Description                                  |
| ---------------------- | ----- | -------------------------------------------- |
| `--verbose`            | `-v`  | Enable verbose (DEBUG) logging               |
| `--version`            |       | Print version and exit                       |
| `--debug-info`         |       | Print debug information                      |
| `--theme`              |       | Set theme: `light` or `dark` (default: dark) |
| `--dry-run`            |       | Show changes but do not execute them         |
| `--install-completion` |       | Install shell completion                     |
| `--show-completion`    |       | Show shell completion script                 |
| `--help`               |       | Show help and exit                           |

## Commands

### inspect

Inspect a git repository and report whether it looks repoman-managed and ready for `repoman update`.

```bash
repoman inspect [OPTIONS]
```

**Options**

| Option       | Short | Description                                                    |
| ------------ | ----- | -------------------------------------------------------------- |
| `--path`     | `-p`  | Path to the git repository (default: current directory)        |
| `--answers`  | `-a`  | Override path to the answers file                              |
| `--format`   | `-f`  | Output format: `table` (default) or `json`                     |
| `--no-header`|       | Hide column headers for terminal output                        |

**Examples**

```bash
repoman inspect
repoman inspect --path ./my-project
repoman inspect --path ./my-project --format json
repoman inspect --path ./my-project --answers ./my-project/custom-answers.yml
```

### create

Create a new project using a bundled repoman template. For the default (interactive or answers-based) flow, use options; project name is passed with `--project_name` / `-pn`. Alternatively, use a subcommand (e.g. `create cli`) and pass the project name as a positional argument.

```bash
repoman create [OPTIONS]
# or with a preset subcommand (positional project name):
repoman create cli cli PROJECT_NAME [OPTIONS]
```

**Document review pilot**

Add `--document-review` to the Python CLI scaffold to include a bounded
draft and review workflow and a credential-free comparison fixture.

```sh
repoman create cli cli review-demo --document-review
cd review-demo
uv run review-demo document_review summarize-document document-review-example/cohort.md \
  --mode compare --fixture document-review-example/fixture.json
```

The generated `document-review-example/README.md` explains the results and
the executable adapter interface for comparing both modes with a real model.

**Research pipeline**

Generate a one-stage CLI that counts lines and words in a local file. Each run
prints its attempt directory. Inspect `summary.json` for the counts and
`manifest.json` for the stage timing and outcome.

```sh
repoman create cli cli research-demo --research-pipeline
cd research-demo
uv run research-demo run -c research-pipeline-example/run.json
```

**Options (default create)**

| Option          | Short | Description                                                                 |
| --------------- | ----- | --------------------------------------------------------------------------- |
| `--project_name` | `-pn` | **Required** for default create. Name of the project to create.             |
| `--template`    | `-t`  | Path to custom template (defaults to bundled main template)                 |
| `--vcs-ref`     |       | Git ref for a local versioned template |
| `--trust`       |       | Allow custom template code and tasks |
| `--output`      | `-o`  | Output directory (defaults to current directory)                             |
| `--answers`     | `-a`  | Path to answers file for non-interactive use                                |
| `--preset`      | `-p`  | Use a preset: `cli`, `cpp`, `docs-only`, `library`, `fastapi` (non-interactive) |
| `--force`       | `-f`  | Force overwrite of existing files                                          |
| `--dry-run`     |       | Show what would be created without creating                                 |

**Examples (default create)**

```bash
repoman create --project_name my-new-project
repoman create -pn my-app --output /path/to/parent --force
repoman create --project_name my-app --answers .copier-answers.yml --dry-run
repoman create -pn my-app --preset cli
repoman create -pn my-lib --preset cpp
```

**Create subcommands (preset-based, positional project name)**

Each subcommand creates a project using a preset and takes the project name as a positional argument:

| Subcommand | Preset   | Description                                              |
| ---------- | -------- | -------------------------------------------------------- |
| `create cli`     | cli      | Plain CLI project (no FastAPI or dataset)                |
| `create cpp`     | cpp      | Meson-based C++ library project                          |
| `create docs`    | docs_only| Documentation-only project                                |
| `create library` | library  | Library-style project (no CLI entry point)               |
| `create fastapi` | fastapi  | Project with FastAPI enabled                             |

**Examples (subcommands)**

```bash
repoman create cli cli my-cli-app
repoman create cpp cpp my-cpp-lib
repoman create library library my-lib --dry-run
repoman create docs docs-only docs-project --output /path/to/parent
repoman create fastapi fastapi my-api
repoman create fastapi fastapi my-api --postgres --tracing
```

**Astro personal site**

`repoman create astro PROJECT_NAME` creates a static portfolio with a profile,
Markdown projects, custom CSS, and CI. It accepts `--output`, `--force`, and
`--dry-run`. Use a release wheel to generate a site with portable template
metadata. Run `npm ci` and `npm run dev` in the generated site with Node.js
22.23.4 or newer.

### update

Update a project from its recorded Copier template. If the update leaves conflicts, the command lists affected paths and exits with status 1 so you can resolve them before committing.

```bash
repoman update PROJECT_DIR [OPTIONS]
```

**Arguments**

| Argument      | Required | Description                             |
| ------------- | -------- | --------------------------------------- |
| `PROJECT_DIR` | Yes      | Path to the project directory to update |

**Options**

| Option       | Short | Description                                                                 |
| ------------ | ----- | --------------------------------------------------------------------------- |
| `--template` | `-t`  | Override template path (normally read from `.copier-answers.yml`)           |
| `--vcs-ref`  | `-r`  | Git ref/tag to update to (defaults to latest)                               |
| `--answers`  | `-a`  | Path to `.copier-answers.yml` (defaults to project_dir/.copier-answers.yml) |
| `--force`    | `-f`  | Compatibility flag. Update already uses saved answers and defaults.       |
| `--plan`     |       | Show an update plan and blockers without writing files                      |
| `--dry-run`  |       | Show what would be updated without making changes                           |
| `--repair`   |       | Repair Copier metadata in the answers file instead of running update        |
| `--commit`   |       | Commit value to write when using `--repair`                                 |
| `--conflict` |       | Conflict resolution: `inline` or `rej` (default: inline)                    |
| `--skip-extensions` | | Omit extension follow-up from the base update plan                        |
| `--trust`           | | Allow custom template extensions and migrations                          |

**Examples**

```bash
repoman update ./my-project
repoman update ./my-project --plan
repoman update /path/to/my-project --vcs-ref v1.0 --dry-run
repoman update ./my-project --repair --commit v1.2.3
```

### config

Manage repoman and template configuration (e.g. generate an answers file for non-interactive create).

```bash
repoman config [COMMAND] [OPTIONS]
```

**Subcommands**

| Subcommand   | Description                                                |
| ------------ | ---------------------------------------------------------- |
| `init`       | Generate a template answers file for use with `repoman create --answers` |
| `path`       | Show the path where repoman loads/writes config            |
| `validate`   | Validate an answers file against the template schema       |
| `show`       | Print the bundled template answers or a single key         |
| `list-keys`  | List prompt keys expected by the template (from copier.yml) |

#### config init

Generate a template `.copier-answers.yml` (or custom path) that you can edit and pass to `repoman create --answers`.

```bash
repoman config init [OPTIONS]
```

**Options**

| Option       | Short | Description                                                                            |
| ------------ | ----- | -------------------------------------------------------------------------------------- |
| `--output`   | `-o`  | Output path for the answers file (default: `.copier-answers.yml` in current directory) |
| `--template` | `-t`  | Path to a custom template file (default: use bundled template)                         |
| `--force`    | `-f`  | Overwrite existing file                                                                |

**Examples**

```bash
repoman config init
repoman config init --output path/to/.copier-answers.yml
repoman config init -o my-answers.yml --force
```

#### config path

Print the path where repoman loads or writes its JSON config (respects `REPOMAN_CONFIG_PATH` and `--config`).

```bash
repoman config path [OPTIONS]
```

**Options**

| Option    | Short | Description                                                        |
| --------- | ----- | ------------------------------------------------------------------ |
| `--config`| `-c`  | Override config path (default: REPOMAN_CONFIG_PATH or OS default)  |

**Examples**

```bash
repoman config path
repoman config path --config /custom/path/config.json
```

#### config validate

Validate an answers file against the template schema (checks required keys and types).

```bash
repoman config validate [OPTIONS]
```

**Options**

| Option     | Short | Description                                              |
| ---------- | ----- | -------------------------------------------------------- |
| `--answers`| `-a`  | Path to the answers file (default: `.copier-answers.yml`) |
| `--strict` |       | Fail on extra keys not in schema                          |
| `--quiet`  | `-q`  | Only exit with code; no success message                  |

**Examples**

```bash
repoman config validate
repoman config validate --answers path/to/.copier-answers.yml --strict
```

#### config show

Print the bundled template answers to stdout, or a single key's value. Optionally write to a file.

```bash
repoman config show [OPTIONS]
```

**Options**

| Option    | Short | Description                                    |
| --------- | ----- | ---------------------------------------------- |
| `--key`   | `-k`  | Show only this key's value                     |
| `--output`| `-o`  | Write output to this path instead of stdout    |
| `--force` | `-f`  | Overwrite existing file when using `--output`  |

**Examples**

```bash
repoman config show
repoman config show --key project_name
repoman config show --output my-template.yml
```

#### config list-keys

List prompt keys the template expects (from copier.yml). Excludes copier meta keys.

```bash
repoman config list-keys [OPTIONS]
```

**Options**

| Option          | Short | Description                          |
| --------------- | ----- | ------------------------------------ |
| `--format`      | `-f`  | Output format: `table` (default) or `json` |
| `--include-meta`|       | Include type, default, and when for each key |

**Examples**

```bash
repoman config list-keys
repoman config list-keys --format json
repoman config list-keys --include-meta
```

### hotspots

Find code hotspots that may need refactoring by analyzing git history. Uses commits count, code churn, and contributor count to identify files with high change activity.

```bash
repoman hotspots [OPTIONS]
```

**Options**

| Option       | Short | Description                                                         |
| ------------ | ----- | ------------------------------------------------------------------- |
| `--path`     | `-p`  | Path to the git repository (default: current directory)              |
| `--limit`    | `-n`  | Maximum number of files to show (default: 20)                        |
| `--since`    |       | Start date (YYYY-MM-DD) for commit range                            |
| `--to`       |       | End date (YYYY-MM-DD) for commit range                               |
| `--extensions` | `-e` | Comma-separated file extensions to include (e.g. `.py,.ts`)         |
| `--format`   | `-f`  | Output format: `table` (default), `json`, or `html`                  |
| `--output`   | `-o`  | Output directory for html report (default: `hotspot_report`)         |
| `--no-header`|       | Hide column headers (for piping)                                    |

**Examples**

```bash
repoman hotspots
repoman hotspots --path /path/to/repo --limit 10
repoman hotspots --format html -o hotspot_report
repoman hotspots --since 2024-01-01 --extensions .py,.ts --format json
repoman hotspots -n 5 -f json
```

### compliance

Analyze a git repository against built-in readiness profiles. v0 supports:

- `soc2-software` — software-only SOC 2 style engineering controls, including repository governance,
  workflow security, supply-chain, release integrity, and manual evidence requirements
- `oss-best-practices` — OSS badge-style repo best practices inspired by OpenSSF criteria

This feature is a readiness/evidence collection tool, not a certification claim or audit opinion.
Profiles use badge-style tiers. Controls that cannot be verified from repository contents or read-only
GitHub/GitLab provider checks stay `unknown` until `compliance.yml` records evidence, ownership, review dates,
a justified waiver, or a justified `not_applicable` status.

```bash
repoman compliance [COMMAND] [OPTIONS]
```

**Subcommands**

| Subcommand | Description |
| ---------- | ----------- |
| `check`    | Evaluate a repository and emit terminal or report output |
| `report`   | Generate a SOC 2 repository audit evidence report |
| `init`     | Generate a starter `compliance.yml` for manual and hybrid evidence |

#### compliance check

```bash
repoman compliance check [OPTIONS]
```

**Options**

| Option              | Short | Description |
| ------------------- | ----- | ----------- |
| `--path`            | `-p`  | Path to the git repository (default: current directory) |
| `--profile`         |       | Profile id to run; repeat for multiple profiles |
| `--format`          | `-f`  | Output format: `table` (default), `json`, `markdown`, or `html` |
| `--output`          | `-o`  | Output file or directory for non-table formats |
| `--compliance-file` |       | Override path to `compliance.yml` |
| `--tier-target`     |       | Optional target tier: `bronze`, `silver`, or `gold` |
| `--fail-on`         |       | Gate mode: `unmet`, `unknown`, or `tier` (default: `tier`) |
| `--strict`          |       | Treat `unknown` controls as failures even without a requested tier |
| `--provider-evidence` / `--no-provider-evidence` | | Collect read-only GitHub/GitLab provider evidence when available |
| `--provider-timeout`|       | Timeout in seconds for provider CLI calls |
| `--no-header`       |       | Hide terminal table headers |

**Examples**

```bash
repoman compliance check
repoman compliance check --profile soc2-software --tier-target bronze
repoman compliance check --profile oss-best-practices --format json
repoman compliance check --format markdown --output compliance.md
repoman compliance check --format html --output compliance_report
```

**Exit codes**

| Code | Meaning |
| ---- | ------- |
| `0`  | Requested gate passed |
| `1`  | Requested gate or tier target failed |
| `2`  | Invalid config, unsupported repo state, or analysis error |

#### compliance report

```bash
repoman compliance report [OPTIONS]
```

Generates a SOC 2 repository audit evidence report. The report lists `unmet` and `unknown` controls in the
manual completion section.

**Options**

| Option              | Short | Description |
| ------------------- | ----- | ----------- |
| `--path`            | `-p`  | Path to the git repository (default: current directory) |
| `--profile`         |       | Profile id to include; defaults to `soc2-software` |
| `--format`          | `-f`  | Output format: `markdown` (default), `json`, or `html` |
| `--output`          | `-o`  | Output file or directory |
| `--compliance-file` |       | Override path to `compliance.yml` |
| `--tier-target`     |       | Optional target tier: `bronze`, `silver`, or `gold` |
| `--provider-evidence` / `--no-provider-evidence` | | Collect read-only GitHub/GitLab provider evidence when available |
| `--provider-timeout`|       | Timeout in seconds for provider CLI calls |

**Examples**

```bash
repoman compliance report --output soc2-evidence.md
repoman compliance report --format html --output soc2_evidence_report
repoman compliance report --no-provider-evidence --format json
```

**Exit codes**

| Code | Meaning |
| ---- | ------- |
| `0`  | Report generated, including when a requested tier is unmet |
| `2`  | Invalid options, unsupported repository state, or analysis error |

#### compliance init

```bash
repoman compliance init [OPTIONS]
```

**Options**

| Option     | Short | Description |
| ---------- | ----- | ----------- |
| `--path`   | `-p`  | Repository path where the starter file should be written |
| `--profile`|       | Profile id to include; repeat for multiple profiles |
| `--output` | `-o`  | Destination path (default: `compliance.yml`) |
| `--force`  | `-f`  | Overwrite an existing file |

**Examples**

```bash
repoman compliance init
repoman compliance init --profile soc2-software
repoman compliance init --path /path/to/repo --output compliance.yml --force
```

The starter file includes a `report:` metadata block and all selected controls. Detector-backed controls can be
manually marked `met` when valid evidence is provided, which covers cases where local/provider automation cannot
verify a valid repository setting.

### generator add

Add a new CLI command to a repoman-generated project. Generates a command module and a test file, and stores extension instance metadata for future sync/update.

```bash
repoman generator add COMMAND_NAME [OPTIONS]
```

**Arguments**

| Argument       | Required | Description                                             |
| -------------- | -------- | ------------------------------------------------------- |
| `COMMAND_NAME` | Yes      | Name of the command to create (valid Python identifier) |

**Options**

| Option          | Short | Description                                       |
| --------------- | ----- | ------------------------------------------------- |
| `--project-dir` | `-d`  | Project directory (defaults to current directory) |
| `--answers`     | `-a`  | Path to `.copier-answers.yml` file                |
| `--force`       | `-f`  | Overwrite existing files                          |
| `--dry-run`     |       | Show what would be created without creating       |

**Examples**

```bash
cd my-repoman-project
repoman generator add mycommand
repoman generator add mycommand --project-dir /path/to/project --dry-run
```

### extensions sync

Sync Copier-managed extension instances in a repoman-generated project.

```bash
repoman extensions sync PROJECT_DIR [OPTIONS]
```

**Options**

| Option       | Short | Description                               |
| ------------ | ----- | ----------------------------------------- |
| `--type`     |       | Sync only a specific extension type       |
| `--name`     |       | Sync only a specific extension name       |
| `--force`    | `-f`  | Compatibility flag. Sync already uses saved answers and defaults. |
| `--dry-run`  |       | Show what would be synced                 |
| `--conflict` |       | Conflict resolution: `inline` or `rej`    |
| `--vcs-ref`  |       | Git ref or tag to sync to |
| `--trust`    |       | Allow custom template extensions and migrations |

**Examples**

```bash
repoman extensions sync ./my-project
repoman extensions sync --type command --name report --dry-run ./my-project
```

## Getting help

```bash
repoman --help
repoman create --help
repoman update --help
repoman config --help
repoman config init --help
repoman config path --help
repoman config validate --help
repoman config show --help
repoman config list-keys --help
repoman hotspots --help
repoman compliance --help
repoman compliance check --help
repoman compliance init --help
repoman generator add --help
repoman extensions sync --help
```
