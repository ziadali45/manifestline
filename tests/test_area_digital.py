"""Outcome tests for the digital catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_edi_message_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "edi_message")


def test_edi_message_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "edi_message")


def test_integration_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "integration")


def test_integration_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "integration")


def test_data_feed_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "data_feed")


def test_data_feed_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "data_feed")


def test_mapping_rule_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "mapping_rule")


def test_mapping_rule_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "mapping_rule")


def test_sync_run_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "sync_run")


def test_sync_run_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "sync_run")


def test_api_client_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "api_client")


def test_api_client_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "api_client")


def test_file_transfer_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "file_transfer")


def test_file_transfer_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "file_transfer")


def test_system_incident_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "system_incident")


def test_system_incident_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "system_incident")
