# Emission ToolKit cetk

Emission toolkit for command line to import, validate, edit and analyse emissions.
Used in QGIS Plugin Eclair. This package is maintained by [Eef van Dongen][] at SMHI.

[Eef van Dongen]: mailto:eef.vandongen@smhi.se

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency and environment management.

```
uv sync
```

Check that installation was successful and receive information on how to use the toolkit:
```
uv run cetk -h
```

Before using the toolkit, initialize the template database by:
```
uv run cetkmanage migrate
```

If you did not change the default path, this should create
`~/.config/eclair/eclair.gpkg`

New databases can now be created by copying the template database. This is easiest done using the cetk command:
```
uv run cetk create /home/myuser/mydatabase.gpkg
```

To use a specific database, set environment variable "CETK_DATABASE_PATH".
```
export CETK_DATABASE_PATH="/home/myuser/mydatabase.gpkg"
```

For more verbose logging, set environment variable `CETK_DEBUG=1`:
```
export CETK_DEBUG=1
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, testing, and dependency management.
