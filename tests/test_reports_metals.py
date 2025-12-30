"""Exact report outcomes for the metals commodity areas."""

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_zinc_concentrate_logistics import (
    zinc_concentrate_logistics_pipeline,
    zinc_concentrate_logistics_by_concentrate_kind,
    zinc_concentrate_logistics_stockpile_lot_costs,
)
from manifestline.reports_lead_concentrate_logistics import (
    lead_concentrate_logistics_pipeline,
    lead_concentrate_logistics_by_concentrate_kind,
    lead_concentrate_logistics_stockpile_lot_costs,
)
from manifestline.reports_tin_concentrate_logistics import (
    tin_concentrate_logistics_pipeline,
    tin_concentrate_logistics_by_concentrate_kind,
    tin_concentrate_logistics_drum_lot_costs,
)
from manifestline.reports_cobalt_logistics import (
    cobalt_logistics_pipeline,
    cobalt_logistics_by_product_kind,
    cobalt_logistics_feed_lot_costs,
)
from manifestline.reports_tungsten_logistics import (
    tungsten_logistics_pipeline,
    tungsten_logistics_by_concentrate_kind,
    tungsten_logistics_concentrate_lot_costs,
)
from manifestline.reports_molybdenum_logistics import (
    molybdenum_logistics_pipeline,
    molybdenum_logistics_by_product_kind,
    molybdenum_logistics_concentrate_lot_costs,
)
from manifestline.reports_vanadium_logistics import (
    vanadium_logistics_pipeline,
    vanadium_logistics_by_product_kind,
    vanadium_logistics_slag_lot_costs,
)


def test_zinc_concentrate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "zinc_concentrate_consignment",
        {
            "reference": "ZNC-704-R1",
            "concentrate_kind": "sphalerite",
            "destination_kind": "smelter",
            "freight_cents": 1845000,
        },
        {
            "reference": "ZNC-704-R2",
            "concentrate_kind": "marmatite",
            "destination_kind": "smelter",
            "freight_cents": 922500,
        },
    )
    child = seed(
        "zinc_concentrate_stockpile_lot",
        zinc_concentrate_consignment=pid,
        **{
            "code": "ZSL-17-R1",
            "terminal_name": "North concentrate terminal",
            "bag_count": 1440,
            "concentrate_grams": 1440000000,
            "lot_cents": 392000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "zinc_concentrate_stockpile_lot", child["id"], "blended")
    engine.transition(ACTOR, "zinc_concentrate_stockpile_lot", child["id"], "stockpiled")
    engine.transition(ACTOR, "zinc_concentrate_stockpile_lot", child["id"], "loaded")
    seed(
        "zinc_concentrate_assay_certificate",
        zinc_concentrate_consignment=pid,
        **{
            "code": "ZAC-35-R1",
            "zinc_grade_bp": 5200,
            "moisture_bp": 820,
            "sample_count": 42,
            "assay_cents": 64000,
            "assayed_on": "2029-08-28",
        },
    )
    assert zinc_concentrate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "zinc_concentrate_stockpile_lot_by_terminal_name": {"North concentrate terminal": 1},
        "zinc_concentrate_assay_certificate_by_state": {"sampled": 1},
    }
    assert zinc_concentrate_logistics_by_concentrate_kind(engine, ACTOR) == {
        "freight_cents_by_concentrate_kind": {"sphalerite": 1845000},
        "freight_total_cents": 2767500,
        "freight_known": 2,
    }
    assert zinc_concentrate_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_zinc_concentrate_stockpile_lot_totals": {"lot_cents": 392000, "bag_count": 1440},
        "assay_cents_by_state": {"sampled": 64000},
    }


