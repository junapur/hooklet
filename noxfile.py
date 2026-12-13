import nox
import nox_uv

nox.options.default_venv_backend = "uv"
nox.options.reuse_venv = "yes"
nox.options.sessions = ["lint", "type_check", "test"]
nox.options.error_on_external_run = True


PYPROJECT = nox.project.load_toml("pyproject.toml")
PYTHON_VERSIONS = nox.project.python_versions(PYPROJECT)


@nox_uv.session(uv_only_groups=["lint"])
def tidy(session: nox.Session) -> None:
    session.run("ruff", "check", "--fix")
    session.run("ruff", "format")


@nox_uv.session(uv_only_groups=["lint"])
def lint(session: nox.Session) -> None:
    session.run("ruff", "check", "--no-fix")
    session.run("ruff", "format", "--check")


@nox_uv.session(uv_groups=["type_check", "nox", "test"])
def type_check(session: nox.Session) -> None:
    session.run("ty", "check")


@nox_uv.session(uv_groups=["test"], reuse_venv=True, python=PYTHON_VERSIONS)
def test(session: nox.Session) -> None:
    session.run(
        "pytest",
        "--cov",
        "--cov-report=term",
        "--cov-report=html",
        *session.posargs,
    )
