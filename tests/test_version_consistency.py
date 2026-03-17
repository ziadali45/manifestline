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


def test_lockfile_package_version_matches() -> None:
    text = (ROOT / "uv.lock").read_text(encoding="utf-8")
    match = re.search(r'name = "manifestline"\nversion = "([^"]+)"', text)
    assert match is not None
    assert match.group(1) == manifestline.__version__


def test_readme_scope_guard() -> None:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "freight forwarding only" in text
    assert "not a public-transit planner" in text
    assert "not inventory or warehousing software" in text
    assert "not a marina system" in text
