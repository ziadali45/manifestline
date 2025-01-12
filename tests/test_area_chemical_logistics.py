"""Outcome tests for the chemical_logistics catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_chemical_logistics import REGISTRY

BEHAVIOUR_CASES = (
    (
        "chemical_shipment",
        "delivered>packed",
        {
            "reference": "CHM-200",
            "product_name": "sodium hydroxide flakes",
            "hazard_division": "corrosive",
            "drum_count": 96,
            "freight_cents": 640000,
            "dispatch_on": "2027-06-01",
            "arrival_on": "2027-06-08",
        },
    ),
    (
        "safety_data_sheet_review",
        "approved>reviewing",
        {
            "code": "SDS-11",
            "revision": "Rev 6.2",
            "language": "English",
            "reviewer": "M. Adel",
            "fee_cents": 32000,
            "reviewed_on": "2027-05-25",
        },
    ),
    (
        "chemical_compatibility_check",
        "compatible>checking",
        {
            "code": "CCC-4",
            "neighbour_cargo": "paint thinners",
            "segregation_mm": 3000,
            "check_count": 3,
            "fee_cents": 28000,
            "checked_on": "2027-05-27",
        },
    ),
    (
        "ibc_reconditioning_order",
        "released>washing",
        {
            "code": "IBC-31",
            "ibc_serial": "IBC-4471",
            "previous_product": "glycol ether",
            "wash_count": 3,
            "cost_cents": 115000,
            "completed_on": "2027-05-20",
        },
    ),
    (
        "chemical_spill_response",
        "closed>containing",
        {
            "reference": "CSR-8",
            "spilled_grams": 450000,
            "recovered_bp": 9100,
            "cleanup_cents": 890000,
            "occurred_on": "2027-06-03",
        },
    ),
    (
        "restricted_substance_permit",
        "granted>under_review",
        {
            "code": "RSP-2",
            "substance_name": "acetic anhydride",
            "authority": "Ministry of Industry",
            "permitted_grams": 20000000,
            "fee_cents": 95000,
            "valid_from": "2027-01-01",
            "valid_until": "2027-12-31",
        },
    ),
    (
        "chemical_warehouse_bay",
        "occupied>reserved",
        {
            "code": "CWB-6",
            "site_name": "Sokhna chemical park",
            "bay_capacity_grams": 80000000,
            "occupancy_bp": 6400,
            "monthly_rent_cents": 450000,
            "opened_on": "2027-03-01",
        },
    ),
    (
        "sample_retention_record",
        "released>stored",
        {
            "code": "SRR-9",
            "sample_count": 12,
            "storage_temp_celsius": "20",
            "retention_days": 365,
            "cost_cents": 54000,
            "retained_on": "2027-06-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_chemical_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_chemical_logistics_reports_exact(engine: Engine, seed) -> None:
    main = seed(
        "chemical_shipment",
        reference="CHM-R1",
        product_name="sodium hydroxide flakes",
        hazard_division="corrosive",
        drum_count=96,
        freight_cents=640000,
    )
    excluded = seed(
        "chemical_shipment",
        reference="CHM-R2",
        product_name="industrial solvent",
        hazard_division="flammable",
        drum_count=40,
        freight_cents=290000,
    )
    engine.transition(ACTOR, "chemical_shipment", excluded["id"], "rejected")
    child = seed(
        "chemical_spill_response",
        chemical_shipment=main["id"],
        reference="CSR-R1",
        spilled_grams=450000,
        cleanup_cents=890000,
    )
    for state in ("containing", "cleaned", "closed"):
        engine.transition(ACTOR, "chemical_spill_response", child["id"], state)
    seed("ibc_reconditioning_order", code="IBC-R1", ibc_serial="IBC-4471", cost_cents=115000)
    assert REGISTRY["chemical-logistics-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "rejected": 1},
        "spill_responses_by_state": {"closed": 1},
        "sds_reviews_by_state": {},
    }
    assert REGISTRY["chemical-freight-by-hazard-division"](engine, ACTOR) == {
        "freight_cents_by_hazard_division": {"corrosive": 640000},
        "freight": 930000,
        "freight_known": 2,
    }
    assert REGISTRY["chemical-spill-costs"](engine, ACTOR) == {
        "closed_spill_totals": {"cleanup_cents": 890000, "spilled_grams": 450000},
        "ibc_reconditioning_cost_cents_by_state": {"received": 115000},
    }
