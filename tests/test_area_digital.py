"""Outcome tests for the digital catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_edi_message_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "edi_message",
        "acknowledged",
        "sent",
        True,
        reference="EDI_MESSAGE-D1",
        partner="edi_message partner",
        message_type="iftmin",
        sent_on="2027-04-01",
    )


def test_integration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "integration",
        "paused",
        "active",
        True,
        code="INTEGRATION-D1",
        partner="integration partner",
        protocol="edi",
    )


def test_data_feed_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "data_feed",
        "closed",
        "paused",
        True,
        code="DATA_FEED-D1",
        source="data_feed source",
        frequency="hourly",
    )


def test_mapping_rule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mapping_rule",
        "retired",
        "active",
        source_field="mapping_rule source_field",
        target_field="mapping_rule target_field",
    )


def test_sync_run_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "sync_run", "running", "completed", started_on="2027-04-05", records=8, errors=8
    )


def test_api_client_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "api_client",
        "closed",
        "suspended",
        True,
        code="API_CLIENT-D1",
        name="api_client name",
        contact_email="api_client contact_email",
    )


def test_file_transfer_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "file_transfer",
        "received",
        "sent",
        partner="file_transfer partner",
        file_name="file_transfer file_name",
        direction="inbound",
        transferred_on="2027-04-07",
    )


def test_system_incident_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "system_incident",
        "resolved",
        "investigating",
        title="system_incident title",
        severity="low",
        opened_on="2027-04-08",
    )
