"""Outcome tests for the recycling_metals catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_recycling_metals import REGISTRY

BEHAVIOUR_CASES = (
    (
        "recycled_metal_shipment",
        "delivered>assayed",
        {
            "reference": "RM-100",
            "metal": "copper",
            "grade_name": "No 1 bright",
            "bale_count": 42,
            "net_weight_grams": 21000000,
            "freight_cents": 530000,
            "dispatch_on": "2027-04-06",
        },
    ),
    (
        "metal_assay_certificate",
        "certified>assaying",
        {
            "code": "MA-7",
            "lab_name": "Alexandria assay lab",
            "purity_bp": 9875,
            "sample_grams": 250,
            "fee_cents": 68000,
            "assayed_on": "2027-04-02",
        },
    ),
    (
        "scrap_bale_inspection",
        "passed>inspecting",
        {
            "code": "BI-12",
            "inspector": "T. Gerges",
            "bale_count": 42,
            "contaminated_count": 1,
            "fee_cents": 92000,
            "inspected_on": "2027-04-03",
            "radiation_checked": True,
        },
    ),
    (
        "metal_sorting_batch",
        "dispatched>sorting",
        {
            "code": "SB-4",
            "yard_name": "Obour metals yard",
            "input_weight_grams": 26000000,
            "recovered_bp": 8120,
            "sorting_cents": 175000,
            "sorted_on": "2027-03-28",
        },
    ),
    (
        "metal_purchase_agreement",
        "fulfilled>signed",
        {
            "code": "PA-9",
            "seller_name": "Delta Scrap Trading",
            "metal": "copper",
            "contracted_grams": 63000000,
            "price_cents": 42000000,
            "signed_on": "2027-02-15",
            "delivery_by_on": "2027-05-15",
        },
    ),
    (
        "metal_contamination_claim",
        "settled>investigating",
        {
            "code": "MC-3",
            "contaminant": "plastic",
            "affected_bale_count": 3,
            "claim_cents": 190000,
            "raised_on": "2027-04-16",
        },
    ),
    (
        "bale_weighbridge_ticket",
        "verified>weighed",
        {
            "code": "WT-6",
            "weighbridge_name": "Dekheila gate scale",
            "gross_weight_grams": 36500000,
            "tare_weight_grams": 15500000,
            "fee_cents": 12000,
            "weighed_on": "2027-04-05",
        },
    ),
    (
        "metal_export_licence_check",
        "cleared>checking",
        {
            "code": "EL-2",
            "authority": "GOEIC",
            "licence_number": "EXP-5517",
            "fee_cents": 45000,
            "checked_on": "2027-04-01",
            "valid_until": "2027-10-01",
            "approved": True,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_recycling_metals_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_recycling_metals_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "recycled_metal_shipment",
        reference="RM-R1",
        metal="copper",
        grade_name="No 1 bright",
        bale_count=42,
        freight_cents=530000,
    )
    rejected = seed(
        "recycled_metal_shipment",
        reference="RM-R2",
        metal="aluminium",
        grade_name="6063 extrusion",
        bale_count=30,
        freight_cents=310000,
    )
    engine.transition(ACTOR, "recycled_metal_shipment", rejected["id"], "rejected")
    assay = seed(
        "metal_assay_certificate",
        recycled_metal_shipment=shipment["id"],
        code="MA-R1",
        lab_name="Alexandria assay lab",
        purity_bp=9875,
        fee_cents=68000,
    )
    for state in ("assaying", "certified"):
        engine.transition(ACTOR, "metal_assay_certificate", assay["id"], state)
    seed(
        "metal_contamination_claim",
        recycled_metal_shipment=shipment["id"],
        code="MC-R1",
        contaminant="plastic",
        affected_bale_count=3,
        claim_cents=190000,
    )
    assert REGISTRY["recycling-metals-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "rejected": 1},
        "assay_certificates_by_state": {"certified": 1},
        "contamination_claims_by_state": {"raised": 1},
    }
    assert REGISTRY["recycled-metal-freight-by-metal"](engine, ACTOR) == {
        "freight_cents_by_metal": {"copper": 530000},
        "freight": 840000,
        "freight_known": 2,
    }
    assert REGISTRY["metal-assay-and-claims"](engine, ACTOR) == {
        "certified_assay_totals": {"purity_bp": 9875, "fee_cents": 68000},
        "claim_cents_by_state": {"raised": 190000},
    }
