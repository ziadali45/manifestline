"""End-to-end CLI refusals and recovery: marine2 positions, checks, search."""

import json
from pathlib import Path
from typing import Any

import pytest

from conftest import cli_create_args
from manifestline.cli import main

Capsys = pytest.CaptureFixture[str]

MARINE2_CHECKS = {
    "offshore-standby-disputed",
    "tow-wires-failed",
    "towage-invoices-overdue",
    "pilot-incidents-escalated",
    "empty-lease-returns-rejected",
    "pallet-accounts-suspended",
    "pallet-losses-open",
    "hazmat-package-checks-failed",
    "dg-emergencies-open",
    "transit-seals-broken",
    "transit-debts-open",
    "ftz-licences-expired",
    "ftz-inventory-discrepancies",
    "ballast-samples-non-compliant",
    "crew-medicals-expired",
    "defence-routes-blocked",
}


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "marine4.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def _json(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().out)


def _error(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().err)


def _seed(db: str, capsys: Capsys, entity: str, spec: str) -> dict[str, Any]:
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    assert run(db, "--json", *cli_create_args(entity, **fields)) == 0, entity
    return _json(capsys)


def _move(db: str, capsys: Capsys, entity: str, record_id: str, *targets: str) -> None:
    for target in targets:
        assert run(db, "--json", "entity", "transition", entity, record_id, target) == 0
        assert _json(capsys)["state"] == target


def _position(db: str, capsys: Capsys, name: str, record_id: str) -> Any:
    assert run(db, "--json", "service", name, record_id) == 0, name
    return _json(capsys)


def _analytics(db: str, capsys: Capsys, name: str) -> Any:
    assert run(db, "--json", "analytics", name) == 0, name
    return _json(capsys)


def test_unknown_position_ids_refused_then_ftz_position(db: str, capsys: Capsys) -> None:
    cases = [
        ("offshore-supply-run-position", "offshore_supply_run-999999"),
        ("towage-job-position", "towage_job-999999"),
        ("defence-consignment-position", "defence_consignment-999999"),
    ]
    for name, record_id in cases:
        assert run(db, "--json", "service", name, record_id) == 2, name
        entity = record_id.rsplit("-", 1)[0]
        assert _error(capsys) == {
            "error": "not_found",
            "message": f"{entity} {record_id} not found",
        }
    parent = _seed(
        db,
        capsys,
        "ftz_admission",
        "reference=FTZ-MAR4-101|zone_name=Jebel Ali South|"
        "goods_description=Consumer electronics|package_count=800|"
        "customs_value_cents=96000.00|admitted_on=2027-09-01",
    )
    adm = "ftz_admission=ftz_admission-000001|"
    withdrawal = _seed(
        db,
        capsys,
        "ftz_withdrawal_order",
        adm + "code=FTW-101|destination=re_export|package_count=300|duty_cents=5400.00",
    )
    _move(db, capsys, "ftz_withdrawal_order", withdrawal["id"], "declared", "released", "exported")
    count = _seed(
        db,
        capsys,
        "ftz_inventory_count",
        adm + "code=FTI-101|counted_packages=793|variance_packages=7",
    )
    _move(db, capsys, "ftz_inventory_count", count["id"], "counting", "discrepancy")
    licence = _seed(
        db,
        capsys,
        "ftz_operator_licence",
        adm + "code=FTO-101|"
        "operator_name=South Zone Logistics|warehouse_sqm=4200|"
        "expires_on=2028-01-31",
    )
    _move(db, capsys, "ftz_operator_licence", licence["id"], "granted")
    assert _position(db, capsys, "ftz-admission-position", parent["id"]) == {
        "reference": "FTZ-MAR4-101",
        "zone_name": "Jebel Ali South",
        "admitted_packages": 800,
        "exported_packages": 300,
        "remaining_packages": 500,
        "withdrawal_bp": 3750,
        "variance_packages": 7,
        "earliest_licence_expiry_on": "2028-01-31",
    }
    assert _analytics(db, capsys, "free-trade-zone-health") == {
        "admissions_by_state": {"notified": 1},
        "admissions_by_zone": {"Jebel Ali South": 1},
        "stored_packages": 800,
        "customs_value_cents": 9_600_000,
        "exported_packages": 300,
        "export_duty_cents": 540_000,
        "exports_by_destination": {"re_export": 300},
        "variance_packages": 7,
        "licences_by_state": {"granted": 1},
    }


