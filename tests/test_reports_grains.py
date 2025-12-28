"""Exact report outcomes for the grains commodity areas."""

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_quinoa_export_logistics import (
    quinoa_export_logistics_pipeline,
    quinoa_export_logistics_by_seed_kind,
    quinoa_export_logistics_harvest_lot_costs,
)
from manifestline.reports_lentil_trade_logistics import (
    lentil_trade_logistics_pipeline,
    lentil_trade_logistics_by_lentil_kind,
    lentil_trade_logistics_harvest_lot_costs,
)
from manifestline.reports_chickpea_trade_logistics import (
    chickpea_trade_logistics_pipeline,
    chickpea_trade_logistics_by_chickpea_kind,
    chickpea_trade_logistics_harvest_lot_costs,
)
from manifestline.reports_soybean_trade_logistics import (
    soybean_trade_logistics_pipeline,
    soybean_trade_logistics_by_soybean_kind,
    soybean_trade_logistics_harvest_lot_costs,
)
from manifestline.reports_maize_export_logistics import (
    maize_export_logistics_pipeline,
    maize_export_logistics_by_maize_kind,
    maize_export_logistics_elevator_lot_costs,
)
from manifestline.reports_sorghum_trade_logistics import (
    sorghum_trade_logistics_pipeline,
    sorghum_trade_logistics_by_sorghum_kind,
    sorghum_trade_logistics_harvest_lot_costs,
)
from manifestline.reports_millet_trade_logistics import (
    millet_trade_logistics_pipeline,
    millet_trade_logistics_by_millet_kind,
    millet_trade_logistics_harvest_lot_costs,
)


def test_quinoa_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "quinoa_consignment",
        {
            "reference": "QNO-731-R1",
            "seed_kind": "tricolor",
            "pack_kind": "retail_pouch",
            "freight_cents": 1845000,
        },
        {
            "reference": "QNO-731-R2",
            "seed_kind": "white",
            "pack_kind": "retail_pouch",
            "freight_cents": 922500,
        },
    )
    child = seed(
        "quinoa_harvest_lot",
        quinoa_consignment=pid,
        **{
            "code": "QHL-19-R1",
            "supplier_name": "Altiplano quinoa cooperative",
            "bag_count": 2400,
            "harvest_grams": 60000000,
            "lot_cents": 642000,
            "received_on": "2030-03-02",
        },
    )
    engine.transition(ACTOR, "quinoa_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "quinoa_harvest_lot", child["id"], "desaponified")
    engine.transition(ACTOR, "quinoa_harvest_lot", child["id"], "polished")
    seed(
        "quinoa_moisture_assay",
        quinoa_consignment=pid,
        **{
            "code": "QMA-37-R1",
            "moisture_bp": 1120,
            "saponin_bp": 85,
            "sample_count": 32,
            "assay_cents": 52000,
            "tested_on": "2030-03-16",
        },
    )
    assert quinoa_export_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "quinoa_harvest_lot_by_supplier_name": {"Altiplano quinoa cooperative": 1},
        "quinoa_moisture_assay_by_state": {"sampled": 1},
    }
    assert quinoa_export_logistics_by_seed_kind(engine, ACTOR) == {
        "freight_cents_by_seed_kind": {"tricolor": 1845000},
        "freight_total_cents": 2767500,
        "freight_known": 2,
    }
    assert quinoa_export_logistics_harvest_lot_costs(engine, ACTOR) == {
        "polished_quinoa_harvest_lot_totals": {"lot_cents": 642000, "bag_count": 2400},
        "assay_cents_by_state": {"sampled": 52000},
    }


def test_lentil_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lentil_consignment",
        {
            "reference": "LEN-742-R1",
            "lentil_kind": "green",
            "pack_kind": "bulk_bag",
            "freight_cents": 1498000,
        },
        {
            "reference": "LEN-742-R2",
            "lentil_kind": "red",
            "pack_kind": "bulk_bag",
            "freight_cents": 749000,
        },
    )
    child = seed(
        "lentil_harvest_lot",
        lentil_consignment=pid,
        **{
            "code": "LHL-21-R1",
            "supplier_name": "Saskatchewan lentil growers",
            "bag_count": 3600,
            "harvest_grams": 90000000,
            "lot_cents": 738000,
            "received_on": "2030-04-03",
        },
    )
    engine.transition(ACTOR, "lentil_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "lentil_harvest_lot", child["id"], "split")
    engine.transition(ACTOR, "lentil_harvest_lot", child["id"], "polished")
    seed(
        "lentil_moisture_assay",
        lentil_consignment=pid,
        **{
            "code": "LMA-43-R1",
            "moisture_bp": 1080,
            "foreign_matter_bp": 140,
            "sample_count": 36,
            "assay_cents": 46000,
            "tested_on": "2030-04-19",
        },
    )
    assert lentil_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "lentil_harvest_lot_by_supplier_name": {"Saskatchewan lentil growers": 1},
        "lentil_moisture_assay_by_state": {"sampled": 1},
    }
    assert lentil_trade_logistics_by_lentil_kind(engine, ACTOR) == {
        "freight_cents_by_lentil_kind": {"green": 1498000},
        "freight_total_cents": 2247000,
        "freight_known": 2,
    }
    assert lentil_trade_logistics_harvest_lot_costs(engine, ACTOR) == {
        "polished_lentil_harvest_lot_totals": {"lot_cents": 738000, "bag_count": 3600},
        "assay_cents_by_state": {"sampled": 46000},
    }


