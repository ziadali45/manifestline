"""Outcome tests for the fresh_produce catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_fresh_produce import REGISTRY


def test_produce_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "produce_shipment",
        "delivered>confirmed",
        reference="PS-100",
        commodity="mango",
        variety="Keitt",
        harvest_on="2027-03-01",
        freight_cents=380000,
        load_on="2027-03-03",
    )


def test_produce_harvest_lot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "produce_harvest_lot",
        "shipped>graded",
        code="PHL-7",
        grower_name="Nile Valley Farms",
        field_code="NV-14",
        harvested_on="2027-03-01",
        crate_count=1200,
        net_grams=6000000,
    )


def test_packhouse_grading_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "packhouse_grading_record",
        "completed>grading",
        code="PGR-4",
        grader="S. Otieno",
        grade="premium",
        sampled_count=400,
        rejected_count=18,
        fee_cents=11000,
        graded_on="2027-03-02",
    )


def test_produce_precooling_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "produce_precooling_record",
        "failed>cooling",
        code="PPC-2",
        target_celsius="12.0",
        started_on="2027-03-02",
        duration_minutes=240,
        energy_kwh=130,
        cost_cents=19500,
    )


def test_shelf_life_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shelf_life_assessment",
        "closed>assessed",
        reference="SLA-6",
        assessor="R. Costa",
        remaining_days=21,
        ripeness_bp=4200,
        assessed_on="2027-03-02",
        assessment_cents=8500,
    )


def test_produce_quality_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "produce_quality_claim",
        "closed>investigating",
        reference="PQC-3",
        defect="bruising",
        affected_crates=12,
        claim_cents=75000,
        detected_on="2027-03-10",
    )


def test_ethylene_control_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "ethylene_control_record",
        "removed>installed",
        code="ECR-8",
        method="scrubber",
        ethylene_ppm_tenths=35,
        replaced_on="2027-03-03",
        cost_cents=6200,
    )


def test_produce_dispatch_note_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "produce_dispatch_note",
        "closed>dispatched",
        reference="PDN-19",
        vehicle_plate="TRK-4821",
        dispatched_on="2027-03-03",
        crate_count=1180,
        seal_number="SEAL-9917",
        dispatch_cents=46000,
    )


def test_fresh_produce_reports_exact(engine: Engine) -> None:
    shipment = make(
        engine, "produce_shipment", reference="PS-R1", commodity="mango", freight_cents=380000
    )
    cancelled = make(
        engine, "produce_shipment", reference="PS-R2", commodity="avocado", freight_cents=90000
    )
    engine.transition(ACTOR, "produce_shipment", cancelled["id"], "cancelled")
    make(
        engine,
        "produce_harvest_lot",
        produce_shipment=shipment["id"],
        code="PHL-R1",
        grower_name="Nile Valley Farms",
        harvested_on="2027-03-01",
        crate_count=1200,
    )
    claim = make(
        engine,
        "produce_quality_claim",
        produce_shipment=shipment["id"],
        reference="PQC-R1",
        defect="bruising",
        affected_crates=12,
        claim_cents=75000,
    )
    engine.transition(ACTOR, "produce_quality_claim", claim["id"], "investigating")
    engine.transition(ACTOR, "produce_quality_claim", claim["id"], "settled")
    make(
        engine,
        "packhouse_grading_record",
        produce_shipment=shipment["id"],
        code="PGR-R1",
        grader="S. Otieno",
        grade="premium",
        fee_cents=11000,
    )
    assert REGISTRY["fresh-produce-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"requested": 1, "cancelled": 1},
        "claims_by_defect": {"bruising": 1},
        "lots_by_state": {"registered": 1},
    }
    assert REGISTRY["fresh-produce-freight-by-commodity"](engine, ACTOR) == {
        "freight_cents_by_commodity": {"mango": 380000},
        "shipments_by_commodity": {"mango": 1, "avocado": 1},
        "freight_total": 470000,
        "freight_total_known": 2,
    }
    assert REGISTRY["fresh-produce-quality-costs"](engine, ACTOR) == {
        "settled_claim_totals": {"claim_cents": 75000, "affected_crates": 12},
        "grading_fee_cents_by_state": {"scheduled": 11000},
    }
