"""End-to-end CLI scenarios: inland, short-sea, ro-ro and intermodal."""

import json
from pathlib import Path
from typing import Any

import pytest

from conftest import cli_create_args
from manifestline.cli import main

Capsys = pytest.CaptureFixture[str]


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "marine.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def _json(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().out)


def _create(db: str, capsys: Capsys, entity: str, **fields: str) -> dict[str, Any]:
    assert run(db, "--json", *cli_create_args(entity, **fields)) == 0
    return _json(capsys)


def _reports(db: str, capsys: Capsys, expected: dict[str, Any]) -> None:
    for name, payload in expected.items():
        assert run(db, "report", "run", name) == 0, name
        assert _json(capsys) == payload, name


def _lifecycle(
    db: str,
    capsys: Capsys,
    entity: str,
    fields: dict[str, str],
    target: str,
    checks: dict[str, Any],
    reports: dict[str, Any],
) -> None:
    """Create, check exact fields, transition, get, list and run reports."""
    row = _create(db, capsys, entity, **fields)
    assert row["id"] == f"{entity}-000001"
    assert {key: row[key] for key in checks} == checks
    assert run(db, "--json", "entity", "transition", entity, row["id"], target) == 0
    assert _json(capsys)["state"] == target
    assert run(db, "--json", "entity", "get", entity, row["id"]) == 0
    fetched = _json(capsys)
    assert (fetched["reference"], fetched["state"]) == (fields["reference"], target)
    assert run(db, "--json", "entity", "list", entity, "--state", target) == 0
    listed = _json(capsys)
    assert listed["total"] == 1
    assert [item["reference"] for item in listed["records"]] == [fields["reference"]]
    _reports(db, capsys, reports)


def _calc(db: str, capsys: Capsys, name: str, params: str, expected: int) -> None:
    sets = [item for pair in params.split() for item in ("--set", pair)]
    assert run(db, "--json", "calc", "run", name, *sets) == 0, name
    assert _json(capsys) == {"calculator": name, "result": expected}, name


def test_barge_voyage_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "barge_voyage",
        {
            "reference": "BV-MAR-101",
            "waterway": "Rhine-Main",
            "origin_terminal": "Duisburg Ruhrort",
            "destination_terminal": "Wurzburg Mainkai",
            "cargo_tonnes": "1725",
            "freight_cents": "26350.75",
            "departs_on": "2027-05-04",
        },
        "loading",
        {"state": "planned", "cargo_tonnes": 1725, "freight_cents": 2_635_075},
        {
            "inland-waterway-pipeline": {
                "voyages_by_state": {"loading": 1},
                "lock_transits_by_state": {},
                "port_calls_by_state": {},
            },
            "inland-waterway-freight-by-waterway": {
                "freight_cents_by_waterway": {"Rhine-Main": 2_635_075},
                "freight_total_cents": 2_635_075,
                "freight_known": 1,
            },
            "inland-waterway-transit-costs": {
                "cleared_lock_totals": {"lock_fee_cents": 0, "waiting_minutes": 0},
                "toll_cents_by_state": {},
            },
        },
    )


def test_short_sea_sailing_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "short_sea_sailing",
        {
            "reference": "SS-MAR-202",
            "route_name": "Alexandria-Limassol",
            "vessel_name": "MV Cedar Wave",
            "teu_capacity": "640",
            "freight_cents": "91800.50",
            "sails_on": "2027-05-09",
        },
        "loading",
        {"state": "scheduled", "teu_capacity": 640, "freight_cents": 9_180_050},
        {
            "short-sea-pipeline": {
                "sailings_by_state": {"loading": 1},
                "slots_by_state": {},
                "manifests_by_type": {},
            },
            "short-sea-freight-by-route": {
                "freight_cents_by_route": {"Alexandria-Limassol": 9_180_050},
                "freight_total_cents": 9_180_050,
                "freight_known": 1,
            },
            "short-sea-call-costs": {
                "departed_call_totals": {"call_cost_cents": 0, "dwell_hours": 0},
                "connection_penalty_cents_by_state": {},
            },
        },
    )


def test_ferry_sailing_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "ferry_sailing",
        {
            "reference": "RF-MAR-303",
            "route_name": "Dover-Calais",
            "vessel_name": "MV Channel Lark",
            "lane_metres": "1850",
            "freight_cents": "47250.25",
            "sails_on": "2027-05-11",
        },
        "boarding",
        {"state": "scheduled", "lane_metres": 1850, "freight_cents": 4_725_025},
        {
            "ro-ro-ferry-pipeline": {
                "sailings_by_state": {"boarding": 1},
                "vehicle_bookings_by_type": {},
                "delay_notices_by_cause": {},
            },
            "ro-ro-ferry-fares-by-route": {
                "freight_cents_by_route": {"Dover-Calais": 4_725_025},
                "freight_total_cents": 4_725_025,
                "freight_known": 1,
            },
            "ro-ro-ferry-deck-costs": {
                "completed_ramp_totals": {"service_cents": 0, "vehicles_loaded": 0},
                "delay_compensation_cents_by_state": {},
            },
        },
    )