def test_chickpea_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "chickpea_consignment",
        {
            "reference": "CHK-753-R1",
            "chickpea_kind": "kabuli",
            "pack_kind": "retail_pouch",
            "freight_cents": 1326000,
        },
        {
            "reference": "CHK-753-R2",
            "chickpea_kind": "desi",
            "pack_kind": "retail_pouch",
            "freight_cents": 663000,
        },
    )
    child = seed(
        "chickpea_harvest_lot",
        chickpea_consignment=pid,
        **{
            "code": "CHL-23-R1",
            "supplier_name": "Mersin chickpea cooperative",
            "bag_count": 2800,
            "harvest_grams": 70000000,
            "lot_cents": 588000,
            "received_on": "2030-04-28",
        },
    )
    engine.transition(ACTOR, "chickpea_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "chickpea_harvest_lot", child["id"], "graded")
    engine.transition(ACTOR, "chickpea_harvest_lot", child["id"], "polished")
    seed(
        "chickpea_moisture_assay",
        chickpea_consignment=pid,
        **{
            "code": "CMA-45-R1",
            "moisture_bp": 1040,
            "damaged_seed_bp": 210,
            "sample_count": 30,
            "assay_cents": 44000,
            "tested_on": "2030-05-15",
        },
    )
    assert chickpea_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "chickpea_harvest_lot_by_supplier_name": {"Mersin chickpea cooperative": 1},
        "chickpea_moisture_assay_by_state": {"sampled": 1},
    }
    assert chickpea_trade_logistics_by_chickpea_kind(engine, ACTOR) == {
        "freight_cents_by_chickpea_kind": {"kabuli": 1326000},
        "freight_total_cents": 1989000,
        "freight_known": 2,
    }
    assert chickpea_trade_logistics_harvest_lot_costs(engine, ACTOR) == {
        "polished_chickpea_harvest_lot_totals": {"lot_cents": 588000, "bag_count": 2800},
        "assay_cents_by_state": {"sampled": 44000},
    }


def test_soybean_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "soybean_consignment",
        {
            "reference": "SOY-764-R1",
            "soybean_kind": "high_protein",
            "format_kind": "container_bag",
            "freight_cents": 2174000,
        },
        {
            "reference": "SOY-764-R2",
            "soybean_kind": "yellow",
            "format_kind": "container_bag",
            "freight_cents": 1087000,
        },
    )
    child = seed(
        "soybean_harvest_lot",
        soybean_consignment=pid,
        **{
            "code": "SHL-25-R1",
            "supplier_name": "Parana soybean elevator",
            "bag_count": 5200,
            "harvest_grams": 130000000,
            "lot_cents": 1040000,
            "received_on": "2030-05-20",
        },
    )
    engine.transition(ACTOR, "soybean_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "soybean_harvest_lot", child["id"], "dried")
    engine.transition(ACTOR, "soybean_harvest_lot", child["id"], "graded")
    seed(
        "soybean_protein_assay",
        soybean_consignment=pid,
        **{
            "code": "SPA-47-R1",
            "protein_bp": 3680,
            "moisture_bp": 1240,
            "sample_count": 44,
            "assay_cents": 61000,
            "tested_on": "2030-06-08",
        },
    )
    assert soybean_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "soybean_harvest_lot_by_supplier_name": {"Parana soybean elevator": 1},
        "soybean_protein_assay_by_state": {"sampled": 1},
    }
    assert soybean_trade_logistics_by_soybean_kind(engine, ACTOR) == {
        "freight_cents_by_soybean_kind": {"high_protein": 2174000},
        "freight_total_cents": 3261000,
        "freight_known": 2,
    }
    assert soybean_trade_logistics_harvest_lot_costs(engine, ACTOR) == {
        "graded_soybean_harvest_lot_totals": {"lot_cents": 1040000, "bag_count": 5200},
        "assay_cents_by_state": {"sampled": 61000},
    }


