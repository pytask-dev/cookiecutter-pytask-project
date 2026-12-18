import os
import shutil
import subprocess
import sys
import tomllib

import pytest

_PYTHON_VERSION = ".".join(map(str, sys.version_info[:2]))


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
