"""Outcome tests for the parties catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "shipper",
        "closed>suspended",
        {
            "code": "SHIPPER-D1",
            "name": "shipper name",
            "country": "shipper country",
            "city": "shipper city",
            "email": "shipper@example.com",
            "credit_limit_cents": 113700,
            "payment_terms_days": 4,
            "tax_id": "shipper tax_id",
        },
    ),
    (
        "consignee",
        "closed>suspended",
        {
            "code": "CONSIGNEE-D1",
            "name": "consignee name",
            "country": "consignee country",
            "city": "consignee city",
            "email": "consignee@example.com",
            "phone": "consignee phone",
            "importer_code": "consignee importer_code",
        },
    ),
    (
        "notify_party",
        "active>closed",
        {
            "name": "notify_party name",
            "shipment_ref": "notify_party shipment_ref",
            "country": "notify_party country",
            "email": "notify_party@example.com",
            "phone": "notify_party phone",
        },
    ),
    (
        "overseas_agent",
        "closed>suspended",
        {
            "code": "OVERSEAS_AGENT-D1",
            "name": "overseas_agent name",
            "country": "overseas_agent country",
            "city": "overseas_agent city",
            "email": "overseas_agent@example.com",
            "commission_bp": 248,
        },
    ),
    (
        "customs_broker",
        "closed>suspended",
        {
            "code": "CUSTOMS_BROKER-D1",
            "name": "customs_broker name",
            "licence_no": "customs_broker licence_no",
            "country": "customs_broker country",
            "email": "customs_broker@example.com",
            "fee_cents": 168500,
        },
    ),
    (
        "client_account",
        "closed>on_hold",
        {
            "code": "CLIENT_ACCOUNT-D1",
            "currency": "client_account currency",
            "credit_limit_cents": 182200,
            "balance_cents": 182200,
            "opened_on": "2027-04-06",
        },
    ),
    (
        "credit_review",
        "rejected>approved",
        {
            "requested_limit_cents": 195900,
            "approved_limit_cents": 195900,
            "reviewed_on": "2027-04-07",
            "reviewer": "credit_review reviewer",
        },
    ),
    (
        "party_address",
        "active>closed",
        {
            "party_name": "party_address party_name",
            "line_one": "party_address line_one",
            "city": "party_address city",
            "country": "party_address country",
            "postcode": "party_address postcode",
            "is_primary": True,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_parties_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
