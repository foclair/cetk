# Contributing

- [Development setup](#development-setup)
- [Dependency management](#dependency-management)
- [Testing](#testing)

## Development setup

Install [uv](https://docs.astral.sh/uv/), then clone and set up the project:

```console
$ git clone https://git.smhi.se/foclair/cetk.git
$ cd cetk
$ uv sync
$ uv run pre-commit install
```

To run pre-commit on all files:

```console
$ uv run pre-commit run --all-files
```

## Dependency management

Dependencies are declared in `pyproject.toml`. The current/latest compatible resolution is committed as `uv.lock`.

The project pins Python 3.13 in `.python-version` (uv downloads it if needed). Current sessions use that Python and the committed `uv.lock`. Lowest allowed versions are not locked: the `test-lowest` nox session resolves them at test time with Python 3.12 via `uv run --isolated --resolution lowest-direct`, which leaves `uv.lock` untouched.

Regenerate `uv.lock` after changing dependencies:

```console
$ uv run nox -s lock
```

## Testing

Run the current dependency test suite through nox:

```console
$ uv run nox -s test
```

Run the lowest-dependency test suite (Python 3.12, isolated environment; `uv.lock` is not touched):

```console
$ uv run nox -s test-lowest
```
