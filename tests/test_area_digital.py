"""Outcome tests for the digital catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_edi_message_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "edi_message",
        {
            "reference": "EDI_MESSAGE-D1",
            "partner": "edi_message partner",
            "message_type": "iftmin",
            "sent_on": "2027-04-01",
        },
        invalid="acknowledged",
        valid="sent",
        duplicate=True,
    )


def test_integration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "integration",
        {"code": "INTEGRATION-D1", "partner": "integration partner", "protocol": "edi"},
        invalid="paused",
        valid="active",
        duplicate=True,
    )


def test_data_feed_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "data_feed",
        {"code": "DATA_FEED-D1", "source": "data_feed source", "frequency": "hourly"},
        invalid="closed",
        valid="paused",
        duplicate=True,
    )


def test_mapping_rule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mapping_rule",
        {"source_field": "mapping_rule source_field", "target_field": "mapping_rule target_field"},
        invalid="retired",
        valid="active",
    )


def test_sync_run_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sync_run",
        {"started_on": "2027-04-05", "records": 8, "errors": 8},
        invalid="running",
        valid="completed",
    )


def test_api_client_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "api_client",
        {
            "code": "API_CLIENT-D1",
            "name": "api_client name",
            "contact_email": "api_client contact_email",
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_file_transfer_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "file_transfer",
        {
            "partner": "file_transfer partner",
            "file_name": "file_transfer file_name",
            "direction": "inbound",
            "transferred_on": "2027-04-07",
        },
        invalid="received",
        valid="sent",
    )


def test_system_incident_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "system_incident",
        {"title": "system_incident title", "severity": "low", "opened_on": "2027-04-08"},
        invalid="resolved",
        valid="investigating",
    )
