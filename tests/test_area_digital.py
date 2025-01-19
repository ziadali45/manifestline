"""Outcome tests for the digital catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "edi_message",
        "acknowledged>sent",
        {
            "reference": "EDI_MESSAGE-D1",
            "partner": "edi_message partner",
            "message_type": "iftmin",
            "sent_on": "2027-04-01",
        },
    ),
    (
        "integration",
        "paused>active",
        {"code": "INTEGRATION-D1", "partner": "integration partner", "protocol": "edi"},
    ),
    (
        "data_feed",
        "closed>paused",
        {"code": "DATA_FEED-D1", "source": "data_feed source", "frequency": "hourly"},
    ),
    (
        "mapping_rule",
        "retired>active",
        {"source_field": "mapping_rule source_field", "target_field": "mapping_rule target_field"},
    ),
    ("sync_run", "running>completed", {"started_on": "2027-04-05", "records": 8, "errors": 8}),
    (
        "api_client",
        "closed>suspended",
        {
            "code": "API_CLIENT-D1",
            "name": "api_client name",
            "contact_email": "api_client contact_email",
        },
    ),
    (
        "file_transfer",
        "received>sent",
        {
            "partner": "file_transfer partner",
            "file_name": "file_transfer file_name",
            "direction": "inbound",
            "transferred_on": "2027-04-07",
        },
    ),
    (
        "system_incident",
        "resolved>investigating",
        {"title": "system_incident title", "severity": "low", "opened_on": "2027-04-08"},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_digital_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
