"""Outcome tests for the shipments catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shipment",
        {
            "reference": "SHIPMENT-D1",
            "mode": "sea",
            "origin": "origin value",
            "destination": "destination value",
            "etd": "2027-04-01",
            "eta": "2027-04-01",
            "gross_grams": 5000,
            "volume_mm3": 7,
        },
        invalid="arrived",
        valid="in_transit",
        duplicate=True,
    )


def test_shipment_leg_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shipment_leg",
        {
            "origin": "origin value",
            "destination": "destination value",
            "departs_on": "2027-04-01",
            "arrives_on": "2027-04-01",
        },
        invalid="arrived",
        valid="departed",
    )


def test_house_bill_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "house_bill",
        {"number": "HOUSE_BILL-D1", "issued_on": "2027-04-01", "freight_terms": "prepaid"},
        invalid="surrendered",
        valid="issued",
        duplicate=True,
    )


def test_master_bill_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "master_bill",
        {
            "number": "MASTER_BILL-D1",
            "origin": "origin value",
            "destination": "destination value",
            "issued_on": "2027-04-01",
        },
        invalid="surrendered",
        valid="issued",
        duplicate=True,
    )


def test_consolidation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "consolidation",
        {
            "reference": "CONSOLIDATION-D1",
            "origin": "origin value",
            "destination": "destination value",
            "closes_on": "2027-04-01",
        },
        invalid="departed",
        valid="closed",
        duplicate=True,
    )


def test_consolidation_member_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "consolidation_member",
        {"gross_grams": 5000, "volume_mm3": 7},
        invalid="delivered",
        valid="loaded",
    )


def test_container_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "container",
        {
            "number": "CONTAINER-D1",
            "equipment_type": "20gp",
            "tare_grams": 5000,
            "max_payload_grams": 5000,
        },
        invalid="in_transit",
        valid="loaded",
        duplicate=True,
    )


def test_seal_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "seal_record",
        {
            "seal_number": "seal_number value",
            "applied_on": "2027-04-01",
            "verified_by": "verified_by value",
        },
        invalid="broken",
        valid="verified",
    )
