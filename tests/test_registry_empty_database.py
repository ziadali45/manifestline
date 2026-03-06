"""Every registered report, check and health analytic answers empty."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR
from manifestline import checks, reports
from manifestline.cli import ANALYTICS
from manifestline.engine import Engine

TODAY = date(2030, 1, 15)


def test_all_reports_answer_on_empty_database(engine: Engine) -> None:
    assert len(reports.REGISTRY) == 797
    for name in sorted(reports.REGISTRY):
        payload = reports.run_report(engine, ACTOR, name)
        assert isinstance(payload, dict), name
        assert payload, name


def test_all_checks_clean_on_empty_database(engine: Engine) -> None:
    assert len(checks.REGISTRY) == 178
    for name in sorted(checks.REGISTRY):
        assert checks.run_check(engine, ACTOR, name, today=TODAY) == [], name


def test_all_health_analytics_answer_on_empty_database(engine: Engine) -> None:
    assert len(ANALYTICS) == 132
    for name in sorted(ANALYTICS):
        payload = ANALYTICS[name](engine, ACTOR)
        assert isinstance(payload, dict), name
        assert payload, name
