"""Position-service registry: parser and dispatch share one table."""

from __future__ import annotations

import argparse

from manifestline.cli import build_parser
from manifestline.cli_services import POSITION_SERVICES


def _service_commands() -> set[str]:
    parser = build_parser()
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            sub = action.choices["service"]
            for inner in sub._actions:
                if isinstance(inner, argparse._SubParsersAction):
                    return set(inner.choices)
    raise AssertionError("service parser not found")


def test_position_services_registered_in_parser() -> None:
    assert set(POSITION_SERVICES) <= _service_commands()
    assert len(POSITION_SERVICES) == 162


def test_position_service_functions_exist() -> None:
    for name, module in POSITION_SERVICES.items():
        func = getattr(module, name.replace("-", "_"), None)
        assert callable(func), name