def test_lead_concentrate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lead_concentrate_consignment",
        {
            "reference": "PBC-704-R1",
            "concentrate_kind": "silver_bearing",
            "destination_kind": "primary_smelter",
            "freight_cents": 1598000,
        },
        {
            "reference": "PBC-704-R2",
            "concentrate_kind": "galena",
            "destination_kind": "primary_smelter",
            "freight_cents": 799000,
        },
    )
    child = seed(
        "lead_concentrate_stockpile_lot",
        lead_concentrate_consignment=pid,
        **{
            "code": "PSL-17-R1",
            "terminal_name": "Sealed concentrate terminal",
            "bag_count": 1080,
            "concentrate_grams": 1188000000,
            "lot_cents": 341000,
            "received_on": "2029-09-18",
        },
    )
    engine.transition(ACTOR, "lead_concentrate_stockpile_lot", child["id"], "blended")
    engine.transition(ACTOR, "lead_concentrate_stockpile_lot", child["id"], "stockpiled")
    engine.transition(ACTOR, "lead_concentrate_stockpile_lot", child["id"], "loaded")
    seed(
        "lead_concentrate_assay_certificate",
        lead_concentrate_consignment=pid,
        **{
            "code": "PAC-35-R1",
            "lead_grade_bp": 6400,
            "moisture_bp": 610,
            "sample_count": 40,
            "assay_cents": 68000,
            "assayed_on": "2029-09-26",
        },
    )
    assert lead_concentrate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "lead_concentrate_stockpile_lot_by_terminal_name": {"Sealed concentrate terminal": 1},
        "lead_concentrate_assay_certificate_by_state": {"sampled": 1},
    }
    assert lead_concentrate_logistics_by_concentrate_kind(engine, ACTOR) == {
        "freight_cents_by_concentrate_kind": {"silver_bearing": 1598000},
        "freight_total_cents": 2397000,
        "freight_known": 2,
    }
    assert lead_concentrate_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_lead_concentrate_stockpile_lot_totals": {"lot_cents": 341000, "bag_count": 1080},
        "assay_cents_by_state": {"sampled": 68000},
    }


def test_tin_concentrate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tin_concentrate_consignment",
        {
            "reference": "SNC-704-R1",
            "concentrate_kind": "cassiterite",
            "destination_kind": "smelter",
            "freight_cents": 1246000,
        },
        {
            "reference": "SNC-704-R2",
            "concentrate_kind": "stannite_bearing",
            "destination_kind": "smelter",
            "freight_cents": 623000,
        },
    )
    child = seed(
        "tin_concentrate_drum_lot",
        tin_concentrate_consignment=pid,
        **{
            "code": "SDL-17-R1",
            "mine_name": "Alluvial tin mine",
            "drum_count": 720,
            "concentrate_grams": 180000000,
            "lot_cents": 287000,
            "received_on": "2029-07-23",
        },
    )
    engine.transition(ACTOR, "tin_concentrate_drum_lot", child["id"], "sorted")
    engine.transition(ACTOR, "tin_concentrate_drum_lot", child["id"], "drummed")
    engine.transition(ACTOR, "tin_concentrate_drum_lot", child["id"], "loaded")
    seed(
        "tin_concentrate_assay_certificate",
        tin_concentrate_consignment=pid,
        **{
            "code": "SAC-35-R1",
            "tin_grade_bp": 6800,
            "moisture_bp": 290,
            "sample_count": 38,
            "assay_cents": 59000,
            "assayed_on": "2029-07-31",
        },
    )
    assert tin_concentrate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "tin_concentrate_drum_lot_by_mine_name": {"Alluvial tin mine": 1},
        "tin_concentrate_assay_certificate_by_state": {"sampled": 1},
    }
    assert tin_concentrate_logistics_by_concentrate_kind(engine, ACTOR) == {
        "freight_cents_by_concentrate_kind": {"cassiterite": 1246000},
        "freight_total_cents": 1869000,
        "freight_known": 2,
    }
    assert tin_concentrate_logistics_drum_lot_costs(engine, ACTOR) == {
        "loaded_tin_concentrate_drum_lot_totals": {"lot_cents": 287000, "drum_count": 720},
        "assay_cents_by_state": {"sampled": 59000},
    }