def test_maize_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "maize_export_shipment",
        {
            "reference": "MAI-775-R1",
            "maize_kind": "yellow",
            "grade_class": "grade_two",
            "freight_cents": 2860000,
        },
        {
            "reference": "MAI-775-R2",
            "maize_kind": "white",
            "grade_class": "grade_two",
            "freight_cents": 1430000,
        },
    )
    child = seed(
        "maize_elevator_lot",
        maize_export_shipment=pid,
        **{
            "code": "MEL-27-R1",
            "elevator_name": "Dnipro maize elevator",
            "wagon_count": 420,
            "elevator_grams": 25200000000,
            "lot_cents": 1260000,
            "received_on": "2030-07-02",
        },
    )
    engine.transition(ACTOR, "maize_elevator_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "maize_elevator_lot", child["id"], "dried")
    engine.transition(ACTOR, "maize_elevator_lot", child["id"], "loaded")
    seed(
        "maize_quality_assay",
        maize_export_shipment=pid,
        **{
            "code": "MQA-49-R1",
            "moisture_bp": 1380,
            "damaged_kernel_bp": 320,
            "sample_count": 52,
            "assay_cents": 69000,
            "tested_on": "2030-07-20",
        },
    )
    assert maize_export_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "maize_elevator_lot_by_elevator_name": {"Dnipro maize elevator": 1},
        "maize_quality_assay_by_state": {"sampled": 1},
    }
    assert maize_export_logistics_by_maize_kind(engine, ACTOR) == {
        "freight_cents_by_maize_kind": {"yellow": 2860000},
        "freight_total_cents": 4290000,
        "freight_known": 2,
    }
    assert maize_export_logistics_elevator_lot_costs(engine, ACTOR) == {
        "loaded_maize_elevator_lot_totals": {"lot_cents": 1260000, "wagon_count": 420},
        "assay_cents_by_state": {"sampled": 69000},
    }


def test_sorghum_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "sorghum_consignment",
        {
            "reference": "SOR-786-R1",
            "sorghum_kind": "white",
            "pack_kind": "bulk_bag",
            "freight_cents": 1142000,
        },
        {
            "reference": "SOR-786-R2",
            "sorghum_kind": "red",
            "pack_kind": "bulk_bag",
            "freight_cents": 571000,
        },
    )
    child = seed(
        "sorghum_harvest_lot",
        sorghum_consignment=pid,
        **{
            "code": "SOH-29-R1",
            "supplier_name": "Kansas sorghum growers",
            "bag_count": 3000,
            "harvest_grams": 75000000,
            "lot_cents": 495000,
            "received_on": "2030-07-30",
        },
    )
    engine.transition(ACTOR, "sorghum_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "sorghum_harvest_lot", child["id"], "graded")
    engine.transition(ACTOR, "sorghum_harvest_lot", child["id"], "polished")
    seed(
        "sorghum_tannin_assay",
        sorghum_consignment=pid,
        **{
            "code": "SOT-51-R1",
            "tannin_bp": 42,
            "moisture_bp": 1190,
            "sample_count": 34,
            "assay_cents": 49500,
            "tested_on": "2030-08-16",
        },
    )
    assert sorghum_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "sorghum_harvest_lot_by_supplier_name": {"Kansas sorghum growers": 1},
        "sorghum_tannin_assay_by_state": {"sampled": 1},
    }
    assert sorghum_trade_logistics_by_sorghum_kind(engine, ACTOR) == {
        "freight_cents_by_sorghum_kind": {"white": 1142000},
        "freight_total_cents": 1713000,
        "freight_known": 2,
    }
    assert sorghum_trade_logistics_harvest_lot_costs(engine, ACTOR) == {
        "polished_sorghum_harvest_lot_totals": {"lot_cents": 495000, "bag_count": 3000},
        "assay_cents_by_state": {"sampled": 49500},
    }


def test_millet_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "millet_consignment",
        {
            "reference": "MIL-797-R1",
            "millet_kind": "pearl",
            "pack_kind": "flour_bag",
            "freight_cents": 986000,
        },
        {
            "reference": "MIL-797-R2",
            "millet_kind": "finger",
            "pack_kind": "flour_bag",
            "freight_cents": 493000,
        },
    )
    child = seed(
        "millet_harvest_lot",
        millet_consignment=pid,
        **{
            "code": "MIH-31-R1",
            "supplier_name": "Maradi millet cooperative",
            "bag_count": 2200,
            "harvest_grams": 55000000,
            "lot_cents": 418000,
            "received_on": "2030-08-27",
        },
    )
    engine.transition(ACTOR, "millet_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "millet_harvest_lot", child["id"], "dehulled")
    engine.transition(ACTOR, "millet_harvest_lot", child["id"], "polished")
    seed(
        "millet_moisture_assay",
        millet_consignment=pid,
        **{
            "code": "MIM-53-R1",
            "moisture_bp": 1010,
            "foreign_matter_bp": 180,
            "sample_count": 28,
            "assay_cents": 42000,
            "tested_on": "2030-09-13",
        },
    )
    assert millet_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "millet_harvest_lot_by_supplier_name": {"Maradi millet cooperative": 1},
        "millet_moisture_assay_by_state": {"sampled": 1},
    }
    assert millet_trade_logistics_by_millet_kind(engine, ACTOR) == {
        "freight_cents_by_millet_kind": {"pearl": 986000},
        "freight_total_cents": 1479000,
        "freight_known": 2,
    }
    assert millet_trade_logistics_harvest_lot_costs(engine, ACTOR) == {
        "polished_millet_harvest_lot_totals": {"lot_cents": 418000, "bag_count": 2200},
        "assay_cents_by_state": {"sampled": 42000},
    }
