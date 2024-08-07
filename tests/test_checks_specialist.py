"""Specialist checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date
from typing import Any

from conftest import ACTOR, seed_walk
from manifestline import checks_specialist
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_specialist.REGISTRY[name](engine, ACTOR, TODAY)


def _expect(engine: Engine, name: str, entity: str, row: dict, detail: str) -> None:
    assert _findings(engine, name) == [
        {"check": name, "entity": entity, "id": row["id"], "detail": detail}
    ]


def test_cement_film_sports_orchestra_checks(engine: Engine, seed) -> None:
    quality = seed_walk(engine, seed, "aggregate_quality_test", ("tested", "failed"), code="AQT-1")
    seed_walk(engine, seed, "aggregate_quality_test", ("tested", "passed"), code="AQT-2")
    dailies = seed_walk(engine, seed, "film_dailies_transfer", ("ingested", "failed"), code="FDT-1")
    seed_walk(engine, seed, "film_dailies_transfer", ("ingested", "verified"), code="FDT-2")
    kit = seed_walk(
        engine,
        seed,
        "sports_anti_doping_kit",
        ("collected",),
        code="SDK-1",
        collected_on="2027-05-20",
    )
    seed_walk(
        engine,
        seed,
        "sports_anti_doping_kit",
        ("collected",),
        code="SDK-2",
        collected_on="2027-05-31",
    )
    seed_walk(
        engine,
        seed,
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
    carnet = seed_walk(
        engine,
        seed,
        "motorsport_carnet",
        ("lodged", "expired"),
        code="MC-1",
        valid_until="2027-05-01",
    )
    seed_walk(
        engine,
        seed,
        "motorsport_carnet",
        ("lodged", "endorsed"),
        code="MC-2",
        valid_until="2027-05-01",
    )
    logger = seed_walk(
        engine, seed, "satellite_shock_logger", ("recording",), code="SSL-1", armed_on="2027-05-10"
    )
    seed_walk(
        engine, seed, "satellite_shock_logger", ("recording",), code="SSL-2", armed_on="2027-05-30"
    )
    quarantine = seed_walk(engine, seed, "traction_battery_quarantine", ("isolated",), code="TBQ-1")
    seed_walk(
        engine,
        seed,
        "traction_battery_quarantine",
        ("isolated", "assessed", "released"),
        code="TBQ-2",
    )
    leak = seed_walk(
        engine, seed, "hydrogen_leak_test", ("pressurised", "tested", "failed"), code="HLT-1"
    )
    seed_walk(engine, seed, "hydrogen_leak_test", ("pressurised", "tested", "passed"), code="HLT-2")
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
    leak = seed_walk(engine, seed, "co2_leak_response", ("escalated",), code="CLR-1")
    seed_walk(engine, seed, "co2_leak_response", ("contained",), code="CLR-2")
    loan = seed_walk(
        engine, seed, "hospital_loan_unit", ("approved", "on_loan", "overdue"), code="HLU-1"
    )
    seed_walk(engine, seed, "hospital_loan_unit", ("approved", "on_loan", "returned"), code="HLU-2")
    cold = seed_walk(engine, seed, "lab_cold_chain_log", ("recording", "breached"), code="LCC-1")
    seed_walk(
        engine, seed, "lab_cold_chain_log", ("recording", "downloaded", "reviewed"), code="LCC-2"
    )
    markdown = seed_walk(
        engine,
        seed,
        "seasonal_markdown_plan",
        ("approved", "live"),
        code="SMP-1",
        starts_on="2027-04-01",
    )
    seed_walk(
        engine,
        seed,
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
    customs = seed_walk(
        engine, seed, "yacht_customs_entry", ("lodged", "examined", "held"), code="YCE-1"
    )
    seed_walk(engine, seed, "yacht_customs_entry", ("lodged", "examined", "released"), code="YCE-2")
    borescope = seed_walk(
        engine,
        seed,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "escalated"),
        code="AEB-1",
    )
    seed_walk(
        engine,
        seed,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "accepted"),
        code="AEB-2",
    )
    ground = seed_walk(engine, seed, "crane_hire_ground_check", ("tested", "failed"), code="CHG-1")
    seed_walk(engine, seed, "crane_hire_ground_check", ("tested", "passed"), code="CHG-2")
    foundation = seed_walk(
        engine, seed, "modular_foundation_readiness", ("surveyed", "not_ready"), code="MFR-1"
    )
    seed_walk(engine, seed, "modular_foundation_readiness", ("surveyed", "ready"), code="MFR-2")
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
    seed_walk(
        engine,
        seed,
        "sports_anti_doping_kit",
        ("collected", "sealed"),
        code="SDK-C",
        collected_on="2027-05-01",
    )
    seed("orchestra_rehearsal_booking", code="ORB-C", rehearsal_on="2027-06-10")
    seed_walk(
        engine,
        seed,
        "motorsport_carnet",
        ("lodged", "endorsed"),
        code="MC-C",
        valid_until="2027-05-01",
    )
    seed_walk(
        engine,
        seed,
        "satellite_shock_logger",
        ("recording", "downloaded", "reviewed"),
        code="SSL-C",
        armed_on="2027-05-01",
    )
    seed_walk(
        engine,
        seed,
        "traction_battery_quarantine",
        ("isolated", "assessed", "released"),
        code="TBQ-C",
    )
    seed_walk(engine, seed, "hydrogen_leak_test", ("pressurised", "tested", "passed"), code="HLT-C")
    seed_walk(engine, seed, "co2_leak_response", ("contained",), code="CLR-C")
    seed_walk(engine, seed, "hospital_loan_unit", ("approved", "on_loan", "returned"), code="HLU-C")
    seed_walk(
        engine, seed, "lab_cold_chain_log", ("recording", "downloaded", "reviewed"), code="LCC-C"
    )
    seed_walk(
        engine,
        seed,
        "seasonal_markdown_plan",
        ("approved", "live", "ended"),
        code="SMP-C",
        starts_on="2027-04-01",
    )
    seed_walk(engine, seed, "yacht_customs_entry", ("lodged", "examined", "released"), code="YCE-C")
    seed_walk(
        engine,
        seed,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "accepted"),
        code="AEB-C",
    )
    seed_walk(engine, seed, "crane_hire_ground_check", ("tested", "passed"), code="CHG-C")
    seed_walk(engine, seed, "modular_foundation_readiness", ("surveyed", "ready"), code="MFR-C")
    assert len(checks_specialist.REGISTRY) == 16
    assert {name: _findings(engine, name) for name in checks_specialist.REGISTRY} == {
        name: [] for name in checks_specialist.REGISTRY
    }
