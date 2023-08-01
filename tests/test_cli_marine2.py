"""End-to-end CLI scenarios: agency, bunkering, salvage and refusals."""

import json
from pathlib import Path
from typing import Any

import pytest

from conftest import SHIPPER_ARGS, cli_create_args
from manifestline.cli import main

Capsys = pytest.CaptureFixture[str]


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "marine2.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def _json(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().out)


def _create(db: str, capsys: Capsys, entity: str, **fields: str) -> dict[str, Any]:
    assert run(db, "--json", *cli_create_args(entity, **fields)) == 0
    return _json(capsys)


def _seed(db: str, capsys: Capsys, entity: str, spec: str) -> dict[str, Any]:
    """Create from a pipe-separated field=value spec (values may hold spaces)."""
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    return _create(db, capsys, entity, **fields)


def _get(db: str, capsys: Capsys, entity: str, record_id: str) -> Any:
    assert run(db, "--json", "entity", "get", entity, record_id) == 0
    return _json(capsys)


def _lifecycle(
    db: str,
    capsys: Capsys,
    entity: str,
    spec: str,
    target: str,
    checks: dict[str, Any],
    reports: dict[str, Any],
) -> None:
    """Create, check exact fields, transition, get, list and run reports."""
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    row = _create(db, capsys, entity, **fields)
    assert row["id"] == f"{entity}-000001"
    assert {key: row[key] for key in checks} == checks
    assert run(db, "--json", "entity", "transition", entity, row["id"], target) == 0
    assert _json(capsys)["state"] == target
    fetched = _get(db, capsys, entity, row["id"])
    assert (fetched["reference"], fetched["state"]) == (fields["reference"], target)
    assert run(db, "--json", "entity", "list", entity, "--state", target) == 0
    listed = _json(capsys)
    assert listed["total"] == 1
    assert [item["reference"] for item in listed["records"]] == [fields["reference"]]
    for name, payload in reports.items():
        assert run(db, "report", "run", name) == 0, name
        assert _json(capsys) == payload, name


def _pay(db: str, amount: str, paid_on: str) -> int:
    args = ["service", "record-payment", "invoice-000001", "--amount"]
    return run(db, *args, amount, "--paid-on", paid_on, "--method", "bank_transfer")


def _calc(db: str, capsys: Capsys, name: str, params: str, expected: int) -> None:
    sets = [item for pair in params.split() for item in ("--set", pair)]
    assert run(db, "--json", "calc", "run", name, *sets) == 0, name
    assert _json(capsys) == {"calculator": name, "result": expected}, name


def test_agency_port_call_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "agency_port_call",
        "reference=AP-MAR-505|vessel_name=MV Aegean Star|port_name=Piraeus|"
        "principal_name=Aegean Bulk Lines|crew_count=23|agency_fee_cents=3850.75|eta_on=2027-06-02",
        "pre_arrival",
        {"state": "nominated", "crew_count": 23, "agency_fee_cents": 385_075},
        {
            "ship-agency-pipeline": {
                "port_calls_by_state": {"pre_arrival": 1},
                "husbandry_by_type": {},
                "clearance_filings_by_type": {},
            },
            "ship-agency-fees-by-port": {
                "agency_fee_cents_by_port": {"Piraeus": 385_075},
                "agency_fee_total_cents": 385_075,
                "agency_fee_known": 1,
            },
            "ship-agency-disbursement-costs": {
                "settled_disbursement_totals": {"final_cents": 0, "voucher_count": 0},
                "husbandry_cost_cents_by_state": {},
            },
        },
    )


