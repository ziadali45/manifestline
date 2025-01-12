"""Analytics CLI registry: parser choices and dispatch share one table."""

from __future__ import annotations

import argparse

from manifestline.cli import ANALYTICS, build_parser


def _analytics_choices() -> list[str]:
    parser = build_parser()
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            sub = action.choices["analytics"]
            for inner in sub._actions:
                if inner.dest == "name":
                    return list(inner.choices or [])
    raise AssertionError("analytics parser not found")


def test_analytics_choices_match_dispatch() -> None:
    assert _analytics_choices() == sorted(ANALYTICS)
    assert len(ANALYTICS) == 97


def test_marine_analytics_reachable() -> None:
    for name in (
        "inland-waterway-health",
        "marine-salvage-health",
        "offshore-supply-health",
        "defence-freight-health",
    ):
        assert name in _analytics_choices()


def test_every_analytics_command_runs_on_empty_db(engine) -> None:
    from datetime import date

    from conftest import ACTOR
    from manifestline.cli import dispatch

    for name in sorted(ANALYTICS):
        args = argparse.Namespace(command="analytics", name=name, today="2027-01-15", json=True)
        assert dispatch(args, engine) == 0, name
    assert date(2027, 1, 15).isoformat() == "2027-01-15"
    assert ACTOR
