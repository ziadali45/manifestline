"""Organ Transport Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_organ_transport_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "organ_transport_consignment",
        reference="ORG-318",
        organ_kind="kidney",
        pack_kind="perfusion_device",
        case_count=40,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "organ_transport_consignment", pid)
    walk("organ_transport_viability_assay", "passed")
    walk("organ_transport_viability_assay", "passed")
    walk("organ_transport_viability_assay", "passed")
    walk("organ_transport_viability_assay", "failed")
    walk(
        "organ_transport_donor_referral_lot",
        "accepted",
        case_count=27,
        referral_cents=8100000,
    )
    walk(
        "organ_transport_donor_referral_lot",
        "assessed",
        case_count=999,
        referral_cents=999,
    )
    walk("organ_transport_theatre_receipt", "stored", case_count=16)
    walk("organ_transport_theatre_receipt", "released", case_count=8)
    walk("organ_transport_theatre_receipt", "expected", case_count=999)
    walk(
        "organ_transport_case_packing_order",
        "despatched",
        case_count=30,
        packed_grams=450000,
    )
    walk("organ_transport_case_packing_order", "sealed", case_count=999, packed_grams=999)
    assert svc.organ_transport_consignment_position(engine, ACTOR, pid) == {
        "reference": "ORG-318",
        "organ_kind": "kidney",
        "pack_kind": "perfusion_device",
        "case_count": 40,
        "accepted_cases": 27,
        "accepted_lot_cents": 8100000,
        "despatched_cases": 30,
        "despatched_packed_grams": 450000,
        "despatched_cases_bp": 7500,
        "stored_cases": 24,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