def test_bunker_delivery_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "bunker_delivery",
        "reference=BD-MAR-606|vessel_name=MV Suez Trader|port_name=Fujairah|fuel_grade=vlsfo|"
        "quantity_tonnes=925|total_cents=573500.40|delivery_on=2027-06-05",
        "confirmed",
        {"state": "nominated", "fuel_grade": "vlsfo", "total_cents": 57_350_040},
        {
            "bunkering-pipeline": {
                "deliveries_by_state": {"confirmed": 1},
                "deliveries_by_fuel_grade": {"vlsfo": 1},
                "quality_claims_by_type": {},
            },
            "bunkering-spend-by-fuel-grade": {
                "spend_cents_by_fuel_grade": {"vlsfo": 57_350_040},
                "spend_total_cents": 57_350_040,
                "spend_known": 1,
            },
            "bunkering-survey-costs": {
                "closed_survey_totals": {"fee_cents": 0, "variance_tonnes": 0},
                "quality_claim_cents_by_state": {},
            },
        },
    )


def test_salvage_case_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "salvage_case",
        "reference=SC-MAR-707|vessel_name=MV Coral Empress|casualty_kind=grounding|"
        "location=Red Sea reef approach|salved_value_cents=12500000.00|"
        "award_bp=12.5|reported_on=2027-06-08",
        "contracted",
        {"state": "reported", "award_bp": 1250, "salved_value_cents": 1_250_000_000},
        {
            "salvage-pipeline": {
                "cases_by_state": {"contracted": 1},
                "tugs_by_state": {},
                "containments_by_state": {},
            },
            "salvage-value-by-casualty": {
                "salved_cents_by_casualty": {"grounding": 1_250_000_000},
                "salved_total_cents": 1_250_000_000,
                "salved_known": 1,
            },
            "salvage-costs": {
                "on_station_tug_totals": {"day_rate_cents": 0, "bollard_pull_tonnes": 0},
                "security_cents_by_state": {},
            },
        },
    )


def test_marine_calculators_remaining_batch(db: str, capsys: Capsys) -> None:
    cases = [
        ("empty-reposition", "empties=140 leg_cents=38000 triangulated_bp=2500", 3_990_000),
        ("pallet-pool", "pallets=900 days=14 day_cents=35 loss_bp=200 unit_cents=4500", 522_000),
        ("dg-handling", "packages=32 class_cents=1850 segregation_bp=1200 docs_cents=2500", 68_804),
        ("transit-guarantee", "duty_cents=1200000 vat_bp=2100 guarantee_bp=10000", 1_452_000),
        ("ftz-storage", "pallets=260 weeks=6 week_cents=950 manipulation_cents=48000", 1_530_000),
        ("ballast-treatment", "volume_m3=4200 rate_cents=115 sampling_cents=60000", 543_000),
        ("crew-change", "crew=24 fare_cents=68500 hotel_cents=14200 agency_bp=800", 2_143_584),
        (
            "defence-escort",
            "vehicles=6 escort_cents=9500 insurance_bp=175 cargo_cents=800000",
            71_000,
        ),
        ("marine-utilisation", "used=735 capacity=840", 8750),
    ]
    for name, params, expected in cases:
        _calc(db, capsys, name, params, expected)


def test_marine_refusal_paths(db: str, capsys: Capsys) -> None:
    row = _seed(
        db,
        capsys,
        "ferry_sailing",
        "reference=RF-MAR-808|route_name=Holyhead-Dublin|vessel_name=MV Irish Lark",
    )
    assert run(db, "entity", "transition", "ferry_sailing", row["id"], "arrived") == 2
    error = json.loads(capsys.readouterr().err)
    assert (error["error"], error["message"]) == (
        "invalid_transition",
        "ferry_sailing cannot move scheduled -> arrived",
    )
    assert run(db, "entity", "get", "ferry_sailing", "ferry_sailing-999999") == 2
    assert json.loads(capsys.readouterr().err)["error"] == "not_found"
    assert run(db, *cli_create_args("harbour_master", reference="HM-1")) == 2
    error = json.loads(capsys.readouterr().err)
    assert (error["error"], error["message"]) == (
        "unknown_entity",
        "unknown entity: 'harbour_master'",
    )
    assert run(db, "--json", "search", "no-such-vessel-xyz") == 1
    assert _json(capsys) == {"query": "no-such-vessel-xyz", "total": 0, "results": {}}
    assert _get(db, capsys, "ferry_sailing", row["id"])["state"] == "scheduled"


