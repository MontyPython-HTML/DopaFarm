import subprocess
import sys


def _run(*cmd: str) -> None:
	code = subprocess.call(cmd)
	if code:
		raise SystemExit(code)


def fmt() -> None:
	_run("ruff", "format", *sys.argv[1:], ".")


def lint() -> None:
	_run("ruff", "check", *sys.argv[1:], ".")


def fix() -> None:
	_run("ruff", "check", "--fix", ".")
	_run("ruff", "format", ".")


def check() -> None:
	_run("ruff", "format", "--check", ".")
	_run("ruff", "check", ".")
