"""Outcome tests for the electronics_logistics catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_electronics_logistics import REGISTRY

BEHAVIOUR_CASES = (
    (
        "electronics_shipment",
        "delivered>packed",
        {
            "reference": "ES-100",
            "manufacturer": "Nile Devices",
            "device_type": "phones",
            "carton_count": 260,
            "unit_count": 5200,
            "freight_cents": 890000,
            "dispatch_on": "2027-04-02",
            "delivery_on": "2027-04-20",
        },
    ),
    (
        "device_serial_register",
        "verified>registered",
        {
            "code": "DSR-7",
            "model_name": "ND Phone 12",
            "serial_count": 5200,
            "value_cents": 156000000,
            "registered_on": "2027-04-01",
        },
    ),
    (
        "lithium_cell_declaration",
        "approved>submitted",
        {
            "code": "LCD-3",
            "battery_type": "lithium_ion",
            "cell_count": 5200,
            "charge_bp": 3000,
            "fee_cents": 64000,
            "declared_on": "2027-03-28",
        },
    ),
    (
        "esd_pack_check",
        "passed>checking",
        {
            "code": "EPC-9",
            "checker": "R. Samy",
            "sample_count": 200,
            "failed_count": 2,
            "pass_bp": 9900,
            "fee_cents": 38000,
            "checked_on": "2027-03-30",
        },
    ),
    (
        "device_refurbishment_order",
        "repairing>diagnosed",
        {
            "code": "DRO-4",
            "device_model": "ND Tablet 8",
            "unit_count": 140,
            "repair_cents": 420000,
            "due_on": "2027-04-25",
        },
    ),
    (
        "electronics_security_escort",
        "escorting>assigned",
        {
            "code": "ESE-2",
            "provider_name": "SafeRoute Security",
            "guard_count": 4,
            "escort_cents": 180000,
            "escort_on": "2027-04-02",
        },
    ),
    (
        "device_return_authorisation",
        "received>approved",
        {
            "code": "DRA-5",
            "reason": "dead on arrival",
            "unit_count": 38,
            "refund_cents": 1140000,
            "requested_on": "2027-04-22",
        },
    ),
    (
        "electronics_insurance_cover",
        "active>bound",
        {
            "code": "EIC-6",
            "insurer_name": "Delta Marine Insurance",
            "insured_value_cents": 156000000,
            "premium_cents": 312000,
            "starts_on": "2027-04-02",
            "ends_on": "2027-05-02",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_electronics_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_electronics_logistics_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "electronics_shipment",
        reference="ES-R1",
        manufacturer="Nile Devices",
        device_type="phones",
        carton_count=260,
        freight_cents=900000,
    )
    cancelled = seed(
        "electronics_shipment",
        reference="ES-R2",
        manufacturer="Nile Devices",
        device_type="laptops",
        carton_count=80,
        freight_cents=400000,
    )
    engine.transition(ACTOR, "electronics_shipment", cancelled["id"], "cancelled")
    refurb = seed(
        "device_refurbishment_order",
        electronics_shipment=shipment["id"],
        code="DRO-R1",
        device_model="ND Tablet 8",
        unit_count=140,
        repair_cents=420000,
    )
    for state in ("diagnosed", "repairing", "tested", "returned"):
        engine.transition(ACTOR, "device_refurbishment_order", refurb["id"], state)
    seed(
        "lithium_cell_declaration",
        electronics_shipment=shipment["id"],
        code="LCD-R1",
        battery_type="lithium_ion",
        cell_count=5200,
    )
    seed(
        "electronics_insurance_cover",
        electronics_shipment=shipment["id"],
        code="EIC-R1",
        insurer_name="Delta Marine Insurance",
        premium_cents=312000,
    )
    assert REGISTRY["electronics-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "cancelled": 1},
        "lithium_declarations_by_state": {"drafted": 1},
        "refurbishment_orders_by_state": {"returned": 1},
    }
    assert REGISTRY["electronics-freight-by-device-type"](engine, ACTOR) == {
        "freight_cents_by_device_type": {"phones": 900000},
        "freight": 1300000,
        "freight_known": 2,
    }
    assert REGISTRY["electronics-refurbishment-costs"](engine, ACTOR) == {
        "returned_refurbishment_totals": {"repair_cents": 420000, "unit_count": 140},
        "insurance_premium_cents_by_state": {"quoted": 312000},
    }