def test_invoice_overpayment_refused_then_paid(db: str, capsys: Capsys) -> None:
    assert run(db, *SHIPPER_ARGS) == 0
    capsys.readouterr()
    _seed(db, capsys, "client_account", "code=ACC-MAR-9|shipper=shipper-000001|currency=USD")
    _seed(
        db,
        capsys,
        "invoice",
        "number=INV-MAR-909|client_account=client_account-000001|due_on=2027-07-01",
    )
    _seed(
        db,
        capsys,
        "invoice_line",
        "invoice=invoice-000001|description=Agency disbursements|amount_cents=1750.00",
    )
    assert run(db, "service", "issue-invoice", "invoice-000001") == 0
    capsys.readouterr()
    assert _pay(db, "1750.01", "2027-06-20") == 2
    error = json.loads(capsys.readouterr().err)
    assert (error["error"], error["message"]) == (
        "overpayment",
        "payment 175001 exceeds outstanding 175000",
    )
    assert _pay(db, "1750.00", "2027-06-21") == 0
    capsys.readouterr()
    invoice = _get(db, capsys, "invoice", "invoice-000001")
    assert (invoice["state"], invoice["total_cents"]) == ("paid", 175_000)
    assert invoice["paid_cents"] == 175_000
    assert run(db, "check", "run", "invoice-overpaid", "--today", "2027-06-22") == 0
    assert capsys.readouterr().out.strip() == "clean"


def test_search_diary_analytics_and_backup_round_trip(
    db: str, tmp_path: Path, capsys: Capsys
) -> None:
    _seed(
        db,
        capsys,
        "agency_port_call",
        "reference=AP-MAR-111|vessel_name=MV Diary Star|port_name=Valletta|"
        "principal_name=Valletta Bulk|crew_count=19|agency_fee_cents=2900.00|"
        "eta_on=2027-07-01",
    )
    _seed(
        db,
        capsys,
        "barge_voyage",
        "reference=BV-MAR-222|waterway=Danube|origin_terminal=Linz|"
        "destination_terminal=Vienna Freudenau|cargo_tonnes=980|"
        "freight_cents=15400.00|departs_on=2027-07-03",
    )
    assert run(db, "--json", "search", "Diary Star") == 0
    found = _json(capsys)
    assert (found["total"], found["results"]["agency_port_call"]["total"]) == (1, 1)
    assert found["results"]["agency_port_call"]["truncated"] is False
    assert found["results"]["agency_port_call"]["records"][0]["reference"] == "AP-MAR-111"
    assert run(db, "--json", "diary", "--today", "2027-06-28", "--horizon-days", "10") == 0
    entries = _json(capsys)
    assert [(e["entity"], e["id"], e["state"], e["due"], e["overdue"]) for e in entries] == [
        ("agency_port_call", "agency_port_call-000001", "nominated", "2027-07-01", False),
        ("barge_voyage", "barge_voyage-000001", "planned", "2027-07-03", False),
    ]
    assert run(db, "--json", "analytics", "modal-mix") == 0
    assert _json(capsys) == {
        key: {}
        for key in (
            "reefer_bookings",
            "air_waybills",
            "rail_consignments",
            "haulage_orders",
            "terminal_calls",
        )
    }
    backup_path = str(tmp_path / "marine-backup.db")
    assert run(db, "--json", "backup", "create", backup_path) == 0
    assert _json(capsys) == {"backup": backup_path}
    assert run(db, "--json", "backup", "restore", backup_path) == 0
    assert _json(capsys) == {"restored": db}
    restored = _get(db, capsys, "barge_voyage", "barge_voyage-000001")
    assert (restored["reference"], restored["state"]) == ("BV-MAR-222", "planned")
    assert restored["freight_cents"] == 1_540_000
