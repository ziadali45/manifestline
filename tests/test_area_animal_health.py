"""Outcome tests for the animal_health catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_animal_health import REGISTRY


def test_animal_health_certificate_application_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "animal_health_certificate_application",
        {
            "reference": "AHC-100",
            "species": "cattle",
            "animal_count": 40,
            "origin_country": "EG",
            "destination_country": "SA",
            "fee_cents": 25000,
            "applied_on": "2027-03-01",
        },
        invalid="certified",
        valid="submitted",
        duplicate=True,
    )


def test_veterinary_inspection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "veterinary_inspection",
        {
            "code": "VET-31",
            "veterinarian": "Dr. L. Farouk",
            "inspected_on": "2027-03-03",
            "animals_examined": 40,
            "findings_count": 0,
            "fee_cents": 32000,
        },
        invalid="passed",
        valid="examining",
        duplicate=True,
    )


def test_animal_quarantine_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "animal_quarantine_record",
        {
            "reference": "AQR-9",
            "facility_name": "Alexandria Quarantine Station",
            "admitted_on": "2027-03-04",
            "quarantine_days": 21,
            "daily_rate_cents": 6000,
            "total_cents": 126000,
        },
        invalid="in_quarantine",
        valid="admitted",
        duplicate=True,
    )


def test_disease_test_result_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "disease_test_result",
        {
            "reference": "DTR-44",
            "disease": "brucellosis",
            "sample_count": 40,
            "positive_count": 0,
            "lab_fee_cents": 28000,
            "tested_on": "2027-03-03",
        },
        invalid="reported",
        valid="at_lab",
        duplicate=True,
    )


def test_vaccination_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vaccination_record",
        {
            "reference": "VAC-17",
            "vaccine_name": "FMD vaccine, O strain",
            "batch_code": "FMD-2027-08",
            "animals_vaccinated": 40,
            "cost_cents": 16000,
            "vaccinated_on": "2027-02-20",
            "booster_due_on": "2027-08-20",
        },
        invalid="certified",
        valid="administered",
        duplicate=True,
    )


def test_livestock_movement_permit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "livestock_movement_permit",
        {
            "reference": "LMP-2027-061",
            "species": "cattle",
            "head_count": 40,
            "from_place": "Beheira farm",
            "to_place": "Alexandria port",
            "permit_fee_cents": 9000,
            "valid_from": "2027-03-05",
            "valid_until": "2027-03-12",
        },
        invalid="active",
        valid="approved",
        duplicate=True,
    )


def test_animal_welfare_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "animal_welfare_check",
        {
            "code": "AWC-12",
            "checker": "R. Adel",
            "checked_on": "2027-03-05",
            "journey_hours": 9,
            "rest_stops": 2,
            "score_bp": 9200,
            "fee_cents": 14000,
        },
        invalid="passed",
        valid="checking",
        duplicate=True,
    )


def test_disease_outbreak_notification_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "disease_outbreak_notification",
        {
            "reference": "DON-3",
            "disease": "lumpy_skin",
            "region": "Beheira",
            "authority": "Veterinary Authority",
            "affected_count": 6,
            "response_cents": 95000,
            "notified_on": "2027-03-06",
        },
        invalid="under_control",
        valid="notified",
        duplicate=True,
    )


def test_animal_health_reports_exact(engine: Engine) -> None:
    app = make(
        engine,
        "animal_health_certificate_application",
        reference="AHC-R1",
        species="cattle",
        animal_count=40,
        origin_country="EG",
        destination_country="SA",
        fee_cents=25000,
    )
    other = make(
        engine,
        "animal_health_certificate_application",
        reference="AHC-R2",
        species="sheep",
        animal_count=120,
        origin_country="EG",
        destination_country="JO",
        fee_cents=18000,
    )
    engine.transition(ACTOR, "animal_health_certificate_application", other["id"], "submitted")
    inspection = make(
        engine,
        "veterinary_inspection",
        animal_health_certificate_application=app["id"],
        code="VET-R1",
        veterinarian="Dr. L. Farouk",
        inspected_on="2027-03-03",
        animals_examined=40,
        findings_count=0,
        fee_cents=32000,
    )
    engine.transition(ACTOR, "veterinary_inspection", inspection["id"], "examining")
    engine.transition(ACTOR, "veterinary_inspection", inspection["id"], "passed")
    permit = make(
        engine,
        "livestock_movement_permit",
        reference="LMP-R1",
        species="cattle",
        head_count=40,
        from_place="Beheira farm",
        to_place="Alexandria port",
        permit_fee_cents=9000,
    )
    engine.transition(ACTOR, "livestock_movement_permit", permit["id"], "approved")
    engine.transition(ACTOR, "livestock_movement_permit", permit["id"], "active")
    revoked = make(
        engine,
        "livestock_movement_permit",
        reference="LMP-R2",
        species="cattle",
        head_count=10,
        from_place="Beheira farm",
        to_place="Alexandria port",
        permit_fee_cents=77700,
    )
    engine.transition(ACTOR, "livestock_movement_permit", revoked["id"], "revoked")
    result = make(
        engine,
        "disease_test_result",
        animal_health_certificate_application=app["id"],
        reference="DTR-R1",
        disease="brucellosis",
        sample_count=40,
        positive_count=0,
        lab_fee_cents=28000,
    )
    engine.transition(ACTOR, "disease_test_result", result["id"], "at_lab")
    engine.transition(ACTOR, "disease_test_result", result["id"], "reported")
    make(
        engine,
        "disease_test_result",
        animal_health_certificate_application=app["id"],
        reference="DTR-R2",
        disease="brucellosis",
        sample_count=5,
        positive_count=0,
        lab_fee_cents=11100,
    )
    vaccination = make(
        engine,
        "vaccination_record",
        animal_health_certificate_application=app["id"],
        reference="VAC-R1",
        vaccine_name="FMD vaccine, O strain",
        batch_code="FMD-2027-08",
        animals_vaccinated=40,
        cost_cents=16000,
    )
    engine.transition(ACTOR, "vaccination_record", vaccination["id"], "administered")
    engine.transition(ACTOR, "vaccination_record", vaccination["id"], "certified")
    welfare = make(
        engine,
        "animal_welfare_check",
        animal_health_certificate_application=app["id"],
        code="AWC-R1",
        checker="R. Adel",
        journey_hours=9,
        rest_stops=2,
        fee_cents=14000,
    )
    engine.transition(ACTOR, "animal_welfare_check", welfare["id"], "checking")
    engine.transition(ACTOR, "animal_welfare_check", welfare["id"], "passed")
    quarantine = make(
        engine,
        "animal_quarantine_record",
        animal_health_certificate_application=app["id"],
        reference="AQR-R1",
        facility_name="Alexandria Quarantine Station",
        quarantine_days=21,
        daily_rate_cents=6000,
        total_cents=126000,
    )
    engine.transition(ACTOR, "animal_quarantine_record", quarantine["id"], "admitted")
    assert REGISTRY["animal-health-pipeline"](engine, ACTOR) == {
        "applications_by_state": {"draft": 1, "submitted": 1},
        "inspections_by_state": {"passed": 1},
        "permits_by_state": {"active": 1, "revoked": 1},
    }
    assert REGISTRY["animal-health-testing"](engine, ACTOR) == {
        "tests_by_disease": {"brucellosis": 2},
        "lab_fees_cents_by_disease": {"brucellosis": 28000},
        "vaccination_totals": {"animals_vaccinated": 40, "cost_cents": 16000},
    }
    assert REGISTRY["animal-health-movement"](engine, ACTOR) == {
        "permit_fees_cents_by_species": {"cattle": 9000},
        "passed_welfare_totals": {"journey_hours": 9, "rest_stops": 2},
        "quarantine_total": 126000,
        "quarantine_total_known": 1,
    }
