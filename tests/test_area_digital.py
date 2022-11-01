"""Outcome tests for the digital catalogue area."""


def test_edi_message_behaviour(behaviour) -> None:
    behaviour(
        "edi_message",
        "acknowledged>sent",
        reference="EDI_MESSAGE-D1",
        partner="edi_message partner",
        message_type="iftmin",
        sent_on="2027-04-01",
    )


def test_integration_behaviour(behaviour) -> None:
    behaviour(
        "integration",
        "paused>active",
        code="INTEGRATION-D1",
        partner="integration partner",
        protocol="edi",
    )


def test_data_feed_behaviour(behaviour) -> None:
    behaviour(
        "data_feed",
        "closed>paused",
        code="DATA_FEED-D1",
        source="data_feed source",
        frequency="hourly",
    )


def test_mapping_rule_behaviour(behaviour) -> None:
    behaviour(
        "mapping_rule",
        "retired>active",
        source_field="mapping_rule source_field",
        target_field="mapping_rule target_field",
    )


def test_sync_run_behaviour(behaviour) -> None:
    assert_behaviour(
        engine, "sync_run", "running>completed", started_on="2027-04-05", records=8, errors=8
    )


def test_api_client_behaviour(behaviour) -> None:
    behaviour(
        "api_client",
        "closed>suspended",
        code="API_CLIENT-D1",
        name="api_client name",
        contact_email="api_client contact_email",
    )


def test_file_transfer_behaviour(behaviour) -> None:
    behaviour(
        "file_transfer",
        "received>sent",
        partner="file_transfer partner",
        file_name="file_transfer file_name",
        direction="inbound",
        transferred_on="2027-04-07",
    )


def test_system_incident_behaviour(behaviour) -> None:
    behaviour(
        "system_incident",
        "resolved>investigating",
        title="system_incident title",
        severity="low",
        opened_on="2027-04-08",
    )
