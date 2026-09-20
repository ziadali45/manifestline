"""Execute every guide command block against a fresh database."""

import pathlib
import re
import shlex
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _guide_commands() -> list[list[str]]:
    text = (ROOT / "docs/guide.md").read_text(encoding="utf-8")
    commands: list[list[str]] = []
    for block in re.findall(r"```bash\n(.*?)```", text, flags=re.S):
        joined = re.sub(r"\\\n\s*", " ", block)
        for line in joined.splitlines():
            line = line.strip()
            if line.startswith("manifestline "):
                commands.append(shlex.split(line)[1:])
    return commands


def test_guide_commands_all_succeed(tmp_path: pathlib.Path) -> None:
    commands = _guide_commands()
    assert len(commands) >= 30
    for args in commands:
        result = subprocess.run(
            [sys.executable, "-m", "manifestline.cli", *args],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            check=False,
            env={
                "PATH": "/usr/bin:/bin",
                "PYTHONPATH": str(ROOT / "src"),
                "MANIFESTLINE_ACTOR": "guide-operator",
            },
        )
        assert result.returncode == 0, (
            f"guide command failed: manifestline {' '.join(args)}\n"
            f"stdout: {result.stdout}\nstderr: {result.stderr}"
        )


def test_command_reference_matches_parser() -> None:
    text = (ROOT / "docs/command-reference.md").read_text(encoding="utf-8")
    for command in (
        "entity",
        "report",
        "check",
        "calc",
        "service",
        "diary",
        "export",
        "import",
        "backup",
        "portal",
        "audit",
        "health",
        "metrics",
        "catalog",
    ):
        assert command in text, command


def test_command_reference_matches_parser_help() -> None:
    import argparse

    from manifestline.cli import build_parser

    text = (ROOT / "docs/command-reference.md").read_text(encoding="utf-8")
    parser = build_parser()
    assert parser.format_help().rstrip() in text
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            for name, sub in sorted(action.choices.items()):
                assert f"## {name}" in text
                assert sub.format_help().rstrip() in text, name
