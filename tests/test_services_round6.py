"""Round-6 position services: exact cross-record outcomes."""

from __future__ import annotations

from collections import deque
from typing import Any

from conftest import ACTOR
from manifestline import catalog
from manifestline import services_round6 as svc
from manifestline.engine import Engine


def _walker(engine: Engine, seed: Any, parent: str, pid: str) -> Any:
    """Return a seeder that walks a child to a target state."""

    def walk(entity: str, target: str, **fields: Any) -> dict:
        row = seed(entity, **{parent: pid}, **fields)
        declared = catalog.entity(entity)
        routes = {declared.states[0]: ()}
        queue = deque([declared.states[0]])
        while queue:
            state = queue.popleft()
            for source, nxt in declared.transitions:
                if source == state and nxt not in routes:
                    routes[nxt] = routes[state] + (nxt,)
                    queue.append(nxt)
        for state in routes[target]:
            engine.transition(ACTOR, entity, row["id"], state)
        return row

    return walk


def test_canal_transit_booking_position(engine: Engine, seed) -> None:
    parent = seed(
        "canal_transit_booking",
        reference="CTB-830",
        vessel_kind="container",
        canal_name="suez",
        hold_count=9,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "canal_transit_booking", pid)
    walk("canal_transit_draft_survey", "cleared")
    walk("canal_transit_draft_survey", "cleared")
    walk("canal_transit_draft_survey", "restricted")
    walk("canal_transit_lockage", "exiting", gate_count=4, lockage_cents=182000)
    walk("canal_transit_lockage", "queued", gate_count=999, lockage_cents=999)
    walk("canal_transit_pilot_assignment", "completed", pilot_count=2)
    walk("canal_transit_pilot_assignment", "requested", pilot_count=999)
    walk("canal_transit_convoy_slot", "arrived", vessel_count=11)
    walk("canal_transit_convoy_slot", "allocated", vessel_count=999)
    assert svc.canal_transit_booking_position(engine, ACTOR, pid) == {
        "reference": "CTB-830",
        "vessel_kind": "container",
        "canal_name": "suez",
        "hold_count": 9,
        "exiting_gates": 4,
        "lockage_cents": 182000,
        "completed_pilots": 2,
        "arrived_convoy_vessels": 11,
        "draft_clearance_bp": 6667,
        "restricted_draft_surveys": 1,
    }


def test_offshore_wind_campaign_position(engine: Engine, seed) -> None:
    parent = seed(
        "offshore_wind_campaign",
        reference="OWC-610",
        turbine_model="vestas_v236",
        site_zone="north_sea",
        turbine_count=24,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "offshore_wind_campaign", pid)
    walk("offshore_wind_foundation_install", "accepted")
    walk("offshore_wind_foundation_install", "accepted")
    walk("offshore_wind_foundation_install", "rejected")
    walk("offshore_wind_blade_lift", "inspected", lift_weight_grams=42000000, lift_cents=286000)
    walk("offshore_wind_blade_lift", "planned", lift_weight_grams=999, lift_cents=999)
    walk("offshore_wind_crew_transfer_run", "transferred", passenger_count=18)
    walk("offshore_wind_crew_transfer_run", "scheduled", passenger_count=999)
    walk("offshore_wind_cable_pull_in", "energised", cable_length_mm=85000000)
    walk("offshore_wind_cable_pull_in", "staged", cable_length_mm=999)
    assert svc.offshore_wind_campaign_position(engine, ACTOR, pid) == {
        "reference": "OWC-610",
        "turbine_model": "vestas_v236",
        "site_zone": "north_sea",
        "turbine_count": 24,
        "inspected_blade_lift_grams": 42000000,
        "blade_lift_cents": 286000,
        "transferred_passengers": 18,
        "energised_cable_length_mm": 85000000,
        "foundation_acceptance_bp": 6667,
        "rejected_foundations": 1,
    }


