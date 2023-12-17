"""Specialist checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR
from manifestline import checks_specialist
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _seed(seed: Any, engine: Engine, entity: str, states: tuple[str, ...], **fields: Any) -> dict:
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_specialist.REGISTRY[name](engine, ACTOR, TODAY)


def _expect(engine: Engine, name: str, entity: str, row: dict, detail: str) -> None:
    assert _findings(engine, name) == [
        {"check": name, "entity": entity, "id": row["id"], "detail": detail}
    ]


def test_cement_film_sports_orchestra_checks(engine: Engine, seed) -> None:
    quality = _seed(seed, engine, "aggregate_quality_test", ("tested", "failed"), code="AQT-1")
    _seed(seed, engine, "aggregate_quality_test", ("tested", "passed"), code="AQT-2")
    dailies = _seed(seed, engine, "film_dailies_transfer", ("ingested", "failed"), code="FDT-1")
    _seed(seed, engine, "film_dailies_transfer", ("ingested", "verified"), code="FDT-2")
    kit = _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected",),
        code="SDK-1",
        collected_on="2027-05-20",
    )
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected",),
        code="SDK-2",
        collected_on="2027-05-31",
    )
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected", "sealed"),
        code="SDK-3",
        collected_on="2027-05-01",
    )
    rehearsal = seed("orchestra_rehearsal_booking", code="ORB-1", rehearsal_on="2027-05-20")
    seed("orchestra_rehearsal_booking", code="ORB-2", rehearsal_on="2027-06-10")
    _expect(
        engine,
        "cement-quality-tests-failed",
        "aggregate_quality_test",
        quality,
        "aggregate quality test AQT-1 failed",
    )
    _expect(
        engine,
        "film-dailies-failed",
        "film_dailies_transfer",
        dailies,
        "film dailies transfer FDT-1 failed",
    )
    _expect(
        engine,
        "sports-doping-kits-unsealed",
        "sports_anti_doping_kit",
        kit,
        "sports anti-doping kit SDK-1 still collected since 2027-05-20",
    )
    _expect(
        engine,
        "orchestra-rehearsals-unconfirmed",
        "orchestra_rehearsal_booking",
        rehearsal,
        "orchestra rehearsal ORB-1 unconfirmed for 2027-05-20",
    )


def test_motorsport_satellite_battery_hydrogen_checks(engine: Engine, seed) -> None:
    carnet = _seed(
        seed,
        engine,
        "motorsport_carnet",
        ("lodged", "expired"),
        code="MC-1",
        valid_until="2027-05-01",
    )
    _seed(
        seed,
        engine,
        "motorsport_carnet",
        ("lodged", "endorsed"),
        code="MC-2",
        valid_until="2027-05-01",
    )
    logger = _seed(
        seed, engine, "satellite_shock_logger", ("recording",), code="SSL-1", armed_on="2027-05-10"
    )
    _seed(
        seed, engine, "satellite_shock_logger", ("recording",), code="SSL-2", armed_on="2027-05-30"
    )
    quarantine = _seed(seed, engine, "traction_battery_quarantine", ("isolated",), code="TBQ-1")
    _seed(
        seed,
        engine,
        "traction_battery_quarantine",
        ("isolated", "assessed", "released"),
        code="TBQ-2",
    )
    leak = _seed(
        seed, engine, "hydrogen_leak_test", ("pressurised", "tested", "failed"), code="HLT-1"
    )
    _seed(seed, engine, "hydrogen_leak_test", ("pressurised", "tested", "passed"), code="HLT-2")
    _expect(
        engine,
        "motorsport-carnets-expired",
        "motorsport_carnet",
        carnet,
        "motorsport carnet MC-1 expired 2027-05-01",
    )
    _expect(
        engine,
        "satellite-shock-alarms-unreviewed",
        "satellite_shock_logger",
        logger,
        "satellite shock logger SSL-1 still recording since 2027-05-10",
    )
    _expect(
        engine,
        "battery-quarantine-open",
        "traction_battery_quarantine",
        quarantine,
        "traction battery quarantine TBQ-1 still isolated",
    )
    _expect(
        engine,
        "hydrogen-leak-tests-failed",
        "hydrogen_leak_test",
        leak,
        "hydrogen leak test HLT-1 failed",
    )


def test_carbon_hospital_lab_retail_checks(engine: Engine, seed) -> None:
    leak = _seed(seed, engine, "co2_leak_response", ("escalated",), code="CLR-1")
    _seed(seed, engine, "co2_leak_response", ("contained",), code="CLR-2")
    loan = _seed(
        seed, engine, "hospital_loan_unit", ("approved", "on_loan", "overdue"), code="HLU-1"
    )
    _seed(seed, engine, "hospital_loan_unit", ("approved", "on_loan", "returned"), code="HLU-2")
    cold = _seed(seed, engine, "lab_cold_chain_log", ("recording", "breached"), code="LCC-1")
    _seed(seed, engine, "lab_cold_chain_log", ("recording", "downloaded", "reviewed"), code="LCC-2")
    markdown = _seed(
        seed,
        engine,
        "seasonal_markdown_plan",
        ("approved", "live"),
        code="SMP-1",
        starts_on="2027-04-01",
    )
    _seed(
        seed,
        engine,
        "seasonal_markdown_plan",
        ("approved", "live"),
        code="SMP-2",
        starts_on="2027-05-20",
    )
    _expect(
        engine,
        "carbon-leaks-escalated",
        "co2_leak_response",
        leak,
        "carbon leak response CLR-1 escalated",
    )
    _expect(
        engine,
        "hospital-loan-units-overdue",
        "hospital_loan_unit",
        loan,
        "hospital loan unit HLU-1 overdue",
    )
    _expect(
        engine,
        "lab-cold-chain-breached",
        "lab_cold_chain_log",
        cold,
        "lab cold chain log LCC-1 breached",
    )
    _expect(
        engine,
        "retail-markdowns-stale",
        "seasonal_markdown_plan",
        markdown,
        "seasonal markdown plan SMP-1 live since 2027-04-01",
    )


def test_yacht_aero_crane_modular_checks(engine: Engine, seed) -> None:
    customs = _seed(
        seed, engine, "yacht_customs_entry", ("lodged", "examined", "held"), code="YCE-1"
    )
    _seed(seed, engine, "yacht_customs_entry", ("lodged", "examined", "released"), code="YCE-2")
    borescope = _seed(
        seed,
        engine,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "escalated"),
        code="AEB-1",
    )
    _seed(
        seed,
        engine,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "accepted"),
        code="AEB-2",
    )
    ground = _seed(seed, engine, "crane_hire_ground_check", ("tested", "failed"), code="CHG-1")
    _seed(seed, engine, "crane_hire_ground_check", ("tested", "passed"), code="CHG-2")
    foundation = _seed(
        seed, engine, "modular_foundation_readiness", ("surveyed", "not_ready"), code="MFR-1"
    )
    _seed(seed, engine, "modular_foundation_readiness", ("surveyed", "ready"), code="MFR-2")
    _expect(
        engine,
        "yacht-customs-held",
        "yacht_customs_entry",
        customs,
        "yacht customs entry YCE-1 held",
    )
    _expect(
        engine,
        "aero-engine-borescopes-escalated",
        "aero_engine_borescope_report",
        borescope,
        "aero engine borescope report AEB-1 escalated",
    )
    _expect(
        engine,
        "crane-ground-checks-failed",
        "crane_hire_ground_check",
        ground,
        "crane hire ground check CHG-1 failed",
    )
    _expect(
        engine,
        "modular-foundations-not-ready",
        "modular_foundation_readiness",
        foundation,
        "modular foundation readiness MFR-1 not ready",
    )


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    seed("aggregate_quality_test", code="AQT-C")
    seed("film_dailies_transfer", code="FDT-C")
    _seed(
        seed,
        engine,
        "sports_anti_doping_kit",
        ("collected", "sealed"),
        code="SDK-C",
        collected_on="2027-05-01",
    )
    seed("orchestra_rehearsal_booking", code="ORB-C", rehearsal_on="2027-06-10")
    _seed(
        seed,
        engine,
        "motorsport_carnet",
        ("lodged", "endorsed"),
        code="MC-C",
        valid_until="2027-05-01",
    )
    _seed(
        seed,
        engine,
        "satellite_shock_logger",
        ("recording", "downloaded", "reviewed"),
        code="SSL-C",
        armed_on="2027-05-01",
    )
    _seed(
        seed,
        engine,
        "traction_battery_quarantine",
        ("isolated", "assessed", "released"),
        code="TBQ-C",
    )
    _seed(seed, engine, "hydrogen_leak_test", ("pressurised", "tested", "passed"), code="HLT-C")
    _seed(seed, engine, "co2_leak_response", ("contained",), code="CLR-C")
    _seed(seed, engine, "hospital_loan_unit", ("approved", "on_loan", "returned"), code="HLU-C")
    _seed(seed, engine, "lab_cold_chain_log", ("recording", "downloaded", "reviewed"), code="LCC-C")
    _seed(
        seed,
        engine,
        "seasonal_markdown_plan",
        ("approved", "live", "ended"),
        code="SMP-C",
        starts_on="2027-04-01",
    )
    _seed(seed, engine, "yacht_customs_entry", ("lodged", "examined", "released"), code="YCE-C")
    _seed(
        seed,
        engine,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "accepted"),
        code="AEB-C",
    )
    _seed(seed, engine, "crane_hire_ground_check", ("tested", "passed"), code="CHG-C")
    _seed(seed, engine, "modular_foundation_readiness", ("surveyed", "ready"), code="MFR-C")
    assert len(checks_specialist.REGISTRY) == 16
    assert {name: _findings(engine, name) for name in checks_specialist.REGISTRY} == {
        name: [] for name in checks_specialist.REGISTRY
    }
