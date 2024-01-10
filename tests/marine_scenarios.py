"""Shared marine scenario cores for the service and analytics tests.

Each builder seeds the parent row and the child rows both suites rely on,
then returns the parent id so a test can add its own variant rows.
"""

from __future__ import annotations

import marine_seeds as seeds


def barge_scenario(engine, seed) -> str:
    """Rhine voyage with cleared/missed locks, tolls, a failed survey, a gauge."""
    pid = seeds.barge_voyage(engine, seed, (), "BV-1", "Rhine", 900, 450000)["id"]
    seeds.lock_transit(engine, seed, ("queued", "transiting", "cleared"), pid, "LT-1", 40, 12000)
    seeds.lock_transit(engine, seed, ("missed",), pid, "LT-2", 25, 9000)
    seeds.canal_toll_assessment(engine, seed, ("confirmed", "paid"), pid, "CT-1", 30000)
    seeds.canal_toll_assessment(engine, seed, ("disputed",), pid, "CT-2", 7000)
    seeds.barge_hold_survey(engine, seed, ("failed",), pid, "BHS-1")
    seeds.river_gauge_reading(engine, seed, ("restricted",), pid, "RG-1", 5500)
    return pid


def short_sea_scenario(engine, seed) -> str:
    """Rotterdam-Hull sailing with slots, manifests, a missed connection, a skip."""
    pid = seeds.short_sea_sailing(engine, seed, (), "SS-1", "Rotterdam-Hull", 200, 800000)["id"]
    seeds.short_sea_slot(engine, seed, ("confirmed", "loaded"), pid, "SL-1", 120)
    seeds.short_sea_slot(engine, seed, ("confirmed", "rolled"), pid, "SL-2", 30)
    seeds.short_sea_manifest(
        engine, seed, ("filed", "accepted"), pid, "SM-1", "export", 14, 2500000
    )
    seeds.short_sea_manifest(engine, seed, ("filed", "rejected"), pid, "SM-2", "import")
    seeds.short_sea_connection(engine, seed, ("protected", "missed"), pid, "SC-1", 15000)
    seeds.port_rotation_call(engine, seed, ("skipped",), pid, "PR-1")
    return pid


def ferry_scenario(engine, seed) -> str:
    """Holyhead-Dublin sailing with a boarded truck and two delay notices."""
    pid = seeds.ferry_sailing(engine, seed, (), "FY-1", "Holyhead-Dublin", 1000, 600000)["id"]
    seeds.vehicle_deck_booking(
        engine, seed, ("checked_in", "boarded"), pid, "VD-1", "truck", 400, 90000
    )
    seeds.ferry_delay_notice(
        engine, seed, ("acknowledged", "settled"), pid, "FD-1", "weather", 45, 20000
    )
    seed(
        "ferry_delay_notice",
        ferry_sailing=pid,
        code="FD-2",
        cause="technical",
        delay_minutes=15,
        compensation_cents=7777,
    )
    return pid


def intermodal_scenario(engine, seed) -> str:
    """Rail-road journey with transfers, unit checks, dwell and open delay claims."""
    pid = seeds.intermodal_journey(engine, seed, (), "IJ-1", "rail-road", 350000)["id"]
    seeds.mode_transfer_event(
        engine, seed, ("lifting", "transferred"), pid, "MT-1", "rail", "road", 90, 12000
    )
    seeds.mode_transfer_event(engine, seed, ("delayed",), pid, "MT-2", "barge", "rail", 999, 8888)
    seeds.intermodal_unit_check(engine, seed, ("failed",), pid, "UC-1", "damage", 3)
    seeds.intermodal_unit_check(engine, seed, ("passed",), pid, "UC-2", "seal", 0)
    seed(
        "terminal_dwell_record",
        intermodal_journey=pid,
        code="TD-1",
        dwell_hours=50,
        free_hours=24,
        storage_cents=18000,
    )
    seed(
        "modal_delay_claim",
        intermodal_journey=pid,
        code="MC-1",
        responsible_mode="rail",
        claimed_cents=25000,
        delay_hours=12,
    )
    seeds.modal_delay_claim(engine, seed, ("investigating",), pid, "MC-2", "terminal", 5000, 3)
    return pid


def agency_scenario(engine, seed) -> str:
    """Rotterdam port call with disbursements, crew change, husbandry, clearance."""
    pid = seeds.agency_port_call(engine, seed, (), "AP-1", "Aurora", "Rotterdam", 75000, 22)["id"]
    seeds.disbursement_account(engine, seed, ("submitted", "approved"), pid, "DA-1", 200000, 215000)
    seeds.disbursement_account(engine, seed, ("submitted", "queried"), pid, "DA-3", 111, 222)
    seeds.crew_change_order(engine, seed, ("arranged", "completed"), pid, "CC-1", 6, 4)
    seeds.husbandry_service(
        engine, seed, ("delivered", "invoiced"), pid, "HS-1", "provisions", 18000
    )
    seeds.husbandry_service(
        engine, seed, ("delivered", "invoiced", "closed"), pid, "HS-2", "repairs", 12000
    )
    seeds.port_clearance_filing(engine, seed, ("filed", "rejected"), pid, "PC-1", "health")
    return pid


def bunker_scenario(engine, seed, measured_tonnes: int, variance_tonnes: int) -> str:
    """VLSFO delivery with quantity surveys, fuel samples, a claim and sludge.

    The reported survey figures differ per suite (each asserts its own
    measured/variance outcome), so the caller supplies them.
    """
    pid = seeds.bunker_delivery(engine, seed, (), "BD-1", "vlsfo", 500, 26000000)["id"]
    seeds.bunker_quantity_survey(
        engine, seed, ("measured", "reported"), pid, "BQ-1", measured_tonnes, variance_tonnes
    )
    seeds.bunker_quantity_survey(
        engine, seed, ("measured", "reported", "disputed"), pid, "BQ-2", 480, 20
    )
    seed("fuel_sample_record", bunker_delivery=pid, code="FS-1", sulphur_bp=450)
    seed("fuel_sample_record", bunker_delivery=pid, code="FS-2", sulphur_bp=480)
    seed(
        "fuel_quality_claim",
        bunker_delivery=pid,
        code="FQ-1",
        claim_type="off_spec",
        claimed_cents=40000,
    )
    seeds.sludge_removal_order(engine, seed, ("scheduled", "removed"), pid, "SR-1", 12, 9000)
    return pid


def salvage_scenario(engine, seed) -> str:
    """Grounding case with tugs, securities, an award and containment."""
    pid = seeds.salvage_case(engine, seed, (), "SV-1", "grounding", 10000000, 1500)["id"]
    seeds.salvage_tug_deployment(engine, seed, ("sailing", "on_station"), pid, "TG-1", 120, 450000)
    seeds.salvage_tug_deployment(engine, seed, ("sailing",), pid, "TG-2", 99, 999)
    seeds.salvage_security(
        engine, seed, ("posted", "verified"), pid, "SEC-1", "bank_guarantee", 2000000
    )
    seeds.salvage_security(engine, seed, ("posted",), pid, "SEC-2", "cash_deposit", 500000)
    seeds.salvage_security(
        engine, seed, ("posted", "verified", "forfeited"), pid, "SEC-3", "club_letter", 111000
    )
    seeds.salvage_award_assessment(
        engine, seed, ("heard", "awarded"), pid, "SA-1", 1800000, 1350000
    )
    seeds.pollution_containment(engine, seed, ("booming",), pid, "POL-1", 4000000, 60000)
    return pid
