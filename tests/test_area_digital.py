"""Outcome tests for the digital catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_edi_message_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "edi_message",
        {
            "reference": "EDI_MESSAGE-D1",
            "partner": "partner value",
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
        {"code": "INTEGRATION-D1", "partner": "partner value", "protocol": "edi"},
        invalid="paused",
        valid="active",
        duplicate=True,
    )


def test_data_feed_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "data_feed",
        {"code": "DATA_FEED-D1", "source": "source value", "frequency": "hourly"},
        invalid="closed",
        valid="paused",
        duplicate=True,
    )


def test_mapping_rule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mapping_rule",
        {"source_field": "source_field value", "target_field": "target_field value"},
        invalid="retired",
        valid="active",
    )


def test_sync_run_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sync_run",
        {"started_on": "2027-04-01", "records": 7, "errors": 7},
        invalid="running",
        valid="completed",
    )


def test_api_client_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "api_client",
        {"code": "API_CLIENT-D1", "name": "name value", "contact_email": "contact_email value"},
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_file_transfer_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "file_transfer",
        {
            "partner": "partner value",
            "file_name": "file_name value",
            "direction": "inbound",
            "transferred_on": "2027-04-01",
        },
        invalid="received",
        valid="sent",
    )


def test_system_incident_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "system_incident",
        {"title": "title value", "severity": "low", "opened_on": "2027-04-01"},
        invalid="resolved",
        valid="investigating",
    )
