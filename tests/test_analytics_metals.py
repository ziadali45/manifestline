"""Exact health analytics for the metals commodity areas."""

from conftest import ACTOR
from manifestline.analytics_metals import (
    zinc_concentrate_logistics_health,
    lead_concentrate_logistics_health,
    tin_concentrate_logistics_health,
    cobalt_logistics_health,
    tungsten_logistics_health,
    molybdenum_logistics_health,
    vanadium_logistics_health,
)
from manifestline.engine import Engine


def test_zinc_concentrate_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "zinc_concentrate_consignment",
        {
            "reference": "ZNC-704-H1",
            "concentrate_kind": "sphalerite",
            "destination_kind": "smelter",
            "bag_count": 1440,
            "freight_cents": 1845000,
        },
        {
            "reference": "ZNC-704-H2",
            "concentrate_kind": "marmatite",
            "destination_kind": "smelter",
            "bag_count": 1440,
            "freight_cents": 922500,
        },
    )
    walk = walker("zinc_concentrate_consignment", pid)
    walk("zinc_concentrate_assay_certificate", "passed")
    walk("zinc_concentrate_assay_certificate", "passed")
    walk("zinc_concentrate_assay_certificate", "passed")
    walk("zinc_concentrate_assay_certificate", "failed")
    walk(
        "zinc_concentrate_stockpile_lot",
        "loaded",
        concentrate_grams=1440000000,
        terminal_name="North concentrate terminal",
    )
    seed(
        "zinc_concentrate_imsbc_declaration",
        zinc_concentrate_consignment=pid,
        code="ZID-53-H1",
        cargo_group="group_a_and_b",
    )
    assert zinc_concentrate_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_concentrate_kind": {"sphalerite": 1, "marmatite": 1},
        "bag_count": 1440,
        "freight_cents": 1845000,
        "zinc_concentrate_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "zinc_concentrate_assay_certificate_pass_bp": 7500,
        "loaded_concentrate_grams": 1440000000,
        "loaded_concentrate_grams_by_terminal_name": {"North concentrate terminal": 1440000000},
        "zinc_concentrate_imsbc_declaration_by_cargo_group": {"group_a_and_b": 1},
    }


def test_lead_concentrate_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "lead_concentrate_consignment",
        {
            "reference": "PBC-704-H1",
            "concentrate_kind": "silver_bearing",
            "destination_kind": "primary_smelter",
            "bag_count": 1080,
            "freight_cents": 1598000,
        },
        {
            "reference": "PBC-704-H2",
            "concentrate_kind": "galena",
            "destination_kind": "primary_smelter",
            "bag_count": 1080,
            "freight_cents": 799000,
        },
    )
    walk = walker("lead_concentrate_consignment", pid)
    walk("lead_concentrate_assay_certificate", "passed")
    walk("lead_concentrate_assay_certificate", "passed")
    walk("lead_concentrate_assay_certificate", "passed")
    walk("lead_concentrate_assay_certificate", "failed")
    walk(
        "lead_concentrate_stockpile_lot",
        "loaded",
        concentrate_grams=1188000000,
        terminal_name="Sealed concentrate terminal",
    )
    seed(
        "lead_concentrate_hazard_declaration",
        lead_concentrate_consignment=pid,
        code="PHD-53-H1",
        hazard_class="environmental_hazard",
    )
    assert lead_concentrate_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_concentrate_kind": {"silver_bearing": 1, "galena": 1},
        "bag_count": 1080,
        "freight_cents": 1598000,
        "lead_concentrate_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "lead_concentrate_assay_certificate_pass_bp": 7500,
        "loaded_concentrate_grams": 1188000000,
        "loaded_concentrate_grams_by_terminal_name": {"Sealed concentrate terminal": 1188000000},
        "lead_concentrate_hazard_declaration_by_hazard_class": {"environmental_hazard": 1},
    }


