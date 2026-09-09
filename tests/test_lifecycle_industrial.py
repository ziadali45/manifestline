"""Child-entity lifecycles for the industrial areas.

Every child record is created with distinct values, refused an
illegal first move and a duplicate code, then walked along its
longest legal path to a state that refuses one further move.
"""

import pytest

from conftest import ACTOR, assert_behaviour, payload_for, refuses
from manifestline import catalog
from manifestline.engine import Engine
from manifestline.errors import DomainError

# (entity, illegal>valid, remaining path, refused move); OVERRIDES aligns by index
CASES = [
    ("chip_wafer_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("chip_dicing_run", "failed>dicing", "inspected>completed", "queued"),
    ("chip_probe_test", "retested>probing", "failed>retested>passed", "sampled"),
    ("chip_export_licence", "rejected>declared", "verified", "drafted"),
    ("chip_dry_store_receipt", "damaged>received", "damaged>stored>released", "expected"),
    ("chip_moisture_packing_order", "despatched>filled", "barrier_sealed>despatched", "requested"),
    ("chip_carrier_inspection", "condemned>inspecting", "cleared", "booked"),
    ("turbine_component_factory_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("turbine_component_coating_run", "failed>coating", "cured>completed", "queued"),
    ("turbine_component_load_test", "retested>loading", "failed>retested>passed", "sampled"),
    ("turbine_component_route_permit", "rejected>declared", "verified", "drafted"),
    ("turbine_component_port_receipt", "damaged>received", "damaged>stored>released", "expected"),
    ("turbine_component_securing_order", "despatched>cradled", "lashed>despatched", "requested"),
    ("turbine_component_crane_booking", "aborted>rigged", "lifted", "booked"),
    ("rolling_stock_works_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("rolling_stock_wheel_profile_run", "failed>turning", "measured>completed", "queued"),
    ("rolling_stock_brake_test", "retested>pressurised", "failed>retested>passed", "sampled"),
    ("rolling_stock_gauge_clearance", "rejected>surveyed", "cleared", "drafted"),
    ("rolling_stock_depot_receipt", "damaged>received", "damaged>stored>released", "expected"),
    ("rolling_stock_coupling_order", "despatched>coupled", "brake_checked>despatched", "requested"),
    ("rolling_stock_paint_shop_order", "failed>primed", "painted>released", "booked"),
    ("ship_engine_works_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("ship_engine_preservation_run", "failed>flushing", "inhibited>sealed", "queued"),
    ("ship_engine_test_bed_run", "retested>running", "failed>retested>passed", "sampled"),
    ("ship_engine_class_certificate", "rejected>declared", "verified", "drafted"),
    ("ship_engine_quay_receipt", "damaged>received", "damaged>stored>released", "expected"),
    ("ship_engine_crating_order", "despatched>cradled", "crated>despatched", "requested"),
    ("ship_engine_spare_kit", "short_picked>checked", "sealed", "picked"),
    ("power_transformer_factory_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("power_transformer_oil_fill_run", "failed>drying", "filling>settled", "queued"),
    (
        "power_transformer_dielectric_test",
        "retested>energised",
        "failed>retested>passed",
        "sampled",
    ),
    ("power_transformer_route_survey", "rejected>surveyed", "cleared", "drafted"),
    (
        "power_transformer_substation_receipt",
        "damaged>received",
        "damaged>stored>released",
        "expected",
    ),
    ("power_transformer_bracing_order", "despatched>braced", "sheeted>despatched", "requested"),
    ("power_transformer_bushing_kit", "damaged>checked", "sealed", "picked"),
    ("data_centre_factory_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("data_centre_rack_integration_run", "failed>racking", "cabling>completed", "queued"),
    ("data_centre_burn_in_test", "retested>running", "failed>retested>passed", "sampled"),
    ("data_centre_site_access_permit", "rejected>declared", "verified", "drafted"),
    ("data_centre_white_space_receipt", "damaged>received", "damaged>stored>released", "expected"),
    ("data_centre_shock_packing_order", "despatched>foamed", "crated>despatched", "requested"),
    ("data_centre_battery_string", "condemned>charged", "checked>condemned", "charged"),
    ("medical_imaging_factory_lot", "accepted>inspected", "accepted>rejected", "received"),
    ("medical_imaging_magnet_cooldown_run", "failed>cooling", "stable>completed", "queued"),
    ("medical_imaging_phantom_test", "retested>scanning", "failed>retested>passed", "sampled"),
    ("medical_imaging_radiation_licence", "rejected>declared", "verified", "drafted"),
    ("medical_imaging_hospital_receipt", "damaged>received", "damaged>stored>released", "expected"),
    ("medical_imaging_crating_order", "despatched>braced", "crated>despatched", "requested"),
    ("medical_imaging_shielding_kit", "damaged>checked", "sealed", "picked"),
]
OVERRIDES = [
    {"code": "LC-48", "fab_name": "Kestrel 20", "cassette_count": 112_648},
    {"code": "LC-85", "blade_kind": "laser", "wafer_count": 120_567},
    {"code": "LC-122", "yield_bp": 1_411},
    {"code": "LC-159", "licence_kind": "dual_use", "fab_count": 136_405},
    {"code": "LC-196", "store_name": "Cinder 72", "cassette_count": 144_324},
    {"code": "LC-233", "cassette_count": 152_243},
    {"code": "LC-270", "carrier_kind": "tray", "carrier_count": 160_162},
    {"code": "LC-307", "plant_name": "Tundra 111", "piece_count": 168_081},
    {"code": "LC-344", "coating_kind": "polyurethane", "panel_count": 176_000},
    {"code": "LC-381", "strain_bp": 2_370},
    {"code": "LC-418", "permit_kind": "escort", "crossing_count": 191_838},
    {"code": "LC-455", "port_name": "Willow 163", "piece_count": 199_757},
    {"code": "LC-492", "piece_count": 207_676},
    {"code": "LC-529", "crane_kind": "floating", "lift_count": 215_595},
    {"code": "LC-566", "works_name": "Juniper 202", "vehicle_count": 223_514},
    {"code": "LC-603", "profile_kind": "freight", "wheelset_count": 231_433},
    {"code": "LC-640", "brake_force_bp": 3_329},
    {"code": "LC-677", "gauge_kind": "metre", "route_count": 247_271},
    {"code": "LC-714", "depot_name": "Slade 254", "vehicle_count": 255_190},
    {"code": "LC-751", "vehicle_count": 263_109},
    {"code": "LC-788", "livery_kind": "lease_white", "panel_count": 271_028},
    {"code": "LC-825", "works_name": "Vetch 293", "engine_count": 278_947},
    {"code": "LC-862", "preservative_kind": "desiccant", "cylinder_count": 286_866},
    {"code": "LC-899", "load_bp": 4_288},
    {"code": "LC-936", "certificate_kind": "nox", "survey_count": 302_704},
    {"code": "LC-973", "quay_name": "Aspen 345", "engine_count": 310_623},
    {"code": "LC-1010", "engine_count": 318_542},
    {"code": "LC-1047", "kit_kind": "overhaul", "crate_count": 326_461},
    {"code": "LC-1084", "factory_name": "Dunlin 384", "unit_count": 334_380},
    {"code": "LC-1121", "oil_kind": "synthetic_ester", "tank_count": 342_299},
    {"code": "LC-1158", "withstand_bp": 5_247},
    {"code": "LC-1195", "survey_kind": "bridge", "crossing_count": 358_137},
    {"code": "LC-1232", "substation_name": "Heron 436", "unit_count": 366_056},
    {"code": "LC-1269", "unit_count": 373_975},
    {"code": "LC-1306", "bushing_kind": "dry_type", "crate_count": 381_894},
    {"code": "LC-1343", "factory_name": "Kite 475", "rack_count": 389_813},
    {"code": "LC-1380", "integration_kind": "storage", "node_count": 397_732},
    {"code": "LC-1417", "load_bp": 6_206},
    {"code": "LC-1454", "permit_kind": "power_shutdown", "visit_count": 413_570},
    {"code": "LC-1491", "hall_name": "Onyx 527", "rack_count": 421_489},
    {"code": "LC-1528", "rack_count": 429_408},
    {"code": "LC-1565", "battery_kind": "nickel_zinc", "module_count": 437_327},
    {"code": "LC-1602", "factory_name": "Raven 566", "scanner_count": 445_246},
    {"code": "LC-1639", "coolant_kind": "helium", "magnet_count": 453_165},
    {"code": "LC-1676", "uniformity_bp": 7_165},
    {"code": "LC-1713", "licence_kind": "radiation_source", "site_count": 469_003},
    {"code": "LC-1750", "hospital_name": "Verbena 618", "scanner_count": 476_922},
    {"code": "LC-1787", "scanner_count": 484_841},
    {"code": "LC-1824", "shielding_kind": "rf_cage", "panel_count": 492_760},
]


@pytest.mark.parametrize(
    "case,overrides", list(zip(CASES, OVERRIDES, strict=True)), ids=[case[0] for case in CASES]
)
def test_child_lifecycle(engine: Engine, case, overrides) -> None:
    entity, moves, remaining, refused = case
    row = assert_behaviour(engine, entity, moves, **overrides)
    for state in remaining.split(">") if remaining else ():
        row = engine.transition(ACTOR, entity, row["id"], state)
        assert row["state"] == state
        assert engine.get(ACTOR, entity, row["id"])["state"] == state
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, row["id"], refused)


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_child_required_fields(engine: Engine, case) -> None:
    entity = case[0]
    payload = payload_for(engine, entity)
    required = [f.name for f in catalog.entity(entity).fields if f.required]
    assert len(required) >= 2
    for field in required:
        incomplete = {k: v for k, v in payload.items() if k != field}
        with pytest.raises(DomainError) as caught:
            engine.create(ACTOR, entity, incomplete)
        assert caught.value.code == "missing_field"
        assert caught.value.message == f"{entity}.{field} is required"


# (entity, field, refused value, code, message kind), one per area
BAD_PAYLOADS = [
    ("chip_carrier_inspection", "carrier_kind", "not_a_carrier_kind", "bad_value", "enum"),
    ("turbine_component_coating_run", "panel_count", -7, "bad_value", "negative"),
    ("rolling_stock_depot_receipt", "code", "   ", "bad_value", "blank"),
    ("ship_engine_crating_order", "bogus_4", 4, "unknown_field", "unknown"),
    (
        "power_transformer_factory_lot",
        "power_transformer_consignment",
        999995,
        "unknown_reference",
        "dangling",
    ),
    ("data_centre_burn_in_test", "load_bp", -19, "bad_value", "negative"),
    ("medical_imaging_shielding_kit", "shielding_kind", "bogus", "bad_value", "enum"),
]


@pytest.mark.parametrize("case", BAD_PAYLOADS, ids=[f"{c[0]}-{c[1]}" for c in BAD_PAYLOADS])
def test_child_refused_payloads(engine: Engine, case) -> None:
    entity, field, value, code, kind = case
    if kind == "enum":
        choices = catalog.entity(entity).field(field).choices
        message = f"{entity}.{field} must be one of {', '.join(choices)}"
    elif kind == "negative":
        message = f"{entity}.{field} must be >= 0"
    elif kind == "blank":
        message = f"{entity}.{field} must be non-blank text"
    elif kind == "unknown":
        message = f"{entity} has no field {field!r}"
    else:
        value = f"{field}-{value}"
        message = f"{field} {value!r} does not exist"
    payload = payload_for(engine, entity, **{field: value})
    with pytest.raises(DomainError) as caught:
        engine.create(ACTOR, entity, payload)
    assert (caught.value.code, caught.value.message) == (code, message)


@pytest.mark.parametrize(
    "entity,state",
    [
        ("chip_dicing_run", "sintered"),
        ("turbine_component_crane_booking", "teleported"),
        ("rolling_stock_paint_shop_order", "varnished"),
        ("ship_engine_preservation_run", "pickled"),
        ("power_transformer_oil_fill_run", "carbonated"),
        ("data_centre_battery_string", "overcharged"),
        ("medical_imaging_magnet_cooldown_run", "quenched"),
    ],
)
def test_child_unknown_state(engine: Engine, seed, entity: str, state: str) -> None:
    row = seed(entity)
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, row["id"], state)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        f"{entity} has no state {state!r}",
    )
