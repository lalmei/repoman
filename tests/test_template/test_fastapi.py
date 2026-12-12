"""Startup smoke tests for generated FastAPI projects."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from copier import run_copy

from repoman.copier import build_copier_options, build_preset_data


@pytest.mark.parametrize("include_health_endpoints", [True, False], ids=["health-enabled", "health-disabled"])
def test_generated_fastapi_starts(tmp_path: Path, *, include_health_endpoints: bool) -> None:
    """Run the generated FastAPI tests for each health endpoint setting."""
    project_name = "test-project"
    template = Path(__file__).resolve().parents[2] / "src" / "repoman"
    answers = build_preset_data("fastapi", project_name)
    answers.update(
        include_health_endpoints=include_health_endpoints,
        fastapi_api_prefix="/generated",
        tracing_enabled=include_health_endpoints,
    )
    options = build_copier_options(project_name, tmp_path, template, answers, trusted=True)
    run_copy(**options, quiet=True, skip_tasks=True)

    uv = shutil.which("uv")
    assert uv is not None, "uv is required to test generated projects"
    result = subprocess.run(  # noqa: S603 - Fixed arguments in a generated test project
        [
            uv,
            "run",
            "--python",
            sys.executable,
            "--no-default-groups",
            "--group",
            "ci",
            "pytest",
            "-c=config/pytest.ini",
            "--no-cov",
            "tests/test_app",
            "tests/test_package_import.py",
        ],
        cwd=tmp_path / project_name,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    assert result.returncode == 0, f"{result.stdout}\n{result.stderr}"


@pytest.mark.parametrize(
    ("provider", "workflow"),
    [
        ("github", ".github/workflows/ci.yml"),
        ("gitlab", ".gitlab-ci.yml"),
        ("azure", ".azuredevops/stages/ci.yml"),
    ],
)
@pytest.mark.parametrize("enabled", [False, True])
def test_postgres_ci(tmp_path: Path, provider: str, workflow: str, *, enabled: bool) -> None:
    """Render the database test, driver, and CI service together for each provider."""
    name = "postgres-example"
    data = build_preset_data("fastapi", name)
    data.update(postgres_enabled=enabled, repository_provider=provider)
    template = Path(__file__).resolve().parents[2] / "src" / "repoman"
    run_copy(**build_copier_options(name, tmp_path, template, data, trusted=True), quiet=True, skip_tasks=True)
    project = tmp_path / name
    assert (project / "tests/test_app/test_postgres.py").exists() is enabled
    assert (project / "src/postgres_example/database.py").exists() is enabled
    assert ("psycopg[binary]" in (project / "pyproject.toml").read_text()) is enabled
    text = (project / workflow).read_text()
    assert yaml.safe_load(text)
    if provider == "azure":
        assert ("- template: postgres.yml" in text) is enabled
        step = project / ".azuredevops/stages/postgres.yml"
        assert step.exists() is enabled
        text = step.read_text() if enabled else text
    assert ("postgres:18-alpine" in text) is enabled
    assert ("TEST_DATABASE_URL" in text) is enabled