def test_tin_concentrate_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "tin_concentrate_consignment",
        {
            "reference": "SNC-704-H1",
            "concentrate_kind": "cassiterite",
            "destination_kind": "smelter",
            "drum_count": 720,
            "freight_cents": 1246000,
        },
        {
            "reference": "SNC-704-H2",
            "concentrate_kind": "stannite_bearing",
            "destination_kind": "smelter",
            "drum_count": 720,
            "freight_cents": 623000,
        },
    )
    walk = walker("tin_concentrate_consignment", pid)
    walk("tin_concentrate_assay_certificate", "passed")
    walk("tin_concentrate_assay_certificate", "passed")
    walk("tin_concentrate_assay_certificate", "passed")
    walk("tin_concentrate_assay_certificate", "failed")
    walk(
        "tin_concentrate_drum_lot",
        "loaded",
        concentrate_grams=180000000,
        mine_name="Alluvial tin mine",
    )
    seed(
        "tin_concentrate_origin_declaration",
        tin_concentrate_consignment=pid,
        code="SOD-53-H1",
        declaration_kind="mine_origin",
    )
    assert tin_concentrate_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_concentrate_kind": {"cassiterite": 1, "stannite_bearing": 1},
        "drum_count": 720,
        "freight_cents": 1246000,
        "tin_concentrate_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "tin_concentrate_assay_certificate_pass_bp": 7500,
        "loaded_concentrate_grams": 180000000,
        "loaded_concentrate_grams_by_mine_name": {"Alluvial tin mine": 180000000},
        "tin_concentrate_origin_declaration_by_declaration_kind": {"mine_origin": 1},
    }


def test_cobalt_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "cobalt_consignment",
        {
            "reference": "COB-704-H1",
            "product_kind": "cobalt_hydroxide",
            "destination_kind": "battery_precursor_plant",
            "drum_count": 640,
            "freight_cents": 2134000,
        },
        {
            "reference": "COB-704-H2",
            "product_kind": "cobalt_sulfate",
            "destination_kind": "battery_precursor_plant",
            "drum_count": 640,
            "freight_cents": 1067000,
        },
    )
    walk = walker("cobalt_consignment", pid)
    walk("cobalt_assay_certificate", "passed")
    walk("cobalt_assay_certificate", "passed")
    walk("cobalt_assay_certificate", "passed")
    walk("cobalt_assay_certificate", "failed")
    walk("cobalt_feed_lot", "loaded", feed_grams=160000000, plant_name="Copperbelt cobalt plant")
    seed(
        "cobalt_due_diligence_declaration",
        cobalt_consignment=pid,
        code="CDD-53-H1",
        audit_scheme="oecd",
    )
    assert cobalt_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_product_kind": {"cobalt_hydroxide": 1, "cobalt_sulfate": 1},
        "drum_count": 640,
        "freight_cents": 2134000,
        "cobalt_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "cobalt_assay_certificate_pass_bp": 7500,
        "loaded_feed_grams": 160000000,
        "loaded_feed_grams_by_plant_name": {"Copperbelt cobalt plant": 160000000},
        "cobalt_due_diligence_declaration_by_audit_scheme": {"oecd": 1},
    }


def test_tungsten_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "tungsten_consignment",
        {
            "reference": "WOL-704-H1",
            "concentrate_kind": "scheelite",
            "destination_kind": "apt_plant",
            "drum_count": 480,
            "freight_cents": 1728000,
        },
        {
            "reference": "WOL-704-H2",
            "concentrate_kind": "wolframite",
            "destination_kind": "apt_plant",
            "drum_count": 480,
            "freight_cents": 864000,
        },
    )
    walk = walker("tungsten_consignment", pid)
    walk("tungsten_assay_certificate", "passed")
    walk("tungsten_assay_certificate", "passed")
    walk("tungsten_assay_certificate", "passed")
    walk("tungsten_assay_certificate", "failed")
    walk(
        "tungsten_concentrate_lot",
        "loaded",
        concentrate_grams=120000000,
        mine_name="Scheelite tungsten mine",
    )
    seed(
        "tungsten_conflict_minerals_declaration",
        tungsten_consignment=pid,
        code="WCD-53-H1",
        declaration_kind="conflict_minerals",
    )
    assert tungsten_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_concentrate_kind": {"scheelite": 1, "wolframite": 1},
        "drum_count": 480,
        "freight_cents": 1728000,
        "tungsten_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "tungsten_assay_certificate_pass_bp": 7500,
        "loaded_concentrate_grams": 120000000,
        "loaded_concentrate_grams_by_mine_name": {"Scheelite tungsten mine": 120000000},
        "tungsten_conflict_minerals_declaration_by_declaration_kind": {"conflict_minerals": 1},
    }


