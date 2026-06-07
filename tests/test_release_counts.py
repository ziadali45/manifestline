"""Release counts in the README match the live registries."""

from __future__ import annotations

import pathlib
import re

from manifestline import calculators, catalog, checks, reports
from manifestline.cli import ANALYTICS
from manifestline.cli_services import POSITION_SERVICES

README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
GUIDE = pathlib.Path(__file__).resolve().parent.parent / "docs" / "guide.md"


def test_readme_record_types_and_areas() -> None:
    text = README.read_text(encoding="utf-8")
    match = re.search(r"(\d+) declared record types across (\d+) areas", text)
    assert match is not None
    assert int(match.group(1)) == len(catalog.ENTITIES) == 1768
    assert int(match.group(2)) == 221


def test_readme_reports_checks_calculators() -> None:
    text = README.read_text(encoding="utf-8")
    assert f"{len(reports.REGISTRY)} reports" in text
    assert f"{len(checks.REGISTRY)}\n  reconciliation checks" in text
    assert f"{len(calculators.REGISTRY)} freight calculators" in text


def test_guide_sections_and_registries() -> None:
    sections = re.findall(r"^## \d+\.", GUIDE.read_text(encoding="utf-8"), re.M)
    assert len(sections) == 214
    assert len(ANALYTICS) == 149
    assert len(POSITION_SERVICES) == 152