def test_intermodal_journey_lifecycle_and_reports(db: str, capsys: Capsys) -> None:
    _lifecycle(
        db,
        capsys,
        "intermodal_journey",
        {
            "reference": "IM-MAR-404",
            "origin_terminal": "Hamburg Billwerder",
            "destination_terminal": "Munich Riem",
            "mode_sequence": "rail-road",
            "freight_cents": "12975.60",
            "starts_on": "2027-05-13",
        },
        "booked",
        {"state": "planned", "mode_sequence": "rail-road", "freight_cents": 1_297_560},
        {
            "intermodal-pipeline": {
                "journeys_by_state": {"booked": 1},
                "transfers_by_from_mode": {},
                "delay_claims_by_mode": {},
            },
            "intermodal-freight-by-mode-sequence": {
                "freight_cents_by_mode_sequence": {"rail-road": 1_297_560},
                "freight_total_cents": 1_297_560,
                "freight_known": 1,
            },
            "intermodal-transfer-costs": {
                "transferred_lift_totals": {"lift_cents": 0, "handling_minutes": 0},
                "delay_claim_cents_by_state": {},
            },
        },
    )


def test_marine_calculators_first_batch(db: str, capsys: Capsys) -> None:
    cases = [
        ("barge-tonne-km", "tonnes=40 kilometres=250 rate_cents=3 lock_cents=12000", 42_000),
        ("short-sea-slot", "slots=120 base_cents=45000 bunker_bp=800 peak_bp=500", 6_102_000),
        ("ro-ro-lane-metres", "vehicles=18 length_mm=13600 gap_mm=400", 251_600),
        ("intermodal-lift", "lifts=26 lift_cents=8500 storage_days=3 day_cents=1200", 314_600),
        ("agency-disbursement", "port_cents=2400000 agency_bp=250 minimum_cents=75000", 75_000),
    ]
    for name, params, expected in cases:
        _calc(db, capsys, name, params, expected)


def test_marine_calculators_second_batch(db: str, capsys: Capsys) -> None:
    cases = [
        ("bunker-stem", "tonnes=85 price_cents=6200 delivery_cents=1800 levy_bp=150", 536_705),
        ("salvage-award", "salved_cents=9000000 award_bp=1250 expenses_cents=45000", 1_170_000),
        ("offshore-day-rate", "days=20 day_cents=18000 weather_bp=2000 standby_bp=5000", 324_000),
        ("towage", "bollard_pull_tonnes=65 hours=6 hour_cents=420 minimum_cents=20000", 163_800),
        ("pilotage", "gross_tonnage=4800 rate_cents=95 night_bp=2500 boarding_cents=7500", 577_500),
    ]
    for name, params, expected in cases:
        _calc(db, capsys, name, params, expected)


def test_marine_listings_search_diary_and_analytics(db: str, capsys: Capsys) -> None:
    _create(
        db,
        capsys,
        "short_sea_sailing",
        reference="SS-MAR-909",
        route_name="Genoa-Barcelona",
        vessel_name="MV Diary Wave",
        teu_capacity="512",
        freight_cents="64000.00",
        sails_on="2027-05-20",
    )
    assert run(db, "report", "list") == 0
    reports = set(capsys.readouterr().out.splitlines())
    assert {
        "inland-waterway-pipeline",
        "short-sea-pipeline",
        "ro-ro-ferry-pipeline",
        "intermodal-pipeline",
        "ship-agency-pipeline",
        "bunkering-pipeline",
        "salvage-pipeline",
    } <= reports
    assert run(db, "calc", "list") == 0
    calculators = set(capsys.readouterr().out.splitlines())
    assert {
        "barge-tonne-km",
        "short-sea-slot",
        "ro-ro-lane-metres",
        "intermodal-lift",
        "agency-disbursement",
        "bunker-stem",
        "salvage-award",
        "offshore-day-rate",
        "towage",
        "pilotage",
    } <= calculators
    assert run(db, "--json", "search", "Diary Wave") == 0
    found = _json(capsys)
    assert found["total"] == 1
    assert found["results"]["short_sea_sailing"]["records"][0]["reference"] == "SS-MAR-909"
    assert run(db, "--json", "diary", "--today", "2027-05-18", "--horizon-days", "5") == 0
    assert _json(capsys) == [
        {
            "entity": "short_sea_sailing",
            "id": "short_sea_sailing-000001",
            "state": "scheduled",
            "due": "2027-05-20",
            "overdue": False,
        }
    ]
    assert run(db, "--json", "analytics", "modal-mix") == 0
    assert _json(capsys) == {
        "reefer_bookings": {},
        "air_waybills": {},
        "rail_consignments": {},
        "haulage_orders": {},
        "terminal_calls": {},
    }
    assert run(db, "check", "run", "invoice-overpaid", "--today", "2027-05-18") == 0
    assert capsys.readouterr().out.strip() == "clean"
