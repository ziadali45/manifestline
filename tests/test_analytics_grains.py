"""Exact health analytics for the grains commodity areas."""

from conftest import ACTOR
from manifestline.analytics_grains import (
    quinoa_export_logistics_health,
    lentil_trade_logistics_health,
    chickpea_trade_logistics_health,
    soybean_trade_logistics_health,
    maize_export_logistics_health,
    sorghum_trade_logistics_health,
    millet_trade_logistics_health,
)
from manifestline.engine import Engine


def test_quinoa_export_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "quinoa_consignment",
        {
            "reference": "QNO-731-H1",
            "seed_kind": "tricolor",
            "pack_kind": "retail_pouch",
            "bag_count": 2400,
            "freight_cents": 1845000,
        },
        {
            "reference": "QNO-731-H2",
            "seed_kind": "white",
            "pack_kind": "retail_pouch",
            "bag_count": 2400,
            "freight_cents": 922500,
        },
    )
    walk = walker("quinoa_consignment", pid)
    walk("quinoa_moisture_assay", "passed")
    walk("quinoa_moisture_assay", "passed")
    walk("quinoa_moisture_assay", "passed")
    walk("quinoa_moisture_assay", "failed")
    walk(
        "quinoa_harvest_lot",
        "polished",
        harvest_grams=60000000,
        supplier_name="Altiplano quinoa cooperative",
    )
    seed(
        "quinoa_export_declaration",
        quinoa_consignment=pid,
        code="QED-55-H1",
        declaration_kind="organic",
    )
    assert quinoa_export_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_seed_kind": {"tricolor": 1, "white": 1},
        "bag_count": 2400,
        "freight_cents": 1845000,
        "quinoa_moisture_assay_by_state": {"passed": 3, "failed": 1},
        "quinoa_moisture_assay_pass_bp": 7500,
        "polished_harvest_grams": 60000000,
        "polished_harvest_grams_by_supplier_name": {"Altiplano quinoa cooperative": 60000000},
        "quinoa_export_declaration_by_declaration_kind": {"organic": 1},
    }


def test_lentil_trade_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "lentil_consignment",
        {
            "reference": "LEN-742-H1",
            "lentil_kind": "green",
            "pack_kind": "bulk_bag",
            "bag_count": 3600,
            "freight_cents": 1498000,
        },
        {
            "reference": "LEN-742-H2",
            "lentil_kind": "red",
            "pack_kind": "bulk_bag",
            "bag_count": 3600,
            "freight_cents": 749000,
        },
    )
    walk = walker("lentil_consignment", pid)
    walk("lentil_moisture_assay", "passed")
    walk("lentil_moisture_assay", "passed")
    walk("lentil_moisture_assay", "passed")
    walk("lentil_moisture_assay", "failed")
    walk(
        "lentil_harvest_lot",
        "polished",
        harvest_grams=90000000,
        supplier_name="Saskatchewan lentil growers",
    )
    seed(
        "lentil_trade_declaration",
        lentil_consignment=pid,
        code="LTD-65-H1",
        declaration_kind="phytosanitary",
    )
    assert lentil_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_lentil_kind": {"green": 1, "red": 1},
        "bag_count": 3600,
        "freight_cents": 1498000,
        "lentil_moisture_assay_by_state": {"passed": 3, "failed": 1},
        "lentil_moisture_assay_pass_bp": 7500,
        "polished_harvest_grams": 90000000,
        "polished_harvest_grams_by_supplier_name": {"Saskatchewan lentil growers": 90000000},
        "lentil_trade_declaration_by_declaration_kind": {"phytosanitary": 1},
    }


def test_chickpea_trade_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "chickpea_consignment",
        {
            "reference": "CHK-753-H1",
            "chickpea_kind": "kabuli",
            "pack_kind": "retail_pouch",
            "bag_count": 2800,
            "freight_cents": 1326000,
        },
        {
            "reference": "CHK-753-H2",
            "chickpea_kind": "desi",
            "pack_kind": "retail_pouch",
            "bag_count": 2800,
            "freight_cents": 663000,
        },
    )
    walk = walker("chickpea_consignment", pid)
    walk("chickpea_moisture_assay", "passed")
    walk("chickpea_moisture_assay", "passed")
    walk("chickpea_moisture_assay", "passed")
    walk("chickpea_moisture_assay", "failed")
    walk(
        "chickpea_harvest_lot",
        "polished",
        harvest_grams=70000000,
        supplier_name="Mersin chickpea cooperative",
    )
    seed(
        "chickpea_trade_declaration",
        chickpea_consignment=pid,
        code="CTD-67-H1",
        declaration_kind="origin",
    )
    assert chickpea_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_chickpea_kind": {"kabuli": 1, "desi": 1},
        "bag_count": 2800,
        "freight_cents": 1326000,
        "chickpea_moisture_assay_by_state": {"passed": 3, "failed": 1},
        "chickpea_moisture_assay_pass_bp": 7500,
        "polished_harvest_grams": 70000000,
        "polished_harvest_grams_by_supplier_name": {"Mersin chickpea cooperative": 70000000},
        "chickpea_trade_declaration_by_declaration_kind": {"origin": 1},
    }


