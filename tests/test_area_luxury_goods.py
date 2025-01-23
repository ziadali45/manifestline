"""Outcome tests for the luxury_goods catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_luxury_goods import REGISTRY

BEHAVIOUR_CASES = (
    (
        "luxury_consignment",
        "delivered>authenticated",
        {
            "reference": "LG-100",
            "brand_name": "Maison Verre",
            "category": "watch",
            "piece_count": 24,
            "declared_value_cents": 48000000,
            "freight_cents": 450000,
            "dispatch_on": "2027-04-06",
            "insured": True,
        },
    ),
    (
        "authenticity_certificate",
        "issued>examining",
        {
            "code": "AC-7",
            "brand_name": "Maison Verre",
            "serial_number": "MV-8841",
            "verdict": "genuine",
            "fee_cents": 95000,
            "issued_on": "2027-04-03",
        },
    ),
    (
        "boutique_delivery_appointment",
        "completed>confirmed",
        {
            "code": "BD-12",
            "boutique_name": "Verre Flagship",
            "city": "Paris",
            "piece_count": 24,
            "window_on": "2027-04-12",
            "fee_cents": 60000,
            "signature_required": True,
        },
    ),
    (
        "luxury_vault_deposit",
        "retrieved>deposited",
        {
            "code": "VD-4",
            "vault_name": "Geneva Freeport vault 9",
            "tray_count": 6,
            "storage_cents": 125000,
            "deposited_on": "2027-04-08",
            "retrieved_on": "2027-05-08",
        },
    ),
    (
        "serial_number_audit",
        "closed>counting",
        {
            "code": "SA-9",
            "auditor": "R. Nasser",
            "checked_count": 24,
            "mismatch_count": 0,
            "fee_cents": 80000,
            "audited_on": "2027-04-07",
        },
    ),
    (
        "luxury_return_authorisation",
        "received>approved",
        {
            "code": "LR-3",
            "reason": "defect",
            "piece_count": 2,
            "refund_cents": 320000,
            "requested_on": "2027-04-15",
        },
    ),
    (
        "white_glove_handling_job",
        "completed>assigned",
        {
            "code": "WG-6",
            "handler_name": "Atelier Handling",
            "glove_change_count": 8,
            "handling_cents": 110000,
            "scheduled_on": "2027-04-09",
            "fragile_only": True,
        },
    ),
    (
        "luxury_insurance_valuation",
        "valued>appraising",
        {
            "code": "LV-2",
            "valuer": "H. Laurent",
            "appraised_value_cents": 12500000,
            "premium_cents": 187500,
            "valued_on": "2027-04-02",
            "valid_until": "2028-04-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_luxury_goods_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_luxury_goods_reports_exact(engine: Engine, seed) -> None:
    consignment = seed(
        "luxury_consignment",
        reference="LG-R1",
        brand_name="Maison Verre",
        category="watch",
        piece_count=24,
        freight_cents=450000,
    )
    returned = seed(
        "luxury_consignment",
        reference="LG-R2",
        brand_name="Casa Lume",
        category="handbag",
        piece_count=10,
        freight_cents=200000,
    )
    for state in ("held", "returned"):
        engine.transition(ACTOR, "luxury_consignment", returned["id"], state)
    valuation = seed(
        "luxury_insurance_valuation",
        luxury_consignment=consignment["id"],
        code="LV-R1",
        valuer="H. Laurent",
        appraised_value_cents=12500000,
        premium_cents=187500,
    )
    for state in ("appraising", "valued"):
        engine.transition(ACTOR, "luxury_insurance_valuation", valuation["id"], state)
    seed(
        "luxury_return_authorisation",
        luxury_consignment=consignment["id"],
        code="LR-R1",
        reason="defect",
        piece_count=2,
        refund_cents=320000,
    )
    assert REGISTRY["luxury-goods-pipeline"](engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "returned": 1},
        "valuations_by_state": {"valued": 1},
        "returns_by_state": {"raised": 1},
    }
    assert REGISTRY["luxury-freight-by-category"](engine, ACTOR) == {
        "freight_cents_by_category": {"watch": 450000},
        "freight": 650000,
        "freight_known": 2,
    }
    assert REGISTRY["luxury-valuation-and-returns"](engine, ACTOR) == {
        "valued_totals": {"appraised_value_cents": 12500000, "premium_cents": 187500},
        "refund_cents_by_state": {"raised": 320000},
    }
