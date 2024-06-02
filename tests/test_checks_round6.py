"""Round-6 checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR
from manifestline import checks_round6
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# name, entity, flagged path, clean path, seed fields, exact detail, fresh date
Case = tuple[str, str, tuple[str, ...], tuple[str, ...], dict[str, Any], str, str | None]

CASES: tuple[Case, ...] = (
    (
        "canal-convoy-slots-undeparted",
        "canal_transit_convoy_slot",
        (),
        ("marshalled", "departed"),
        {"code": "CCS-1", "slot_on": "2027-05-20"},
        "canal convoy slot CCS-1 still allocated for 2027-05-20",
        "2027-06-10",
    ),
    (
        "offshore-wind-cable-pull-ins-failed",
        "offshore_wind_cable_pull_in",
        ("pulled", "terminated", "tested", "failed"),
        ("pulled", "terminated", "tested", "energised"),
        {"code": "OWC-1", "pulled_on": "2027-05-20"},
        "offshore wind cable pull-in OWC-1 failed",
        None,
    ),
    (
        "polar-ice-chart-briefings-unreviewed",
        "polar_ice_chart_briefing",
        (),
        ("reviewed", "acknowledged"),
        {"code": "PIC-1", "issued_on": "2027-05-20"},
        "polar ice chart briefing PIC-1 unreviewed since 2027-05-20",
        "2027-05-31",
    ),
    (
        "subsea-cable-jointing-failed",
        "subsea_cable_jointing",
        ("stripped", "spliced", "tested", "failed"),
        ("stripped", "spliced", "tested", "passed"),
        {"code": "SCJ-1", "jointed_on": "2027-05-20"},
        "subsea cable jointing SCJ-1 failed",
        None,
    ),
    (
        "fertilizer-silo-allocations-stale",
        "fertilizer_silo_allocation",
        ("filling", "stored"),
        ("filling", "stored", "discharging", "emptied"),
        {"code": "FSA-1", "allocated_on": "2027-04-01"},
        "fertilizer silo allocation FSA-1 still stored since 2027-04-01",
        "2027-05-20",
    ),
    (
        "livestock-consignments-quarantined",
        "livestock_consignment",
        ("loaded", "in_transit", "quarantined"),
        ("loaded", "in_transit", "delivered"),
        {"reference": "LC-1", "load_on": "2027-05-20"},
        "livestock consignment LC-1 quarantined, loaded 2027-05-20",
        None,
    ),
    (
        "resin-contamination-unresolved",
        "resin_contamination_check",
        ("inspected", "failed"),
        ("inspected", "passed"),
        {"code": "RCC-1", "checked_on": "2027-05-20"},
        "resin contamination check RCC-1 still failed since 2027-05-20",
        None,
    ),
    (
        "sugar-sampling-surveys-disputed",
        "sugar_sampling_survey",
        ("sampled", "weighed", "disputed"),
        ("sampled", "weighed", "reported"),
        {"code": "SSS-1", "surveyed_on": "2027-05-20"},
        "sugar sampling survey SSS-1 disputed",
        None,
    ),
    (
        "equine-passport-checks-pending",
        "equine_passport_check",
        (),
        ("verified", "endorsed"),
        {"code": "EPC-1", "submitted_on": "2027-05-20"},
        "equine passport check EPC-1 still submitted since 2027-05-20",
        "2027-05-31",
    ),
    (
        "floriculture-cold-rooms-quarantined",
        "floriculture_cold_room",
        ("precooled", "stored", "quarantined"),
        ("precooled", "stored", "dispatched"),
        {"code": "FCR-1", "stored_on": "2027-05-20"},
        "floriculture cold room FCR-1 quarantined, stored 2027-05-20",
        None,
    ),
    (
        "seafood-temperature-checks-failed",
        "seafood_temperature_check",
        ("probed", "failed"),
        ("probed", "passed"),
        {"code": "STC-1", "checked_on": "2027-05-20"},
        "seafood temperature check STC-1 failed",
        None,
    ),
    (
        "tyre-warranty-claims-stale",
        "tyre_warranty_claim",
        (),
        ("assessed", "approved"),
        {"code": "TWC-1", "filed_on": "2027-05-01"},
        "tyre warranty claim TWC-1 still filed since 2027-05-01",
        "2027-05-25",
    ),
    (
        "beverage-temperature-logs-alerted",
        "beverage_temperature_log",
        ("alerted",),
        ("closed",),
        {"code": "BTL-1", "recorded_on": "2027-05-20"},
        "beverage temperature log BTL-1 alerted since 2027-05-20",
        None,
    ),
    (
        "cosmetics-expiry-unresolved",
        "cosmetics_expiry_check",
        ("checked", "failed", "quarantined"),
        ("checked", "passed"),
        {"code": "CEC-1", "checked_on": "2027-05-20"},
        "cosmetics expiry check CEC-1 still quarantined since 2027-05-20",
        None,
    ),
    (
        "footwear-carton-qc-failed",
        "footwear_carton_qc",
        ("inspected", "failed"),
        ("inspected", "passed"),
        {"code": "FCQ-1", "inspected_on": "2027-05-20"},
        "footwear carton qc FCQ-1 failed",
        None,
    ),
    (
        "rail-wagon-maintenance-overdue",
        "rail_wagon_maintenance_job",
        ("in_workshop", "overdue"),
        ("in_workshop", "completed"),
        {"code": "RWM-1", "started_on": "2027-05-20"},
        "rail wagon maintenance job RWM-1 overdue since 2027-05-20",
        None,
    ),
    (
        "chassis-dispatches-unreturned",
        "chassis_pool_dispatch",
        ("released", "in_use"),
        ("released", "in_use", "returned"),
        {"code": "CPD-1", "released_on": "2027-05-01"},
        "chassis pool dispatch CPD-1 still in_use since 2027-05-01",
        "2027-05-25",
    ),
    (
        "drydock-ballast-discharges-held",
        "drydock_ballast_discharge",
        ("pumped", "treated", "held"),
        ("pumped", "treated", "discharged"),
        {"code": "DBD-1", "pumped_on": "2027-05-20"},
        "drydock ballast discharge DBD-1 held",
        None,
    ),
    (
        "inland-depot-storage-invoices-overdue",
        "inland_depot_storage_invoice",
        ("issued", "overdue"),
        ("issued", "paid"),
        {"code": "IDI-1", "issued_on": "2027-05-20"},
        "inland depot storage invoice IDI-1 overdue since 2027-05-20",
        None,
    ),
    (
        "vessel-charter-hire-statements-unpaid",
        "vessel_charter_hire_statement",
        ("issued",),
        ("issued", "paid"),
        {"code": "VCH-1", "issued_on": "2027-04-01"},
        "vessel charter hire statement VCH-1 unpaid since 2027-04-01",
        "2027-05-20",
    ),
    (
        "lng-storage-tanks-stale",
        "lng_storage_tank",
        ("filling", "holding", "maintenance"),
        ("filling", "holding", "emptying", "available"),
        {"code": "LST-1", "gauged_on": "2027-05-01"},
        "lng storage tank LST-1 still maintenance since 2027-05-01",
        "2027-05-25",
    ),
    (
        "oil-spill-incidents-stale",
        "oil_spill_incident",
        (),
        ("contained", "recovering", "cleaned", "closed"),
        {"reference": "OSI-1", "reported_on": "2027-05-20"},
        "oil spill incident OSI-1 still reported since 2027-05-20",
        "2027-05-31",
    ),
    (
        "port-state-inspections-detained",
        "port_state_inspection",
        ("boarded", "inspected", "detained"),
        ("boarded", "inspected", "cleared"),
        {"reference": "PSI-1", "inspected_on": "2027-05-20"},
        "port state inspection PSI-1 detained on 2027-05-20",
        None,
    ),
    (
        "shore-power-faults-escalated",
        "shore_power_fault_report",
        ("diagnosed", "escalated"),
        ("diagnosed", "repaired", "closed"),
        {"code": "SPF-1", "reported_on": "2027-05-20"},
        "shore power fault report SPF-1 escalated",
        None,
    ),
)


def _seed(seed: Any, engine: Engine, entity: str, states: tuple[str, ...], **fields: Any) -> dict:
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_round6.REGISTRY[name](engine, ACTOR, TODAY)


def _variant(fields: dict[str, Any], suffix: str, fresh_on: str | None = None) -> dict[str, Any]:
    variant = dict(fields)
    identifier = "code" if "code" in variant else "reference"
    variant[identifier] = f"{variant[identifier]}{suffix}"
    if fresh_on is not None:
        date_field = next(key for key in variant if key.endswith("_on"))
        variant[date_field] = fresh_on
    return variant


def _run_cases(engine: Engine, seed: Any, cases: tuple[Case, ...]) -> None:
    for name, entity, flagged, clean, fields, detail, fresh_on in cases:
        row = _seed(seed, engine, entity, flagged, **fields)
        _seed(seed, engine, entity, clean, **_variant(fields, "-C"))
        if fresh_on is not None:
            _seed(seed, engine, entity, flagged, **_variant(fields, "-F", fresh_on))
        assert _findings(engine, name) == [
            {"check": name, "entity": entity, "id": row["id"], "detail": detail}
        ]


def test_canal_offshore_polar_subsea_checks(engine: Engine, seed) -> None:
    _run_cases(engine, seed, CASES[0:4])


def test_fertilizer_livestock_resin_sugar_checks(engine: Engine, seed) -> None:
    _run_cases(engine, seed, CASES[4:8])


def test_equine_floriculture_seafood_tyre_checks(engine: Engine, seed) -> None:
    _run_cases(engine, seed, CASES[8:12])


def test_beverage_cosmetics_footwear_rail_checks(engine: Engine, seed) -> None:
    _run_cases(engine, seed, CASES[12:16])


def test_chassis_drydock_inland_vessel_checks(engine: Engine, seed) -> None:
    _run_cases(engine, seed, CASES[16:20])


def test_lng_oil_port_shore_checks(engine: Engine, seed) -> None:
    _run_cases(engine, seed, CASES[20:24])


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    for _name, entity, _flagged, clean, fields, _detail, _fresh_on in CASES:
        _seed(seed, engine, entity, clean, **_variant(fields, "-C"))
    assert len(checks_round6.REGISTRY) == 24
    assert {name: _findings(engine, name) for name in checks_round6.REGISTRY} == {
        name: [] for name in checks_round6.REGISTRY
    }
