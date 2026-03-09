"""One version source of truth across package and project metadata."""

from __future__ import annotations

import pathlib
import re

import manifestline

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_package_version_matches_pyproject() -> None:
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"', text, re.M)
    assert match is not None
    assert manifestline.__version__ == match.group(1) == "0.9.0"


def test_changelog_has_unreleased_section() -> None:
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert text.startswith("# Changelog\n\n## Unreleased\n")
    assert "1,632 record types across 204 areas" in text