def test_invalid_ballast_transition_refused_then_recovered(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "ballast_water_plan",
        "reference=BW-MAR4-202|vessel_name=MV Treatment Star|method=d2_treatment|"
        "tank_count=14|capacity_cbm=12000|approved_on=2027-09-03",
    )
    assert run(db, "entity", "transition", "ballast_water_plan", parent["id"], "in_force") == 2
    assert _error(capsys) == {
        "error": "invalid_transition",
        "message": "ballast_water_plan cannot move drafted -> in_force",
    }
    assert run(db, "entity", "transition", "ballast_water_plan", parent["id"], "sailing") == 2
    assert _error(capsys) == {
        "error": "bad_value",
        "message": "ballast_water_plan has no state 'sailing'",
    }
    _move(db, capsys, "ballast_water_plan", parent["id"], "approved", "in_force")
    plan = "ballast_water_plan=ballast_water_plan-000001|"
    done = _seed(
        db,
        capsys,
        "ballast_treatment_run",
        plan + "code=BTR-202|system_type=uv|"
        "volume_cbm=8500|energy_kwh=1240|treatment_cents=11900.00",
    )
    _move(db, capsys, "ballast_treatment_run", done["id"], "treating", "completed")
    failed = _seed(
        db,
        capsys,
        "ballast_treatment_run",
        plan + "code=BTR-203|system_type=ozone|volume_cbm=600|treatment_cents=840.00",
    )
    _move(db, capsys, "ballast_treatment_run", failed["id"], "treating", "failed")
    good = _seed(db, capsys, "ballast_sampling_record", plan + "code=BSR-202|tank_name=No 3 DB")
    _move(db, capsys, "ballast_sampling_record", good["id"], "sampled", "analysed", "compliant")
    bad = _seed(db, capsys, "ballast_sampling_record", plan + "code=BSR-203|tank_name=No 4 DB")
    _move(db, capsys, "ballast_sampling_record", bad["id"], "sampled", "analysed", "non_compliant")
    discharge = _seed(
        db,
        capsys,
        "ballast_discharge_log",
        plan + "code=BDL-202|port_name=Singapore|volume_cbm=8200",
    )
    _move(db, capsys, "ballast_discharge_log", discharge["id"], "discharging", "completed")
    tank = _seed(
        db,
        capsys,
        "ballast_tank_inspection",
        plan + "code=BTI-202|tank_name=No 4 DB|coating_condition=poor|defect_count=6",
    )
    _move(db, capsys, "ballast_tank_inspection", tank["id"], "inspected", "defective")
    assert _position(db, capsys, "ballast-water-plan-position", parent["id"]) == {
        "reference": "BW-MAR4-202",
        "method": "d2_treatment",
        "completed_treatments": 1,
        "failed_treatments": 1,
        "treated_volume_cbm": 8500,
        "compliance_bp": 5000,
        "discharged_volume_cbm": 8200,
        "defective_tanks": 1,
    }
    assert _analytics(db, capsys, "ballast-water-health") == {
        "plans_by_state": {"in_force": 1},
        "plans_by_method": {"d2_treatment": 1},
        "capacity_cbm": 12000,
        "treatments_by_state": {"completed": 1, "failed": 1},
        "treated_volume_cbm": 8500,
        "treatment_cents": 1_190_000,
        "volume_by_system_type": {"uv": 8500},
        "samples_by_state": {"compliant": 1, "non_compliant": 1},
        "compliance_bp": 5000,
    }