def test_soybean_trade_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "soybean_consignment",
        {
            "reference": "SOY-764-H1",
            "soybean_kind": "high_protein",
            "format_kind": "container_bag",
            "bag_count": 5200,
            "freight_cents": 2174000,
        },
        {
            "reference": "SOY-764-H2",
            "soybean_kind": "yellow",
            "format_kind": "container_bag",
            "bag_count": 5200,
            "freight_cents": 1087000,
        },
    )
    walk = walker("soybean_consignment", pid)
    walk("soybean_protein_assay", "passed")
    walk("soybean_protein_assay", "passed")
    walk("soybean_protein_assay", "passed")
    walk("soybean_protein_assay", "failed")
    walk(
        "soybean_harvest_lot",
        "graded",
        harvest_grams=130000000,
        supplier_name="Parana soybean elevator",
    )
    seed(
        "soybean_trade_declaration",
        soybean_consignment=pid,
        code="STD-69-H1",
        declaration_kind="non_gmo",
    )
    assert soybean_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_soybean_kind": {"high_protein": 1, "yellow": 1},
        "bag_count": 5200,
        "freight_cents": 2174000,
        "soybean_protein_assay_by_state": {"passed": 3, "failed": 1},
        "soybean_protein_assay_pass_bp": 7500,
        "graded_harvest_grams": 130000000,
        "graded_harvest_grams_by_supplier_name": {"Parana soybean elevator": 130000000},
        "soybean_trade_declaration_by_declaration_kind": {"non_gmo": 1},
    }


def test_maize_export_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "maize_export_shipment",
        {
            "reference": "MAI-775-H1",
            "maize_kind": "yellow",
            "grade_class": "grade_two",
            "wagon_count": 420,
            "freight_cents": 2860000,
        },
        {
            "reference": "MAI-775-H2",
            "maize_kind": "white",
            "grade_class": "grade_two",
            "wagon_count": 420,
            "freight_cents": 1430000,
        },
    )
    walk = walker("maize_export_shipment", pid)
    walk("maize_quality_assay", "passed")
    walk("maize_quality_assay", "passed")
    walk("maize_quality_assay", "passed")
    walk("maize_quality_assay", "failed")
    walk(
        "maize_elevator_lot",
        "loaded",
        elevator_grams=25200000000,
        elevator_name="Dnipro maize elevator",
    )
    seed(
        "maize_export_declaration",
        maize_export_shipment=pid,
        code="MED-71-H1",
        declaration_kind="phytosanitary",
    )
    assert maize_export_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_maize_kind": {"yellow": 1, "white": 1},
        "wagon_count": 420,
        "freight_cents": 2860000,
        "maize_quality_assay_by_state": {"passed": 3, "failed": 1},
        "maize_quality_assay_pass_bp": 7500,
        "loaded_elevator_grams": 25200000000,
        "loaded_elevator_grams_by_elevator_name": {"Dnipro maize elevator": 25200000000},
        "maize_export_declaration_by_declaration_kind": {"phytosanitary": 1},
    }


def test_sorghum_trade_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "sorghum_consignment",
        {
            "reference": "SOR-786-H1",
            "sorghum_kind": "white",
            "pack_kind": "bulk_bag",
            "bag_count": 3000,
            "freight_cents": 1142000,
        },
        {
            "reference": "SOR-786-H2",
            "sorghum_kind": "red",
            "pack_kind": "bulk_bag",
            "bag_count": 3000,
            "freight_cents": 571000,
        },
    )
    walk = walker("sorghum_consignment", pid)
    walk("sorghum_tannin_assay", "passed")
    walk("sorghum_tannin_assay", "passed")
    walk("sorghum_tannin_assay", "passed")
    walk("sorghum_tannin_assay", "failed")
    walk(
        "sorghum_harvest_lot",
        "polished",
        harvest_grams=75000000,
        supplier_name="Kansas sorghum growers",
    )
    seed(
        "sorghum_trade_declaration",
        sorghum_consignment=pid,
        code="SOD-73-H1",
        declaration_kind="tannin_content",
    )
    assert sorghum_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_sorghum_kind": {"white": 1, "red": 1},
        "bag_count": 3000,
        "freight_cents": 1142000,
        "sorghum_tannin_assay_by_state": {"passed": 3, "failed": 1},
        "sorghum_tannin_assay_pass_bp": 7500,
        "polished_harvest_grams": 75000000,
        "polished_harvest_grams_by_supplier_name": {"Kansas sorghum growers": 75000000},
        "sorghum_trade_declaration_by_declaration_kind": {"tannin_content": 1},
    }


def test_millet_trade_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "millet_consignment",
        {
            "reference": "MIL-797-H1",
            "millet_kind": "pearl",
            "pack_kind": "flour_bag",
            "bag_count": 2200,
            "freight_cents": 986000,
        },
        {
            "reference": "MIL-797-H2",
            "millet_kind": "finger",
            "pack_kind": "flour_bag",
            "bag_count": 2200,
            "freight_cents": 493000,
        },
    )
    walk = walker("millet_consignment", pid)
    walk("millet_moisture_assay", "passed")
    walk("millet_moisture_assay", "passed")
    walk("millet_moisture_assay", "passed")
    walk("millet_moisture_assay", "failed")
    walk(
        "millet_harvest_lot",
        "polished",
        harvest_grams=55000000,
        supplier_name="Maradi millet cooperative",
    )
    seed(
        "millet_trade_declaration",
        millet_consignment=pid,
        code="MIT-75-H1",
        declaration_kind="gluten_free",
    )
    assert millet_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_millet_kind": {"pearl": 1, "finger": 1},
        "bag_count": 2200,
        "freight_cents": 986000,
        "millet_moisture_assay_by_state": {"passed": 3, "failed": 1},
        "millet_moisture_assay_pass_bp": 7500,
        "polished_harvest_grams": 55000000,
        "polished_harvest_grams_by_supplier_name": {"Maradi millet cooperative": 55000000},
        "millet_trade_declaration_by_declaration_kind": {"gluten_free": 1},
    }
