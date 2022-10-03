"""Outcome tests for the pharma_gdp catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_pharma_gdp import REGISTRY


def test_pharma_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "pharma_shipment",
        "delivered>qualified",
        reference="PH-100",
        product_name="insulin glargine",
        batch_number="B-4471",
        storage_class="chilled",
        pallet_count=12,
        freight_cents=685000,
        dispatch_on="2027-04-01",
        expiry_on="2028-01-31",
    )


def test_gdp_qualification_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "gdp_qualification",
        "qualified>in_progress",
        code="GQ-7",
        lane="Cairo to Frankfurt",
        protocol="WHO TRS 961 annex 5",
        qualified_on="2027-03-15",
        valid_until="2028-03-14",
        fee_cents=240000,
    )


def test_temperature_mapping_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "temperature_mapping",
        "approved>mapping",
        code="TM-3",
        facility="North cold store",
        sensor_count=48,
        warmest_celsius="7.8",
        coldest_celsius="2.3",
        cost_cents=175000,
        mapped_on="2027-03-10",
    )


def test_excursion_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "excursion_assessment",
        "closed>assessing",
        reference="EX-21",
        excursion_minutes=140,
        peak_celsius="11.6",
        assessor="L. Mansour",
        cargo_value_cents=4200000,
        raised_on="2027-04-03",
    )


def test_batch_release_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "batch_release",
        "released>under_review",
        code="BR-9",
        batch_number="B-4471",
        quantity_units=96000,
        value_cents=4200000,
        released_on="2027-04-05",
    )


def test_validation_study_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "validation_study",
        "approved>executing",
        code="VS-2",
        origin="EGCAI",
        destination="DEFRA",
        run_count=3,
        success_bp=10000,
        cost_cents=310000,
        started_on="2027-02-01",
    )


def test_stability_budget_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "stability_budget",
        "closed>consumed",
        code="SB-5",
        allowed_hours=72,
        consumed_hours=19,
        remaining_bp=7361,
        opened_on="2027-04-01",
    )


def test_gdp_audit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "gdp_audit",
        "closed>conducted",
        code="GA-11",
        site_name="Alexandria depot",
        auditor="S. Farouk",
        finding_count=4,
        fee_cents=150000,
        audited_on="2027-03-20",
        next_due_on="2028-03-20",
    )


def test_pharma_gdp_reports_exact(engine: Engine) -> None:
    shipment = make(
        engine,
        "pharma_shipment",
        reference="PH-R1",
        product_name="insulin glargine",
        batch_number="B-1",
        storage_class="chilled",
        pallet_count=12,
        freight_cents=685000,
    )
    rejected = make(
        engine,
        "pharma_shipment",
        reference="PH-R2",
        product_name="vaccine vials",
        batch_number="B-2",
        storage_class="frozen",
        pallet_count=4,
        freight_cents=300000,
    )
    engine.transition(ACTOR, "pharma_shipment", rejected["id"], "rejected")
    excursion = make(
        engine,
        "excursion_assessment",
        pharma_shipment=shipment["id"],
        reference="EX-R1",
        excursion_minutes=140,
        cargo_value_cents=4200000,
    )
    for state in ("assessing", "released", "closed"):
        engine.transition(ACTOR, "excursion_assessment", excursion["id"], state)
    make(
        engine,
        "batch_release",
        pharma_shipment=shipment["id"],
        code="BR-R1",
        batch_number="B-1",
        value_cents=4200000,
    )
    assert REGISTRY["pharma-gdp-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "rejected": 1},
        "excursions_by_state": {"closed": 1},
        "batch_releases_by_state": {"pending": 1},
    }
    assert REGISTRY["pharma-freight-by-storage-class"](engine, ACTOR) == {
        "freight_cents_by_storage_class": {"chilled": 685000},
        "freight": 985000,
        "freight_known": 2,
    }
    assert REGISTRY["pharma-excursion-costs"](engine, ACTOR) == {
        "closed_excursion_totals": {"cargo_value_cents": 4200000, "excursion_minutes": 140},
        "released_batch_value_cents_by_state": {"pending": 4200000},
    }