def test_duplicate_crew_reference_refused_then_position(db: str, capsys: Capsys) -> None:
    spec = (
        "reference=CC-MAR4-303|vessel_name=MV Crew Star|port_name=Manila|"
        "joining_count=14|leaving_count=12|agency_cents=1850.00|change_on=2027-09-05"
    )
    parent = _seed(db, capsys, "crew_change_request", spec)
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    assert run(db, *cli_create_args("crew_change_request", **fields)) == 2
    error = _error(capsys)
    assert error["error"] == "unique_violation"
    assert error["message"].startswith("crew_change_request: ")
    req = "crew_change_request=crew_change_request-000001|"
    granted = _seed(
        db,
        capsys,
        "crew_visa_application",
        req + "code=CVA-303|seafarer_name=A. Santos|nationality=PH|visa_type=transit",
    )
    _move(db, capsys, "crew_visa_application", granted["id"], "submitted", "granted")
    refused = _seed(
        db,
        capsys,
        "crew_visa_application",
        req + "code=CVA-304|seafarer_name=B. Reyes|nationality=PH|visa_type=shore_pass",
    )
    _move(db, capsys, "crew_visa_application", refused["id"], "submitted", "refused")
    travel = _seed(
        db,
        capsys,
        "crew_travel_order",
        req + "code=CTO-303|mode=flight|passenger_count=14|fare_cents=8680.00",
    )
    _move(db, capsys, "crew_travel_order", travel["id"], "ticketed", "travelled")
    fit = _seed(
        db,
        capsys,
        "crew_medical_certificate",
        req + "code=CMC-303|seafarer_name=A. Santos|clinic_name=Port Clinic|expires_on=2028-09-05",
    )
    _move(db, capsys, "crew_medical_certificate", fit["id"], "examined", "fit")
    unfit = _seed(
        db,
        capsys,
        "crew_medical_certificate",
        req + "code=CMC-304|seafarer_name=B. Reyes|clinic_name=Port Clinic",
    )
    _move(db, capsys, "crew_medical_certificate", unfit["id"], "examined", "unfit")
    signoff = _seed(
        db,
        capsys,
        "crew_sign_off_record",
        req + "code=CSO-303|seafarer_name=C. Cruz|rank_name=Able Seaman|balance_cents=420.00",
    )
    _move(db, capsys, "crew_sign_off_record", signoff["id"], "cleared", "signed_off", "repatriated")
    assert _position(db, capsys, "crew-change-request-position", parent["id"]) == {
        "reference": "CC-MAR4-303",
        "port_name": "Manila",
        "joining_count": 14,
        "visa_grant_bp": 5000,
        "travelled_passengers": 14,
        "fit_medicals": 1,
        "unfit_medicals": 1,
        "repatriation_balance_cents": 42_000,
    }
    assert _analytics(db, capsys, "crew-change-health") == {
        "requests_by_state": {"requested": 1},
        "requests_by_port": {"Manila": 1},
        "joining_count": 14,
        "leaving_count": 12,
        "visas_by_state": {"granted": 1, "refused": 1},
        "visa_grant_bp": 5000,
        "travelled_passengers": 14,
        "fare_by_mode": {"flight": 868_000},
        "medicals_by_state": {"fit": 1, "unfit": 1},
    }


