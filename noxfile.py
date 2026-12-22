"""Nox configuration for cetk."""

import os

import nox

nox.options.default_venv_backend = "none"
nox.options.sessions = ["django", "migrations", "test", "test-lowest"]

PYTHON_LOWEST_VERSION = "3.12"


def uv_run(session, *args, env=None, lowest=False):
    """Run a command via uv.

    The project Python version comes from .python-version. Current sessions use
    the committed uv.lock. Lowest sessions resolve lowest-direct in an isolated
    environment with PYTHON_LOWEST_VERSION so uv.lock is never modified.
    """
    run_env = dict(os.environ)
    if env:
        run_env.update(env)

    cmd = ["uv", "run"]
    if lowest:
        cmd.extend(
            [
                "--isolated",
                "--resolution",
                "lowest-direct",
                "--python",
                PYTHON_LOWEST_VERSION,
            ]
        )
    else:
        cmd.append("--frozen")
    cmd.extend(args)
    session.run(*cmd, external=True, env=run_env)


@nox.session
def lock(session):
    """Regenerate uv.lock."""
    session.run("uv", "lock", external=True)


@nox.session
def django(session):
    """Run Django's system checks."""
    uv_run(
        session,
        "python",
        "manage.py",
        "check",
        "--fail-level=WARNING",
        *session.posargs,
    )


@nox.session
def migrations(session):
    """Check that the database migrations are up-to-date."""
    args = session.posargs or ["--check"]
    uv_run(session, "python", "manage.py", "makemigrations", "--skip-checks", *args)


@nox.session
def test(session):
    """Run the unit and regression tests."""
    uv_run(session, "pytest", *session.posargs)


@nox.session(name="test-lowest")
def test_lowest(session):
    """Run the unit and regression tests with the lowest allowed versions."""
    uv_run(
        session,
        "pytest",
        "-Wdefault",
        "-Wignore::DeprecationWarning",
        "-Wignore::FutureWarning",
        "-Wignore::PendingDeprecationWarning",
        "-Wignore:numpy.ndarray size changed:RuntimeWarning",
        *session.posargs,
        lowest=True,
    )
