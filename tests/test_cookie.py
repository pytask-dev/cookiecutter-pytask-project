import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

_PYTHON_VERSION = ".".join(map(str, sys.version_info[:2]))
_ROOT = Path(__file__).resolve().parents[1]
_HOOK_REPO_RE = re.compile(r"^\s*-\s+repo:\s+(\S+)")
_HOOK_REV_RE = re.compile(r"^\s*rev:\s+(\S+)")


def _pre_commit_revs(path):
    revs = {}
    repo = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if match := _HOOK_REPO_RE.match(line):
            repo = match.group(1)
        elif (match := _HOOK_REV_RE.match(line)) and repo not in (
            None,
            "local",
            "meta",
        ):
            revs[repo] = match.group(1)
    return revs


def test_template_pre_commit_hooks_match_root():
    root_revs = _pre_commit_revs(_ROOT / ".pre-commit-config.yaml")
    template_revs = _pre_commit_revs(
        _ROOT / "{{cookiecutter.project_slug}}" / ".pre-commit-config.yaml"
    )
    shared = root_revs.keys() & template_revs.keys()
    assert shared
    mismatches = {
        repo: (root_revs[repo], template_revs[repo])
        for repo in shared
        if root_revs[repo] != template_revs[repo]
    }
    assert mismatches == {}


def _find_executable(name: str) -> str:
    executable = shutil.which(name)
    if executable is None:  # pragma: no cover
        msg = f"Could not find {name!r} on PATH."
        raise RuntimeError(msg)
    return executable


@pytest.mark.parametrize(
    ("context", "expected"),
    [({}, "3.15.*"), ({"python_version": "3.12"}, "3.12.*")],
)
def test_bake_project(cookies, context, expected):
    result = cookies.bake(extra_context={"project_slug": "helloworld", **context})

    assert result.exit_code == 0
    assert result.exception is None
    assert result.project_path.name == "helloworld"
    assert result.project_path.is_dir()

    manifest = tomllib.loads((result.project_path / "pyproject.toml").read_text())
    assert manifest["tool"]["pixi"]["dependencies"]["python"] == expected


def test_remove_readthedocs(cookies):
    result = cookies.bake(
        extra_context={
            "add_readthedocs": "no",
            "python_version": ".".join(map(str, sys.version_info[:2])),
        },
    )

    rtd_config = result.project_path.joinpath(".readthedocs.yaml")
    readme = result.project_path.joinpath("README.md").read_text()

    assert result.exit_code == 0
    assert result.exception is None

    assert not rtd_config.exists()
    assert "readthedocs" not in readme


def test_remove_github_actions(cookies):
    result = cookies.bake(
        extra_context={"add_github_actions": "no", "python_version": _PYTHON_VERSION},
    )

    ga_config = result.project_path.joinpath(".github", "workflows", "main.yml")
    readme = result.project_path.joinpath("README.md").read_text()

    assert result.exit_code == 0
    assert result.exception is None

    assert not ga_config.exists()
    assert "github/workflow/status" not in readme


def test_remove_license(cookies):
    result = cookies.bake(
        extra_context={
            "open_source_license": "Not open source",
            "python_version": _PYTHON_VERSION,
        },
    )

    license_ = result.project_path.joinpath("LICENSE")

    assert result.exit_code == 0
    assert result.exception is None

    assert not license_.exists()


@pytest.mark.skipif(os.environ.get("CI") is None, reason="Run only in CI.")
def test_check_pixi_and_run_all_checks(cookies):
    """Test pixi and pre-commit passes."""
    git = _find_executable("git")
    pixi = _find_executable("pixi")

    result = cookies.bake(
        extra_context={"make_initial_commit": "yes", "python_version": _PYTHON_VERSION},
    )

    assert result.exit_code == 0
    assert result.exception is None

    # Run tests.
    subprocess.run((pixi, "run", "test"), cwd=result.project_path, check=True)

    # Lint and build the documentation once in the default Linux environment.
    if sys.platform != "linux" or _PYTHON_VERSION != "3.15":
        return

    # Switch branch before pre-commit because otherwise failure because on main
    # branch.
    subprocess.run(
        (git, "checkout", "-b", "test"),
        cwd=result.project_path,
        check=True,
    )

    # Install prek.
    subprocess.run(
        (pixi, "global", "install", "prek"),
        cwd=result.project_path,
        check=True,
    )
    # Check linting, but not on the first try since formatters fix stuff.
    subprocess.run(
        (pixi, "run", "prek", "run", "--all-files"),
        cwd=result.project_path,
        check=False,
    )
    subprocess.run(
        (pixi, "run", "prek", "run", "--all-files"),
        cwd=result.project_path,
        check=True,
    )

    # Test building documentation
    subprocess.run((pixi, "run", "docs"), cwd=result.project_path, check=True)
