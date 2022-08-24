"""Outcome tests for the plant_health catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_plant_health import REGISTRY


def test_plant_health_certificate_application_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "plant_health_certificate_application",
        {
            "reference": "PHC-100",
            "commodity": "fresh oranges",
            "botanical_name": "Citrus sinensis",
            "origin_country": "EG",
            "destination_country": "DE",
            "quantity_grams": 24000000,
            "fee_cents": 12000,
            "applied_on": "2027-03-01",
        },
        invalid="certified",
        valid="submitted",
        duplicate=True,
    )


def test_phytosanitary_inspection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "phytosanitary_inspection",
        {
            "code": "PHI-31",
            "inspector": "M. Haddad",
            "inspected_on": "2027-03-03",
            "sample_count": 60,
            "pest_count": 0,
            "fee_cents": 18000,
        },
        invalid="passed",
        valid="inspecting",
        duplicate=True,
    )


def test_pest_interception_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "pest_interception_record",
        {
            "reference": "PIR-7",
            "pest_name": "Ceratitis capitata",
            "life_stage": "larva",
            "specimens": 3,
            "treatment_cents": 25000,
            "intercepted_on": "2027-03-03",
        },
        invalid="treated",
        valid="identified",
        duplicate=True,
    )


def test_plant_treatment_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "plant_treatment_record",
        {
            "reference": "PTR-18",
            "treatment_kind": "cold",
            "duration_minutes": 2880,
            "dose_grams": 0,
            "cost_cents": 42000,
            "treated_on": "2027-03-04",
        },
        invalid="completed",
        valid="in_progress",
        duplicate=True,
    )


def test_growing_site_registration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "growing_site_registration",
        {
            "code": "GSR-EG-009",
            "site_name": "Delta Citrus Farm",
            "country": "EG",
            "crop": "oranges",
            "hectares_count": 85,
            "audit_fee_cents": 55000,
            "registered_on": "2027-01-15",
        },
        invalid="registered",
        valid="under_audit",
        duplicate=True,
    )


def test_plant_passport_issuance_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "plant_passport_issuance",
        {
            "number": "PP-EG-5501",
            "species": "Citrus sinensis",
            "quantity": 1200,
            "fee_cents": 6000,
            "issued_on": "2027-03-02",
        },
        invalid="used",
        valid="issued",
        duplicate=True,
    )


def test_wood_packaging_mark_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "wood_packaging_mark",
        {
            "code": "WPM-EG-118",
            "producer_name": "Delta Timber Co",
            "treatment_kind": "heat",
            "stamp_code": "EG-118-HT",
            "pallets_count": 500,
            "licence_fee_cents": 30000,
            "valid_until": "2027-12-31",
        },
        invalid="active",
        valid="approved",
        duplicate=True,
    )


def test_plant_health_noncompliance_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "plant_health_noncompliance",
        {
            "reference": "PHN-5",
            "notice_kind": "pest_finding",
            "penalty_cents": 50000,
            "corrective_days": 14,
            "issued_on": "2027-03-06",
        },
        invalid="corrected",
        valid="responding",
        duplicate=True,
    )


def test_plant_health_reports_exact(engine: Engine) -> None:
    app = make(
        engine,
        "plant_health_certificate_application",
        reference="PHC-R1",
        commodity="fresh oranges",
        origin_country="EG",
        destination_country="DE",
        quantity_grams=24000000,
        fee_cents=12000,
    )
    other = make(
        engine,
        "plant_health_certificate_application",
        reference="PHC-R2",
        commodity="fresh lemons",
        origin_country="EG",
        destination_country="NL",
        quantity_grams=12000000,
        fee_cents=9000,
    )
    engine.transition(ACTOR, "plant_health_certificate_application", other["id"], "submitted")
    inspection = make(
        engine,
        "phytosanitary_inspection",
        plant_health_certificate_application=app["id"],
        code="PHI-R1",
        inspector="M. Haddad",
        inspected_on="2027-03-03",
        sample_count=60,
        pest_count=0,
        fee_cents=18000,
    )
    engine.transition(ACTOR, "phytosanitary_inspection", inspection["id"], "inspecting")
    engine.transition(ACTOR, "phytosanitary_inspection", inspection["id"], "passed")
    site = make(
        engine,
        "growing_site_registration",
        code="GSR-R1",
        site_name="Delta Citrus Farm",
        country="EG",
        crop="oranges",
    )
    engine.transition(ACTOR, "growing_site_registration", site["id"], "under_audit")
    treatment = make(
        engine,
        "plant_treatment_record",
        plant_health_certificate_application=app["id"],
        reference="PTR-R1",
        treatment_kind="cold",
        cost_cents=42000,
    )
    engine.transition(ACTOR, "plant_treatment_record", treatment["id"], "in_progress")
    engine.transition(ACTOR, "plant_treatment_record", treatment["id"], "completed")
    failed = make(
        engine,
        "plant_treatment_record",
        plant_health_certificate_application=app["id"],
        reference="PTR-R2",
        treatment_kind="cold",
        cost_cents=11100,
    )
    engine.transition(ACTOR, "plant_treatment_record", failed["id"], "in_progress")
    engine.transition(ACTOR, "plant_treatment_record", failed["id"], "failed")
    interception = make(
        engine,
        "pest_interception_record",
        phytosanitary_inspection=inspection["id"],
        reference="PIR-R1",
        pest_name="Ceratitis capitata",
        life_stage="larva",
        specimens=3,
        treatment_cents=25000,
    )
    engine.transition(ACTOR, "pest_interception_record", interception["id"], "identified")
    engine.transition(ACTOR, "pest_interception_record", interception["id"], "treated")
    passport = make(
        engine,
        "plant_passport_issuance",
        growing_site_registration=site["id"],
        number="PP-R1",
        species="Citrus sinensis",
        quantity=1200,
        fee_cents=6000,
    )
    engine.transition(ACTOR, "plant_passport_issuance", passport["id"], "issued")
    voided = make(
        engine,
        "plant_passport_issuance",
        growing_site_registration=site["id"],
        number="PP-R2",
        species="Citrus sinensis",
        quantity=10,
        fee_cents=77700,
    )
    engine.transition(ACTOR, "plant_passport_issuance", voided["id"], "voided")
    mark = make(
        engine,
        "wood_packaging_mark",
        code="WPM-R1",
        producer_name="Delta Timber Co",
        treatment_kind="heat",
        stamp_code="EG-118-HT",
        pallets_count=500,
        licence_fee_cents=30000,
    )
    engine.transition(ACTOR, "wood_packaging_mark", mark["id"], "approved")
    engine.transition(ACTOR, "wood_packaging_mark", mark["id"], "active")
    make(
        engine,
        "plant_health_noncompliance",
        plant_health_certificate_application=app["id"],
        reference="PHN-R1",
        notice_kind="pest_finding",
        penalty_cents=50000,
    )
    assert REGISTRY["plant-health-pipeline"](engine, ACTOR) == {
        "applications_by_state": {"draft": 1, "submitted": 1},
        "inspections_by_state": {"passed": 1},
        "sites_by_state": {"under_audit": 1},
    }
    assert REGISTRY["plant-health-inspection-outcomes"](engine, ACTOR) == {
        "treatment_cost_cents_by_kind": {"cold": 42000},
        "passed_inspection_totals": {"fee_cents": 18000, "sample_count": 60},
        "interception_totals": {"specimens": 3, "treatment_cents": 25000},
    }
    assert REGISTRY["plant-health-registration"](engine, ACTOR) == {
        "passport_fees_cents_by_species": {"Citrus sinensis": 6000},
        "active_mark_totals": {"pallets_count": 500, "licence_fee_cents": 30000},
        "penalty": 50000,
        "penalty_known": 1,
    }
