"""Outcome tests for the shipments catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_shipment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "shipment")


def test_shipment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "shipment")


def test_shipment_leg_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "shipment_leg")


def test_shipment_leg_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "shipment_leg")


def test_house_bill_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "house_bill")


def test_house_bill_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "house_bill")


def test_master_bill_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "master_bill")


def test_master_bill_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "master_bill")


def test_consolidation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "consolidation")


def test_consolidation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "consolidation")


def test_consolidation_member_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "consolidation_member")


def test_consolidation_member_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "consolidation_member")


def test_container_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "container")


def test_container_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "container")


def test_seal_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "seal_record")


def test_seal_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "seal_record")