def test_fertilizer_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "fertilizer_consignment",
        reference="FZ-815",
        product_kind="urea",
        form="granular",
        load_grams=24000000000,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "fertilizer_consignment", pid)
    walk("fertilizer_nutrient_assay", "certified")
    walk("fertilizer_nutrient_assay", "certified")
    walk("fertilizer_nutrient_assay", "rejected")
    walk("fertilizer_blending_run", "released", batch_grams=8000000000, blending_cents=486000)
    walk("fertilizer_blending_run", "queued", batch_grams=999, blending_cents=999)
    walk("fertilizer_bagging_line", "completed", bag_count=480000)
    walk("fertilizer_bagging_line", "planned", bag_count=999)
    walk("fertilizer_spreader_delivery", "delivered", delivered_grams=45000000)
    walk("fertilizer_spreader_delivery", "planned", delivered_grams=999)
    assert svc.fertilizer_consignment_position(engine, ACTOR, pid) == {
        "reference": "FZ-815",
        "product_kind": "urea",
        "form": "granular",
        "load_grams": 24000000000,
        "released_batch_grams": 8000000000,
        "blending_cents": 486000,
        "completed_bags": 480000,
        "delivered_grams": 45000000,
        "delivery_bp": 19,
        "rejected_nutrient_assays": 1,
    }


def test_livestock_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "livestock_consignment",
        reference="LV-730",
        species="cattle",
        route_mode="sea",
        head_count=840,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "livestock_consignment", pid)
    walk("livestock_health_certificate", "issued")
    walk("livestock_health_certificate", "issued")
    walk("livestock_health_certificate", "rejected")
    walk("livestock_deck_plan", "loaded", pen_count=84, bedding_grams=12600000)
    walk("livestock_deck_plan", "planned", pen_count=999, bedding_grams=999)
    walk("livestock_feed_reserve", "issued", reserve_grams=42000000)
    walk("livestock_feed_reserve", "ordered", reserve_grams=999)
    walk("livestock_disembarkation_record", "completed", landed_count=837)
    walk("livestock_disembarkation_record", "berthed", landed_count=999)
    assert svc.livestock_consignment_position(engine, ACTOR, pid) == {
        "reference": "LV-730",
        "species": "cattle",
        "route_mode": "sea",
        "head_count": 840,
        "loaded_pens": 84,
        "loaded_bedding_grams": 12600000,
        "issued_feed_reserve_grams": 42000000,
        "landed_count": 837,
        "landed_bp": 9964,
        "rejected_health_certificates": 1,
    }


def test_equine_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "equine_consignment",
        reference="EQN-420",
        horse_class="racehorse",
        journey_kind="competition",
        horse_count=6,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "equine_consignment", pid)
    walk("equine_vet_check", "passed")
    walk("equine_vet_check", "passed")
    walk("equine_vet_check", "failed")
    walk("equine_stable_allocation", "occupied", stall_count=8, allocation_cents=54000)
    walk("equine_stable_allocation", "planned", stall_count=999, allocation_cents=999)
    walk("equine_ramp_loading", "secured", loaded_count=6)
    walk("equine_ramp_loading", "planned", loaded_count=999)
    walk("equine_passport_check", "endorsed", page_count=32)
    walk("equine_passport_check", "submitted", page_count=999)
    assert svc.equine_consignment_position(engine, ACTOR, pid) == {
        "reference": "EQN-420",
        "horse_class": "racehorse",
        "journey_kind": "competition",
        "horse_count": 6,
        "occupied_stalls": 8,
        "stable_allocation_cents": 54000,
        "secured_loaded_horses": 6,
        "endorsed_passport_pages": 32,
        "vet_check_pass_bp": 6667,
        "failed_vet_checks": 1,
    }


def test_seafood_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "seafood_consignment",
        reference="SEA-540",
        species="salmon",
        product_form="fillet",
        crate_count=420,
    )
    pid = parent["id"]
    walk = _walker(engine, seed, "seafood_consignment", pid)
    walk("seafood_temperature_check", "passed")
    walk("seafood_temperature_check", "passed")
    walk("seafood_temperature_check", "failed")
    walk("seafood_ice_supply", "loaded", bag_count=180, ice_grams=4500000)
    walk("seafood_ice_supply", "ordered", bag_count=999, ice_grams=999)
    walk("seafood_grading_run", "packed", fish_count=1250)
    walk("seafood_grading_run", "queued", fish_count=999)
    walk("seafood_market_delivery", "delivered", delivered_crates=420)
    walk("seafood_market_delivery", "planned", delivered_crates=999)
    assert svc.seafood_consignment_position(engine, ACTOR, pid) == {
        "reference": "SEA-540",
        "species": "salmon",
        "product_form": "fillet",
        "crate_count": 420,
        "loaded_ice_bags": 180,
        "loaded_ice_grams": 4500000,
        "packed_fish": 1250,
        "delivered_crates": 420,
        "delivered_crate_bp": 10000,
        "failed_temperature_checks": 1,
    }