def test_cobalt_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cobalt_consignment",
        {
            "reference": "COB-704-R1",
            "product_kind": "cobalt_hydroxide",
            "destination_kind": "battery_precursor_plant",
            "freight_cents": 2134000,
        },
        {
            "reference": "COB-704-R2",
            "product_kind": "cobalt_sulfate",
            "destination_kind": "battery_precursor_plant",
            "freight_cents": 1067000,
        },
    )
    child = seed(
        "cobalt_feed_lot",
        cobalt_consignment=pid,
        **{
            "code": "CFL-17-R1",
            "plant_name": "Copperbelt cobalt plant",
            "drum_count": 640,
            "feed_grams": 160000000,
            "lot_cents": 418000,
            "received_on": "2029-10-21",
        },
    )
    engine.transition(ACTOR, "cobalt_feed_lot", child["id"], "filtered")
    engine.transition(ACTOR, "cobalt_feed_lot", child["id"], "dried")
    engine.transition(ACTOR, "cobalt_feed_lot", child["id"], "loaded")
    seed(
        "cobalt_assay_certificate",
        cobalt_consignment=pid,
        **{
            "code": "CAC-35-R1",
            "laboratory_name": "Metals assay laboratory",
            "cobalt_grade_bp": 3800,
            "moisture_bp": 1240,
            "sample_count": 46,
            "assay_cents": 72000,
            "sampled_on": "2029-10-29",
        },
    )
    assert cobalt_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "cobalt_feed_lot_by_plant_name": {"Copperbelt cobalt plant": 1},
        "cobalt_assay_certificate_by_state": {"sampled": 1},
    }
    assert cobalt_logistics_by_product_kind(engine, ACTOR) == {
        "freight_cents_by_product_kind": {"cobalt_hydroxide": 2134000},
        "freight_total_cents": 3201000,
        "freight_known": 2,
    }
    assert cobalt_logistics_feed_lot_costs(engine, ACTOR) == {
        "loaded_cobalt_feed_lot_totals": {"lot_cents": 418000, "drum_count": 640},
        "assay_cents_by_state": {"sampled": 72000},
    }


def test_tungsten_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tungsten_consignment",
        {
            "reference": "WOL-704-R1",
            "concentrate_kind": "scheelite",
            "destination_kind": "apt_plant",
            "freight_cents": 1728000,
        },
        {
            "reference": "WOL-704-R2",
            "concentrate_kind": "wolframite",
            "destination_kind": "apt_plant",
            "freight_cents": 864000,
        },
    )
    child = seed(
        "tungsten_concentrate_lot",
        tungsten_consignment=pid,
        **{
            "code": "WCL-17-R1",
            "mine_name": "Scheelite tungsten mine",
            "drum_count": 480,
            "concentrate_grams": 120000000,
            "lot_cents": 364000,
            "received_on": "2029-08-26",
        },
    )
    engine.transition(ACTOR, "tungsten_concentrate_lot", child["id"], "upgraded")
    engine.transition(ACTOR, "tungsten_concentrate_lot", child["id"], "drummed")
    engine.transition(ACTOR, "tungsten_concentrate_lot", child["id"], "loaded")
    seed(
        "tungsten_assay_certificate",
        tungsten_consignment=pid,
        **{
            "code": "WAC-35-R1",
            "wo3_grade_bp": 6500,
            "phosphorus_bp": 42,
            "sample_count": 34,
            "assay_cents": 61000,
            "assayed_on": "2029-09-03",
        },
    )
    assert tungsten_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "tungsten_concentrate_lot_by_mine_name": {"Scheelite tungsten mine": 1},
        "tungsten_assay_certificate_by_state": {"sampled": 1},
    }
    assert tungsten_logistics_by_concentrate_kind(engine, ACTOR) == {
        "freight_cents_by_concentrate_kind": {"scheelite": 1728000},
        "freight_total_cents": 2592000,
        "freight_known": 2,
    }
    assert tungsten_logistics_concentrate_lot_costs(engine, ACTOR) == {
        "loaded_tungsten_concentrate_lot_totals": {"lot_cents": 364000, "drum_count": 480},
        "assay_cents_by_state": {"sampled": 61000},
    }


