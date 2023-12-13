"""Specialist services: cross-record positions for specialist freight areas.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; Python only combines aggregated figures.
"""

from __future__ import annotations

from datetime import date
from types import SimpleNamespace
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp

_Fields = tuple[str, ...]


def _bound(engine: Engine, actor: str, field: str, pid: str) -> SimpleNamespace:
    """Aggregates and the parent row, bound to one parent record."""
    bound = {field: pid}

    def states(entity: str) -> dict[str, int]:
        return engine.group_count(actor, entity, "state", filters=bound)

    def totals(
        entity: str, fields: _Fields, inc: _Fields = (), exc: _Fields = ()
    ) -> dict[str, int]:
        return engine.field_totals(
            actor, entity, fields, include_states=inc, exclude_states=exc, filters=bound
        )

    def group(entity: str, group_field: str, sum_field: str) -> dict[str, int]:
        return engine.group_totals(actor, entity, group_field, sum_field, filters=bound)

    def due(entity: str, date_field: str, before: str, include: tuple[str, ...]) -> int:
        return engine.count_due(
            actor, entity, date_field, before, include_states=include, filters=bound
        )

    def project(entity: str, columns: tuple[str, ...]) -> list[dict[str, Any]]:
        return engine.project(actor, entity, columns, bound)

    return SimpleNamespace(
        states=states,
        totals=totals,
        group=group,
        due=due,
        project=project,
        row=engine.get(actor, field, pid),
    )


def cement_consignment_position(engine: Engine, actor: str, consignment_id: str) -> dict[str, Any]:
    """Silo, quality, bagging and weighbridge position for one consignment."""
    q = _bound(engine, actor, "cement_consignment", consignment_id)
    silos = q.totals(
        "cement_silo_allocation", ("capacity_grams", "allocated_grams"), ("filled", "drawn")
    )
    tests = q.states("aggregate_quality_test")
    shipped = q.totals("cement_bagging_run", ("bag_count", "bagging_cents"), ("shipped",))
    tickets = q.states("aggregate_weighbridge_ticket")
    passed, failed = tests.get("passed", 0), tests.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "material": q.row["material"],
        "grade": q.row["grade"],
        "load_grams": q.row["load_grams"],
        "silo_capacity_grams": silos["capacity_grams"],
        "silo_allocated_grams": silos["allocated_grams"],
        "allocation_bp": ratio_bp(silos["allocated_grams"], silos["capacity_grams"]),
        "quality_pass_bp": ratio_bp(passed, passed + failed),
        "failed_quality_tests": failed,
        "shipped_bags": shipped["bag_count"],
        "shipped_bagging_cents": shipped["bagging_cents"],
        "disputed_weighbridge_tickets": tickets.get("disputed", 0),
    }


def film_shipment_position(engine: Engine, actor: str, shipment_id: str) -> dict[str, Any]:
    """Camera, permit, catering and dailies position for one film shipment."""
    q = _bound(engine, actor, "film_shipment", shipment_id)
    cameras = q.states("film_camera_package")
    camera = q.totals("film_camera_package", ("lens_count", "rental_cents"), ("on_set", "returned"))
    permits = q.states("film_location_permit")
    catering = q.totals("film_set_catering_run", ("meal_count", "catering_cents"), ("served",))
    dailies = q.states("film_dailies_transfer")
    return {
        "reference": q.row["reference"],
        "department": q.row["department"],
        "case_count": q.row["case_count"],
        "camera_packages_by_state": cameras,
        "lenses_on_set_or_returned": camera["lens_count"],
        "camera_rental_cents": camera["rental_cents"],
        "active_permits": permits.get("active", 0),
        "served_meals": catering["meal_count"],
        "catering_cents": catering["catering_cents"],
        "failed_dailies": dailies.get("failed", 0),
    }


def sports_event_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Timing, anti-doping, scanner and athlete position for one event load."""
    q = _bound(engine, actor, "sports_event_consignment", consignment_id)
    timing = q.states("sports_timing_system")
    sensors = q.totals("sports_timing_system", ("sensor_count",), ("live",))
    kits = q.states("sports_anti_doping_kit")
    samples = q.totals(
        "sports_anti_doping_kit", ("sample_count",), ("sealed", "lab_received", "analysed")
    )
    scanners = q.totals(
        "sports_ticket_scanner_batch", ("scanner_count", "gate_count"), ("scanning",)
    )
    athletes = q.totals("sports_athlete_transport", ("athlete_count",), ("arrived", "completed"))
    return {
        "reference": q.row["reference"],
        "discipline": q.row["discipline"],
        "crate_count": q.row["crate_count"],
        "live_timing_systems": timing.get("live", 0),
        "live_sensors": sensors["sensor_count"],
        "anti_doping_by_state": kits,
        "secured_samples": samples["sample_count"],
        "scanning_scanners": scanners["scanner_count"],
        "scanning_gates": scanners["gate_count"],
        "arrived_athletes": athletes["athlete_count"],
    }


def orchestra_tour_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Instrument, sheet-music, transfer and tuning position for one tour load."""
    q = _bound(engine, actor, "orchestra_tour_consignment", consignment_id)
    cases = q.states("orchestra_instrument_case")
    parts = q.totals(
        "orchestra_sheet_music_set", ("part_count",), ("distributed", "collected", "archived")
    )
    musicians = q.totals(
        "orchestra_musician_transfer", ("musician_count",), ("arrived", "completed")
    )
    tuning = q.totals("orchestra_tuning_service", ("piano_count", "tuning_cents"), ("certified",))
    return {
        "reference": q.row["reference"],
        "ensemble": q.row["ensemble"],
        "case_count": q.row["case_count"],
        "instrument_cases_by_state": cases,
        "checked_case_bp": ratio_bp(cases.get("checked", 0), sum(cases.values())),
        "distributed_parts": parts["part_count"],
        "arrived_musicians": musicians["musician_count"],
        "certified_pianos": tuning["piano_count"],
        "tuning_cents": tuning["tuning_cents"],
    }


