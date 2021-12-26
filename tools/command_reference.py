"""Generate docs/command-reference.md from the CLI parser."""

from __future__ import annotations

import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))

from manifestline.cli import build_parser


def render() -> str:
    parser = build_parser()
    lines = [
        "# Command reference",
        "",
        "Generated from the CLI parser by `tools/command_reference.py`.",
        "",
        "```text",
        parser.format_help().rstrip(),
        "```",
        "",
    ]
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            for name, sub in sorted(action.choices.items()):
                lines.append(f"## {name}")
                lines.append("")
                lines.append("```text")
                lines.append(sub.format_help().rstrip())
                lines.append("```")
                lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    target = pathlib.Path(__file__).resolve().parent.parent / "docs/command-reference.md"
    target.write_text(render(), encoding="utf-8")
    print(f"wrote {target}")