def test_molybdenum_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "molybdenum_consignment",
        {
            "reference": "MOL-704-H1",
            "product_kind": "molybdenite_concentrate",
            "destination_kind": "roaster",
            "drum_count": 560,
            "freight_cents": 1492000,
        },
        {
            "reference": "MOL-704-H2",
            "product_kind": "molybdenum_oxide",
            "destination_kind": "roaster",
            "drum_count": 560,
            "freight_cents": 746000,
        },
    )
    walk = walker("molybdenum_consignment", pid)
    walk("molybdenum_assay_certificate", "passed")
    walk("molybdenum_assay_certificate", "passed")
    walk("molybdenum_assay_certificate", "passed")
    walk("molybdenum_assay_certificate", "failed")
    walk(
        "molybdenite_concentrate_lot",
        "loaded",
        concentrate_grams=140000000,
        mine_name="Porphyry molybdenum mine",
    )
    seed(
        "molybdenum_export_declaration",
        molybdenum_consignment=pid,
        code="MED-53-H1",
        declaration_kind="export_permit",
    )
    assert molybdenum_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_product_kind": {"molybdenite_concentrate": 1, "molybdenum_oxide": 1},
        "drum_count": 560,
        "freight_cents": 1492000,
        "molybdenum_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "molybdenum_assay_certificate_pass_bp": 7500,
        "loaded_concentrate_grams": 140000000,
        "loaded_concentrate_grams_by_mine_name": {"Porphyry molybdenum mine": 140000000},
        "molybdenum_export_declaration_by_declaration_kind": {"export_permit": 1},
    }


def test_vanadium_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "vanadium_consignment",
        {
            "reference": "VAN-704-H1",
            "product_kind": "ferrovanadium",
            "destination_kind": "steel_mill",
            "drum_count": 600,
            "freight_cents": 1364000,
        },
        {
            "reference": "VAN-704-H2",
            "product_kind": "vanadium_pentoxide",
            "destination_kind": "steel_mill",
            "drum_count": 600,
            "freight_cents": 682000,
        },
    )
    walk = walker("vanadium_consignment", pid)
    walk("vanadium_assay_certificate", "passed")
    walk("vanadium_assay_certificate", "passed")
    walk("vanadium_assay_certificate", "passed")
    walk("vanadium_assay_certificate", "failed")
    walk(
        "vanadium_slag_lot", "loaded", slag_grams=150000000, steelworks_name="Integrated steelworks"
    )
    seed(
        "vanadium_hazard_declaration",
        vanadium_consignment=pid,
        code="VHD-53-H1",
        hazard_class="toxic",
    )
    assert vanadium_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_product_kind": {"ferrovanadium": 1, "vanadium_pentoxide": 1},
        "drum_count": 600,
        "freight_cents": 1364000,
        "vanadium_assay_certificate_by_state": {"passed": 3, "failed": 1},
        "vanadium_assay_certificate_pass_bp": 7500,
        "loaded_slag_grams": 150000000,
        "loaded_slag_grams_by_steelworks_name": {"Integrated steelworks": 150000000},
        "vanadium_hazard_declaration_by_hazard_class": {"toxic": 1},
    }
