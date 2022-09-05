"""Outcome tests for the shipments catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shipment",
        "arrived",
        "in_transit",
        True,
        reference="SHIPMENT-D1",
        mode="sea",
        origin="shipment origin",
        destination="shipment destination",
        etd="2027-04-01",
        eta="2027-04-01",
        gross_grams=4613,
        volume_mm3=4,
    )


def test_shipment_leg_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shipment_leg",
        "arrived",
        "departed",
        origin="shipment_leg origin",
        destination="shipment_leg destination",
        departs_on="2027-04-02",
        arrives_on="2027-04-02",
    )


def test_house_bill_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "house_bill",
        "surrendered",
        "issued",
        True,
        number="HOUSE_BILL-D1",
        issued_on="2027-04-03",
        freight_terms="prepaid",
    )


def test_master_bill_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "master_bill",
        "surrendered",
        "issued",
        True,
        number="MASTER_BILL-D1",
        origin="master_bill origin",
        destination="master_bill destination",
        issued_on="2027-04-04",
    )


def test_consolidation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "consolidation",
        "departed",
        "closed",
        True,
        reference="CONSOLIDATION-D1",
        origin="consolidation origin",
        destination="consolidation destination",
        closes_on="2027-04-05",
    )


def test_consolidation_member_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "consolidation_member", "delivered", "loaded", gross_grams=7678, volume_mm3=9
    )


def test_container_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "container",
        "in_transit",
        "loaded",
        True,
        number="CONTAINER-D1",
        equipment_type="20gp",
        tare_grams=8291,
        max_payload_grams=8291,
    )


def test_seal_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "seal_record",
        "broken",
        "verified",
        seal_number="seal_record seal_number",
        applied_on="2027-04-08",
        verified_by="seal_record verified_by",
    )
