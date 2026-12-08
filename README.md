# Yapping

Yet another python packaging manager.

But it is basically a thin wrapper around
[`pip-tools`](https://github.com/jazzband/pip-tools) which also adds and
removes dependencies from pyproject's `dependency` list.

## Installation:

```
pip install yapping
```

## Usage:

Using `yap` is very easy:

```console
$ yap --help
usage: python -m yapping [-h] [-v] {add,rm,compile,upgrade,version,init} ...

options:
  -h, --help            show this help message and exit
  -v, --version         Print version of the tool.

command:
  {add,rm,compile,upgrade,version,init}
    add                 Add a new dependency
    rm                  Remove an existing dependency
    compile             compile dependencies with pip-tools' `pip-compile`
    upgrade             compile dependencies with pip-tools' `pip-compile`
    version             Updatea project version in pyproject.toml
    init                Create a pyproject.toml from a template.
```

You can also call the module directly, like:

```console
python -m yapping <...>
```

## Why you should use `yap`?

You should not. This is my personal pet project.
But, the good thing about it is that it does not lock you into it besides using
`pip-tools` for compiling the dependencies.

## Development

### Virtual Environment

Create a virtual Environment

```
virtualenv .venv -p pytthon 3.14
source .venv/bin/activate
python -m pip install -r testing/requirements-test.txt
```

### Tests

Using pytest for Tests

```
python -m pytest
```

### Formatting and Linting

Using pre-commit for linting and formatting

```
pre-commit install
pre-commit run --all-files
```

## Changelog

## v1.7.0

`yapp add <dependency> --extra` does not fail if the dependency group does not exist.

## v1.6.0

`yap init` works as expected, now.

## v1.5.0

Sort dependencies case-insensitively.

## v1.4.0

Add `--compile`, `--compile-test` flags to `add`, and `rm` commands.

## v1.3.0

Add `upgrade` command to upgrade dependencies.

## v1.2.0

Add support for python 3.11, 3.12 and 3.13.

## v1.1.0

Fix the CLI passing parameters to the commands.

## v1.0.0

Add support for adding or removing multiple packages at once.

## v0.6.0

Add `init` command to create scaffolding `pyproject.toml` file.

## v0.5.0

Add support for `optional-dependencies`.

## v0.4.0

Fixed an issue when running `yap` through `pipx` in which the `pip-compile` binary was not found.

## v0.3.0

Add the new `version` command to manage versions in `pyproject.toml`.

## v0.2.0

Add `--version` flag to check the version of the tool.

## v0.1.0

First release of the project. `add`, `rm`, `compile` commands.
