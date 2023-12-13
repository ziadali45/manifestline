"""Specialist analytics over cement, film, sports and allied areas."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


@dataclass(frozen=True)
class _Scope:
    """Engine aggregates bound to one actor."""

    engine: Engine
    actor: str

    def count(self, entity: str, field: str = "state") -> dict[str, int]:
        return self.engine.group_count(self.actor, entity, field)

    def totals(
        self,
        entity: str,
        fields: tuple[str, ...],
        include: tuple[str, ...] = (),
        exclude: tuple[str, ...] = (),
    ) -> dict[str, int]:
        return self.engine.field_totals(
            self.actor, entity, fields, include_states=include, exclude_states=exclude
        )

    def group(
        self,
        entity: str,
        field: str,
        sum_field: str,
        include: tuple[str, ...] = (),
        exclude: tuple[str, ...] = (),
    ) -> dict[str, int]:
        return self.engine.group_totals(
            self.actor,
            entity,
            field,
            sum_field,
            include_states=include,
            exclude_states=exclude,
        )


def cement_aggregates_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Cement consignments by material, silo allocation and quality outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals("cement_consignment", ("load_grams", "freight_cents"), (), ("cancelled",))
    tests = q.count("aggregate_quality_test")
    shipped = q.totals("cement_bagging_run", ("bag_count",), ("shipped",))
    passed, failed = tests.get("passed", 0), tests.get("failed", 0)
    return {
        "consignments_by_state": q.count("cement_consignment"),
        "consignments_by_material": q.count("cement_consignment", "material"),
        "load_grams": loads["load_grams"],
        "freight_cents": loads["freight_cents"],
        "allocated_grams_by_silo_state": q.group(
            "cement_silo_allocation", "state", "allocated_grams"
        ),
        "quality_tests_by_type": q.count("aggregate_quality_test", "test_type"),
        "quality_pass_bp": ratio_bp(passed, passed + failed),
        "shipped_bags": shipped["bag_count"],
        "weighbridge_tickets_by_state": q.count("aggregate_weighbridge_ticket"),
    }


def film_production_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Film shipments by department, camera rental and dailies outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals("film_shipment", ("case_count", "freight_cents"), (), ("cancelled",))
    catering = q.totals("film_set_catering_run", ("meal_count",), ("served",))
    return {
        "shipments_by_state": q.count("film_shipment"),
        "shipments_by_department": q.count("film_shipment", "department"),
        "case_count": loads["case_count"],
        "freight_cents": loads["freight_cents"],
        "camera_rental_cents_by_format": q.group(
            "film_camera_package", "format", "rental_cents", ("on_set", "returned")
        ),
        "permits_by_state": q.count("film_location_permit"),
        "served_meals": catering["meal_count"],
        "dailies_by_state": q.count("film_dailies_transfer"),
    }


def sports_event_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sports consignments by discipline, doping samples and live scanners."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "sports_event_consignment", ("crate_count", "freight_cents"), (), ("cancelled",)
    )
    scanners = q.totals("sports_ticket_scanner_batch", ("scanner_count",), ("scanning",))
    return {
        "consignments_by_state": q.count("sports_event_consignment"),
        "consignments_by_discipline": q.count("sports_event_consignment", "discipline"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "timing_systems_by_type": q.count("sports_timing_system", "system_type"),
        "samples_by_type": q.group(
            "sports_anti_doping_kit",
            "sample_type",
            "sample_count",
            ("sealed", "lab_received", "analysed"),
        ),
        "scanning_scanners": scanners["scanner_count"],
        "pitch_preparations_by_state": q.count("sports_pitch_preparation"),
    }


def orchestra_touring_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Orchestra consignments by ensemble, cases, parts and rehearsal cost."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "orchestra_tour_consignment", ("case_count", "freight_cents"), (), ("cancelled",)
    )
    parts = q.totals(
        "orchestra_sheet_music_set", ("part_count",), ("distributed", "collected", "archived")
    )
    rehearsals = q.totals(
        "orchestra_rehearsal_booking",
        ("hall_cents",),
        ("confirmed", "rehearsing", "completed"),
    )
    tuning = q.totals("orchestra_tuning_service", ("piano_count",), ("certified",))
    return {
        "consignments_by_state": q.count("orchestra_tour_consignment"),
        "consignments_by_ensemble": q.count("orchestra_tour_consignment", "ensemble"),
        "case_count": loads["case_count"],
        "freight_cents": loads["freight_cents"],
        "instrument_cases_by_state": q.count("orchestra_instrument_case"),
        "distributed_parts": parts["part_count"],
        "transfers_by_state": q.count("orchestra_musician_transfer"),
        "confirmed_hall_cents": rehearsals["hall_cents"],
        "certified_pianos": tuning["piano_count"],
    }


def motorsport_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Motorsport consignments by series, carnet cover and fitted tyres."""
    q = _Scope(engine, actor)
    loads = q.totals("motorsport_consignment", ("crate_count", "freight_cents"), (), ("cancelled",))
    guarantee = q.totals("motorsport_carnet", ("guarantee_cents",), ("endorsed",))
    spares = q.totals("motorsport_spares_case", ("part_count",), ("received", "restocked"))
    returns = q.totals("motorsport_return_leg", ("damage_count",), ("closed",))
    return {
        "consignments_by_state": q.count("motorsport_consignment"),
        "consignments_by_series": q.count("motorsport_consignment", "series"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "carnets_by_state": q.count("motorsport_carnet"),
        "endorsed_guarantee_cents": guarantee["guarantee_cents"],
        "fitted_tyre_sets_by_compound": q.group(
            "motorsport_tyre_set", "compound", "set_count", ("fitted",)
        ),
        "received_parts": spares["part_count"],
        "closed_return_damage_count": returns["damage_count"],
    }


def satellite_freight_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Satellite consignments by mission class, launch mass and propellant."""
    q = _Scope(engine, actor)
    loads = q.totals("satellite_consignment", ("module_count", "freight_cents"), (), ("cancelled",))
    alarms = q.totals(
        "satellite_shock_logger", ("alarm_count",), ("downloaded", "reviewed", "archived")
    )
    return {
        "consignments_by_state": q.count("satellite_consignment"),
        "consignments_by_mission_class": q.count("satellite_consignment", "mission_class"),
        "module_count": loads["module_count"],
        "freight_cents": loads["freight_cents"],
        "cleanroom_packs_by_cleanliness": q.count("satellite_cleanroom_pack", "cleanliness"),
        "reviewed_alarms": alarms["alarm_count"],
        "launch_mass_grams_by_vehicle": q.group(
            "satellite_launch_slot", "vehicle", "mass_grams", ("manifested", "flown")
        ),
        "delivered_drums_by_propellant": q.group(
            "satellite_propellant_drum", "propellant", "drum_count", ("delivered",)
        ),
    }


def battery_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Battery consignments by chemistry, quarantine and second-life grading."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "traction_battery_consignment", ("unit_count", "freight_cents"), (), ("cancelled",)
    )
    refined = q.totals("traction_battery_recycling_batch", ("batch_weight_grams",), ("refined",))
    returns = q.totals("traction_battery_return_shipment", ("pallet_count",), ("credited",))
    return {
        "consignments_by_state": q.count("traction_battery_consignment"),
        "consignments_by_chemistry": q.count("traction_battery_consignment", "chemistry"),
        "unit_count": loads["unit_count"],
        "freight_cents": loads["freight_cents"],
        "quarantined_units_by_damage_kind": q.group(
            "traction_battery_quarantine",
            "damage_kind",
            "quarantined_units",
            ("isolated", "assessed"),
        ),
        "second_life_by_grade": q.count("traction_battery_second_life", "grade"),
        "refined_weight_grams": refined["batch_weight_grams"],
        "credited_return_pallets": returns["pallet_count"],
    }


def hydrogen_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Hydrogen consignments by carrier form, inspections and dispensing."""
    q = _Scope(engine, actor)
    loads = q.totals("hydrogen_consignment", ("vessel_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("hydrogen_tube_trailer_inspection")
    dispatched = q.totals("hydrogen_liquefaction_batch", ("feed_grams",), ("dispatched",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "consignments_by_state": q.count("hydrogen_consignment"),
        "consignments_by_carrier_form": q.count("hydrogen_consignment", "carrier_form"),
        "vessel_count": loads["vessel_count"],
        "freight_cents": loads["freight_cents"],
        "inspections_by_state": inspections,
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "dispatched_feed_grams": dispatched["feed_grams"],
        "dispensed_grams_by_station": q.group(
            "hydrogen_refuelling_delivery",
            "station_name",
            "dispensed_grams",
            ("metered", "invoiced"),
        ),
        "purity_certificates_by_grade": q.count("hydrogen_purity_certificate", "grade"),
    }