def test_marine2_checks_listed_and_run(db: str, capsys: Capsys) -> None:
    assert run(db, "check", "list") == 0
    assert MARINE2_CHECKS <= set(capsys.readouterr().out.splitlines())
    account = _seed(
        db,
        capsys,
        "pallet_pool_account",
        "reference=PP-MAR4-404|customer_name=Suspended Foods|pallet_kind=plastic|"
        "balance_count=40|opened_on=2027-09-07",
    )
    _move(db, capsys, "pallet_pool_account", account["id"], "active", "suspended")
    _seed(
        db,
        capsys,
        "pallet_loss_claim",
        "pallet_pool_account=pallet_pool_account-000001|reference=PLC-404|"
        "lost_count=9|claim_cents=162.00",
    )
    _seed(
        db,
        capsys,
        "towage_job",
        "reference=TW-MAR4-404|vessel_name=MV Late Payer|tug_name=MT Prompt|"
        "tow_kind=coastal|tow_on=2027-09-08",
    )
    invoice = _seed(
        db,
        capsys,
        "towage_invoice_line",
        "towage_job=towage_job-000001|reference=TWI-404|description=Coastal tow|"
        "amount_cents=6400.00|due_on=2027-09-20",
    )
    _move(db, capsys, "towage_invoice_line", invoice["id"], "issued")
    assert (
        run(db, "--json", "check", "run", "pallet-accounts-suspended", "--today", "2027-09-10") == 1
    )
    assert _json(capsys) == [
        {
            "check": "pallet-accounts-suspended",
            "entity": "pallet_pool_account",
            "id": "pallet_pool_account-000001",
            "detail": "pallet pool account PP-MAR4-404 suspended",
        }
    ]
    assert run(db, "--json", "check", "run", "pallet-losses-open", "--today", "2027-09-10") == 1
    assert _json(capsys) == [
        {
            "check": "pallet-losses-open",
            "entity": "pallet_loss_claim",
            "id": "pallet_loss_claim-000001",
            "detail": "pallet loss claim PLC-404 still raised",
        }
    ]
    assert (
        run(db, "--json", "check", "run", "towage-invoices-overdue", "--today", "2027-10-01") == 1
    )
    assert _json(capsys) == [
        {
            "check": "towage-invoices-overdue",
            "entity": "towage_invoice_line",
            "id": "towage_invoice_line-000001",
            "detail": "towage invoice TWI-404 overdue since 2027-09-20",
        }
    ]
    assert run(db, "check", "run", "transit-seals-broken", "--today", "2027-10-01") == 0
    assert capsys.readouterr().out.strip() == "clean"


def test_search_and_diary_over_marine2_parents(db: str, capsys: Capsys) -> None:
    _seed(
        db,
        capsys,
        "towage_job",
        "reference=TW-MAR4-505|vessel_name=MV Diary Harbour|tug_name=MT Index|"
        "tow_kind=escort|tow_on=2027-09-12",
    )
    _seed(
        db,
        capsys,
        "pilotage_assignment",
        "reference=PL-MAR4-505|vessel_name=MV Diary Channel|pilot_name=K. Osei|"
        "port_name=Antwerp|pilot_on=2027-09-14",
    )
    assert run(db, "--json", "search", "Diary Harbour") == 0
    found = _json(capsys)
    assert (found["total"], found["results"]["towage_job"]["total"]) == (1, 1)
    assert found["results"]["towage_job"]["records"][0]["reference"] == "TW-MAR4-505"
    assert run(db, "--json", "search", "no-such-tug-xyz") == 1
    assert _json(capsys) == {"query": "no-such-tug-xyz", "total": 0, "results": {}}
    assert run(db, "--json", "diary", "--today", "2027-09-10", "--horizon-days", "7") == 0
    assert _json(capsys) == [
        {
            "entity": "towage_job",
            "id": "towage_job-000001",
            "state": "booked",
            "due": "2027-09-12",
            "overdue": False,
        },
        {
            "entity": "pilotage_assignment",
            "id": "pilotage_assignment-000001",
            "state": "requested",
            "due": "2027-09-14",
            "overdue": False,
        },
    ]
    assert run(db, "--json", "diary", "--today", "2027-09-13", "--horizon-days", "0") == 0
    assert _json(capsys) == [
        {
            "entity": "towage_job",
            "id": "towage_job-000001",
            "state": "booked",
            "due": "2027-09-12",
            "overdue": True,
        }
    ]


