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
            "origin": "shipment origin",
            "destination": "shipment destination",
            "etd": "2027-04-01",
            "eta": "2027-04-01",
            "gross_grams": 4613,
            "volume_mm3": 4,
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
            "origin": "shipment_leg origin",
            "destination": "shipment_leg destination",
            "departs_on": "2027-04-02",
            "arrives_on": "2027-04-02",
        },
        invalid="arrived",
        valid="departed",
    )


def test_house_bill_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "house_bill",
        {"number": "HOUSE_BILL-D1", "issued_on": "2027-04-03", "freight_terms": "prepaid"},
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
            "origin": "master_bill origin",
            "destination": "master_bill destination",
            "issued_on": "2027-04-04",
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
            "origin": "consolidation origin",
            "destination": "consolidation destination",
            "closes_on": "2027-04-05",
        },
        invalid="departed",
        valid="closed",
        duplicate=True,
    )


def test_consolidation_member_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "consolidation_member",
        {"gross_grams": 7678, "volume_mm3": 9},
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
            "tare_grams": 8291,
            "max_payload_grams": 8291,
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
            "seal_number": "seal_record seal_number",
            "applied_on": "2027-04-08",
            "verified_by": "seal_record verified_by",
        },
        invalid="broken",
        valid="verified",
    )