def motorsport_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Carnet, tyre, spares and return-leg position for one motorsport load."""
    q = _bound(engine, actor, "motorsport_consignment", consignment_id)
    carnets = q.states("motorsport_carnet")
    guarantee = q.totals("motorsport_carnet", ("guarantee_cents",), ("endorsed",))
    tyres = q.states("motorsport_tyre_set")
    fitted = q.totals("motorsport_tyre_set", ("set_count",), ("fitted",))
    spares = q.totals("motorsport_spares_case", ("part_count",), ("received", "restocked"))
    returns = q.totals(
        "motorsport_return_leg", ("damage_count",), ("loaded", "in_transit", "closed")
    )
    return {
        "reference": q.row["reference"],
        "series": q.row["series"],
        "cargo_kind": q.row["cargo_kind"],
        "crate_count": q.row["crate_count"],
        "endorsed_guarantee_cents": guarantee["guarantee_cents"],
        "expired_carnets": carnets.get("expired", 0),
        "fitted_tyre_sets": fitted["set_count"],
        "tyre_fit_bp": ratio_bp(tyres.get("fitted", 0), sum(tyres.values())),
        "received_parts": spares["part_count"],
        "return_damage_count": returns["damage_count"],
    }


def satellite_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Cleanroom, shock-logger, launch-slot and propellant position."""
    q = _bound(engine, actor, "satellite_consignment", consignment_id)
    sealed = q.totals("satellite_cleanroom_pack", ("bag_count",), ("sealed",))
    alarms = q.totals(
        "satellite_shock_logger", ("alarm_count",), ("downloaded", "reviewed", "archived")
    )
    slots = q.states("satellite_launch_slot")
    launch = q.totals(
        "satellite_launch_slot", ("mass_grams", "slot_cents"), ("manifested", "flown")
    )
    drums = q.totals("satellite_propellant_drum", ("drum_count",), ("delivered",))
    decided = slots.get("manifested", 0) + slots.get("flown", 0)
    return {
        "reference": q.row["reference"],
        "mission_class": q.row["mission_class"],
        "payload_kind": q.row["payload_kind"],
        "module_count": q.row["module_count"],
        "sealed_bags": sealed["bag_count"],
        "reviewed_alarms": alarms["alarm_count"],
        "manifested_mass_grams": launch["mass_grams"],
        "launch_slot_cents": launch["slot_cents"],
        "launch_bp": ratio_bp(slots.get("flown", 0), decided),
        "delivered_propellant_drums": drums["drum_count"],
    }


def traction_battery_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Quarantine, second-life, recycling and return position for one load."""
    q = _bound(engine, actor, "traction_battery_consignment", consignment_id)
    quarantine = q.totals(
        "traction_battery_quarantine",
        ("quarantined_units", "quarantine_cents"),
        ("isolated", "assessed"),
    )
    second_life = q.states("traction_battery_second_life")
    graded = q.totals("traction_battery_second_life", ("module_count",), ("graded", "redeployed"))
    refined = q.totals("traction_battery_recycling_batch", ("batch_weight_grams",), ("refined",))
    returns = q.totals(
        "traction_battery_return_shipment", ("pallet_count", "return_cents"), ("credited",)
    )
    units = int(q.row["unit_count"] or 0)
    return {
        "reference": q.row["reference"],
        "chemistry": q.row["chemistry"],
        "form_factor": q.row["form_factor"],
        "unit_count": q.row["unit_count"],
        "quarantined_units": quarantine["quarantined_units"],
        "quarantine_cents": quarantine["quarantine_cents"],
        "quarantine_bp": ratio_bp(quarantine["quarantined_units"], units),
        "graded_modules": graded["module_count"],
        "rejected_second_life": second_life.get("rejected", 0),
        "refined_weight_grams": refined["batch_weight_grams"],
        "credited_return_pallets": returns["pallet_count"],
        "credited_return_cents": returns["return_cents"],
    }


def hydrogen_consignment_position(
    engine: Engine, actor: str, consignment_id: str, *, today: date | None = None
) -> dict[str, Any]:
    """Inspection, liquefaction, refuelling and purity position for one load."""
    q = _bound(engine, actor, "hydrogen_consignment", consignment_id)
    inspections = q.states("hydrogen_tube_trailer_inspection")
    defects = q.totals("hydrogen_tube_trailer_inspection", ("defect_count",), ("failed",))
    dispatched = q.totals("hydrogen_liquefaction_batch", ("feed_grams",), ("dispatched",))
    delivered = q.totals(
        "hydrogen_refuelling_delivery",
        ("dispensed_grams", "delivery_cents"),
        ("metered", "invoiced"),
    )
    purity = q.states("hydrogen_purity_certificate")
    leaks = q.states("hydrogen_leak_test")
    overdue = q.due(
        "hydrogen_purity_certificate",
        "sampled_on",
        (today or date.today()).isoformat(),
        ("sampled", "analysed"),
    )
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "carrier_form": q.row["carrier_form"],
        "end_use": q.row["end_use"],
        "vessel_count": q.row["vessel_count"],
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "failed_inspections": failed,
        "failed_defects": defects["defect_count"],
        "dispatched_feed_grams": dispatched["feed_grams"],
        "dispensed_grams": delivered["dispensed_grams"],
        "delivery_cents": delivered["delivery_cents"],
        "purity_rejected": purity.get("rejected", 0),
        "leak_failures": leaks.get("failed", 0),
        "overdue_purity_certificates": overdue,
    }
