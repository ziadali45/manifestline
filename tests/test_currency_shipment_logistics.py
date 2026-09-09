"""Currency Shipment Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_currency_shipment_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "currency_shipment_consignment",
        reference="CUR-926",
        currency_kind="banknotes",
        pack_kind="sealed_cassette",
        cassette_count=480,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "currency_shipment_consignment", pid)
    walk("currency_shipment_authenticity_assay", "passed")
    walk("currency_shipment_authenticity_assay", "passed")
    walk("currency_shipment_authenticity_assay", "passed")
    walk("currency_shipment_authenticity_assay", "failed")
    walk(
        "currency_shipment_vault_lot",
        "verified",
        cassette_count=324,
        counting_cents=972000,
    )
    walk("currency_shipment_vault_lot", "counted", cassette_count=999, counting_cents=999)
    walk("currency_shipment_vault_receipt", "stored", cassette_count=240)
    walk("currency_shipment_vault_receipt", "released", cassette_count=120)
    walk("currency_shipment_vault_receipt", "expected", cassette_count=999)
    walk(
        "currency_shipment_cassette_packing_order",
        "despatched",
        cassette_count=360,
        packed_grams=8640000,
    )
    walk(
        "currency_shipment_cassette_packing_order",
        "sealed",
        cassette_count=999,
        packed_grams=999,
    )
    assert svc.currency_shipment_consignment_position(engine, ACTOR, pid) == {
        "reference": "CUR-926",
        "currency_kind": "banknotes",
        "pack_kind": "sealed_cassette",
        "cassette_count": 480,
        "verified_cassettes": 324,
        "verified_lot_cents": 972000,
        "despatched_cassettes": 360,
        "despatched_packed_grams": 8640000,
        "despatched_cassettes_bp": 7500,
        "stored_cassettes": 360,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
