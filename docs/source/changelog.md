# Changes

This is a record of all past cookiecutter-pytask-project releases and what went into
them in reverse chronological order.

## Unreleased

- [#138](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/138) raises the
    minimum supported pytask version to 0.7.0.
- [#125](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/125) requires
    Python 3.11 or newer for the template and generated projects.
- [#70](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/70) drops support
    for Python 3.9 and adds support for Python 3.14.
- [#71](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/71) switches
    typing from mypy to ty.
- [#72](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/72) updates the
    pre-commit hooks.
- [#73](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/73) removes tox
    in favor of uv + just.

## 1.8.0 - 2024-12-24

- [#52](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/52) updates the
    template in many different ways. Better pre-commit hooks, better integration with
    pixi, mypy is not optional anymore, etc..

## 1.7.0 - 2024-05-03

- [#39](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/39) updates the
    pre-commit hooks.
- [#41](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/41) updates the
    infrastructure.

## 1.6.0 - 2023-11-23

- [#35](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/35) modernizes
    the template.

## 1.5.0 - 2023-02-04

- [#33](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/33) fixes some
    small things. (Thanks to @hmgaudecker!)
- [#34](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/34) adds
    dependabot to update Github Actions.

## 1.4.0 - 2023-01-01

- [#29](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/29) adds ruff and
    refurb to pre-commits and fixes CI banner.

## 1.3.0 - 2022-11-20

- [#22](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/22) removes
    sphinx-click and renames docs environment to `docs_environment.yml`.
- [#25](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/25) adds
    docsformatter.
- [#26](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/26) uses a better
    approach to set the initial branch.
- [#27](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/27) adds support
    for Python 3.11.
- [#28](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/28) does some
    cleaning and deprecates support for Python 3.7. Thanks
    [@timmens](https://github.com/timmens)!

## 1.2.1 - 2022-05-13

- [#20](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/20) fixes some
    small rendering issues.

## 1.2.0 - 2022-04-14

- [#7](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/7) skips
    concurrent CI builds.
- [#8](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/8) harmonizes
    cookiecutter-pytask-project with econ-project-templates.
- [#9](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/9) deprecates
    Python 3.6, add support for Python 3.10 and add mypy optionally.
- [#12](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/12) removes
    `LICENSE` from `MANIFEST.in` if no license is selected.
- [#13](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/13) adds a
    `.gitignore`.
- [#14](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/14) adds a
    `CITATION`.
- [#15](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/15) cancels
    concurrent CI jobs.
- [#18](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/18) fixes
    [#17](https://github.com/pytask-dev/cookiecutter-pytask-project/issues/17) and moves
    rst to markdown.

## 1.1.0 - 2022-01-16

- [#4](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/4) renames the
    cookiecutter from cookiecutter-pytask to cookiecutter-pytask-project to avoid
    confusion with the cookiecutter for plugins. And remove unnecessary packaging stuff.

## 1.0.0 - 2022-01-05

- [#1](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/1) creates first
    release of a minimal cookiecutter template for a pytask project.
- [#2](https://github.com/pytask-dev/cookiecutter-pytask-project/pull/2) adds more
    tests.