def test_molybdenum_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "molybdenum_consignment",
        {
            "reference": "MOL-704-R1",
            "product_kind": "molybdenite_concentrate",
            "destination_kind": "roaster",
            "freight_cents": 1492000,
        },
        {
            "reference": "MOL-704-R2",
            "product_kind": "molybdenum_oxide",
            "destination_kind": "roaster",
            "freight_cents": 746000,
        },
    )
    child = seed(
        "molybdenite_concentrate_lot",
        molybdenum_consignment=pid,
        **{
            "code": "MCL-17-R1",
            "mine_name": "Porphyry molybdenum mine",
            "drum_count": 560,
            "concentrate_grams": 140000000,
            "lot_cents": 331000,
            "received_on": "2029-09-23",
        },
    )
    engine.transition(ACTOR, "molybdenite_concentrate_lot", child["id"], "floated")
    engine.transition(ACTOR, "molybdenite_concentrate_lot", child["id"], "dried")
    engine.transition(ACTOR, "molybdenite_concentrate_lot", child["id"], "loaded")
    seed(
        "molybdenum_assay_certificate",
        molybdenum_consignment=pid,
        **{
            "code": "MAC-35-R1",
            "molybdenum_grade_bp": 5400,
            "rhenium_bp": 18,
            "sample_count": 36,
            "assay_cents": 66000,
            "assayed_on": "2029-10-01",
        },
    )
    assert molybdenum_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "molybdenite_concentrate_lot_by_mine_name": {"Porphyry molybdenum mine": 1},
        "molybdenum_assay_certificate_by_state": {"sampled": 1},
    }
    assert molybdenum_logistics_by_product_kind(engine, ACTOR) == {
        "freight_cents_by_product_kind": {"molybdenite_concentrate": 1492000},
        "freight_total_cents": 2238000,
        "freight_known": 2,
    }
    assert molybdenum_logistics_concentrate_lot_costs(engine, ACTOR) == {
        "loaded_molybdenite_concentrate_lot_totals": {"lot_cents": 331000, "drum_count": 560},
        "assay_cents_by_state": {"sampled": 66000},
    }


def test_vanadium_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "vanadium_consignment",
        {
            "reference": "VAN-704-R1",
            "product_kind": "ferrovanadium",
            "destination_kind": "steel_mill",
            "freight_cents": 1364000,
        },
        {
            "reference": "VAN-704-R2",
            "product_kind": "vanadium_pentoxide",
            "destination_kind": "steel_mill",
            "freight_cents": 682000,
        },
    )
    child = seed(
        "vanadium_slag_lot",
        vanadium_consignment=pid,
        **{
            "code": "VSL-17-R1",
            "steelworks_name": "Integrated steelworks",
            "drum_count": 600,
            "slag_grams": 150000000,
            "lot_cents": 298000,
            "received_on": "2029-10-26",
        },
    )
    engine.transition(ACTOR, "vanadium_slag_lot", child["id"], "crushed")
    engine.transition(ACTOR, "vanadium_slag_lot", child["id"], "roasted")
    engine.transition(ACTOR, "vanadium_slag_lot", child["id"], "loaded")
    seed(
        "vanadium_assay_certificate",
        vanadium_consignment=pid,
        **{
            "code": "VAC-35-R1",
            "v2o5_grade_bp": 9800,
            "phosphorus_bp": 24,
            "sample_count": 32,
            "assay_cents": 63000,
            "assayed_on": "2029-11-03",
        },
    )
    assert vanadium_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "vanadium_slag_lot_by_steelworks_name": {"Integrated steelworks": 1},
        "vanadium_assay_certificate_by_state": {"sampled": 1},
    }
    assert vanadium_logistics_by_product_kind(engine, ACTOR) == {
        "freight_cents_by_product_kind": {"ferrovanadium": 1364000},
        "freight_total_cents": 2046000,
        "freight_known": 2,
    }
    assert vanadium_logistics_slag_lot_costs(engine, ACTOR) == {
        "loaded_vanadium_slag_lot_totals": {"lot_cents": 298000, "drum_count": 600},
        "assay_cents_by_state": {"sampled": 63000},
    }