def test_invalid_values_refused_then_valid_hazmat(db: str, capsys: Capsys) -> None:
    base = {"reference": "HZ-MAR4-606", "hazard_class": "toxic", "un_number": "UN2810"}
    bad_enum = {**base, "hazard_class": "radioactive"}
    assert run(db, *cli_create_args("hazmat_consignment", **bad_enum)) == 2
    assert _error(capsys) == {
        "error": "bad_value",
        "message": "hazmat_consignment.hazard_class must be one of explosives, gases, "
        "flammable, oxidising, toxic, corrosive, misc",
    }
    missing = {key: value for key, value in base.items() if key != "un_number"}
    assert run(db, *cli_create_args("hazmat_consignment", **missing)) == 2
    assert _error(capsys) == {
        "error": "missing_field",
        "message": "hazmat_consignment.un_number is required",
    }
    fractional = {**base, "freight_cents": "10.001"}
    assert run(db, *cli_create_args("hazmat_consignment", **fractional)) == 2
    assert _error(capsys) == {"error": "bad_value", "message": "fractional cents refused: '10.001'"}
    assert (
        run(
            db,
            *cli_create_args(
                "towage_job",
                reference="TW-MAR4-606",
                vessel_name="MV Negative",
                tug_name="MT Zero",
                tow_kind="harbour",
                bollard_pull_tonnes="-1",
            ),
        )
        == 2
    )
    assert _error(capsys) == {
        "error": "bad_value",
        "message": "towage_job.bollard_pull_tonnes must be >= 0",
    }
    row = _seed(
        db,
        capsys,
        "hazmat_consignment",
        "reference=HZ-MAR4-606|hazard_class=toxic|un_number=UN2810|"
        "net_mass_grams=4200000|freight_cents=3800.00",
    )
    assert (row["id"], row["state"], row["freight_cents"]) == (
        "hazmat_consignment-000001",
        "declared",
        380_000,
    )
    assert _position(db, capsys, "hazmat-consignment-position", row["id"]) == {
        "reference": "HZ-MAR4-606",
        "hazard_class": "toxic",
        "pass_bp": None,
        "decided_packages": 0,
        "decided_defects": 0,
        "rejected_acceptances": 0,
        "open_emergencies": 0,
        "open_cleanup_cents": 0,
    }


def test_unknown_reference_and_entity_refused_then_recovered(db: str, capsys: Capsys) -> None:
    assert (
        run(
            db,
            *cli_create_args(
                "pallet_issue",
                pallet_pool_account="pallet_pool_account-999999",
                code="PI-MAR4-707",
                issued_count="25",
            ),
        )
        == 2
    )
    assert _error(capsys) == {
        "error": "unknown_reference",
        "message": "pallet_pool_account 'pallet_pool_account-999999' does not exist",
    }
    assert run(db, *cli_create_args("harbour_master", reference="HM-MAR4-707")) == 2
    assert _error(capsys) == {
        "error": "unknown_entity",
        "message": "unknown entity: 'harbour_master'",
    }
    account = _seed(
        db,
        capsys,
        "pallet_pool_account",
        "reference=PP-MAR4-707|customer_name=Recovered Retail|pallet_kind=half|"
        "balance_count=25|opened_on=2027-09-16",
    )
    issue = _seed(
        db,
        capsys,
        "pallet_issue",
        "pallet_pool_account=pallet_pool_account-000001|code=PI-MAR4-707|"
        "issued_count=25|depot_name=Leeds Pool",
    )
    _move(db, capsys, "pallet_issue", issue["id"], "issued", "in_transit", "delivered")
    assert _position(db, capsys, "pallet-pool-account-position", account["id"]) == {
        "reference": "PP-MAR4-707",
        "pallet_kind": "half",
        "delivered_pallets": 25,
        "credited_returns": 0,
        "net_outstanding": 25,
        "return_bp": 0,
        "loss_pallets": 0,
        "outstanding_hire_cents": 0,
    }
    assert run(db, "--json", "entity", "list", "pallet_issue", "--state", "delivered") == 0
    listed = _json(capsys)
    assert listed["total"] == 1
    assert [item["code"] for item in listed["records"]] == ["PI-MAR4-707"]
