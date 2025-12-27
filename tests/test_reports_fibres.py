"""Exact report outcomes for the fibres commodity areas."""

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_tea_export_logistics import (
    tea_export_logistics_pipeline,
    tea_export_logistics_by_leaf_kind,
    tea_export_logistics_garden_lot_costs,
)
from manifestline.reports_sesame_seed_logistics import (
    sesame_seed_logistics_pipeline,
    sesame_seed_logistics_by_seed_kind,
    sesame_seed_logistics_harvest_lot_costs,
)
from manifestline.reports_flax_fibre_logistics import (
    flax_fibre_logistics_pipeline,
    flax_fibre_logistics_by_retting_kind,
    flax_fibre_logistics_straw_lot_costs,
)
from manifestline.reports_hemp_fibre_logistics import (
    hemp_fibre_logistics_pipeline,
    hemp_fibre_logistics_by_cultivar_kind,
    hemp_fibre_logistics_stalk_lot_costs,
)
from manifestline.reports_sisal_fibre_logistics import (
    sisal_fibre_logistics_pipeline,
    sisal_fibre_logistics_by_grade_kind,
    sisal_fibre_logistics_leaf_lot_costs,
)
from manifestline.reports_coir_fibre_logistics import (
    coir_fibre_logistics_pipeline,
    coir_fibre_logistics_by_coir_kind,
    coir_fibre_logistics_husk_lot_costs,
)
from manifestline.reports_ramie_fibre_logistics import (
    ramie_fibre_logistics_pipeline,
    ramie_fibre_logistics_by_cultivar_kind,
    ramie_fibre_logistics_ribbon_lot_costs,
)


def test_tea_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tea_consignment",
        {
            "reference": "TEA-704-R1",
            "leaf_kind": "assam",
            "pack_kind": "chest",
            "freight_cents": 918000,
        },
        {
            "reference": "TEA-704-R2",
            "leaf_kind": "darjeeling",
            "pack_kind": "chest",
            "freight_cents": 459000,
        },
    )
    child = seed(
        "tea_garden_lot",
        tea_consignment=pid,
        **{
            "code": "TGL-17-R1",
            "garden_name": "Assam valley garden",
            "chest_count": 640,
            "leaf_grams": 30720000,
            "leaf_cents": 196000,
            "received_on": "2029-03-22",
        },
    )
    engine.transition(ACTOR, "tea_garden_lot", child["id"], "graded")
    engine.transition(ACTOR, "tea_garden_lot", child["id"], "accepted")
    seed(
        "tea_tasting_assay",
        tea_consignment=pid,
        **{
            "code": "TTA-35-R1",
            "liquor_strength_bp": 6840,
            "astringency_bp": 2150,
            "sample_count": 32,
            "tasting_cents": 41000,
            "tasted_on": "2029-04-02",
        },
    )
    assert tea_export_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "tea_garden_lot_by_garden_name": {"Assam valley garden": 1},
        "tea_tasting_assay_by_state": {"sampled": 1},
    }
    assert tea_export_logistics_by_leaf_kind(engine, ACTOR) == {
        "freight_cents_by_leaf_kind": {"assam": 918000},
        "freight_total_cents": 1377000,
        "freight_known": 2,
    }
    assert tea_export_logistics_garden_lot_costs(engine, ACTOR) == {
        "accepted_tea_garden_lot_totals": {"leaf_cents": 196000, "chest_count": 640},
        "tasting_cents_by_state": {"sampled": 41000},
    }


def test_sesame_seed_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "sesame_consignment",
        {
            "reference": "SES-714-R1",
            "seed_kind": "hulled",
            "grade_kind": "bakery_grade",
            "freight_cents": 764000,
        },
        {
            "reference": "SES-714-R2",
            "seed_kind": "natural_white",
            "grade_kind": "bakery_grade",
            "freight_cents": 382000,
        },
    )
    child = seed(
        "sesame_harvest_lot",
        sesame_consignment=pid,
        **{
            "code": "SHL-17-R1",
            "farm_name": "Gedaref sesame farm",
            "bag_count": 880,
            "seed_grams": 22000000,
            "seed_cents": 241000,
            "received_on": "2029-04-24",
        },
    )
    engine.transition(ACTOR, "sesame_harvest_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "sesame_harvest_lot", child["id"], "accepted")
    seed(
        "sesame_purity_assay",
        sesame_consignment=pid,
        **{
            "code": "SPA-35-R1",
            "purity_bp": 9975,
            "foreign_matter_bp": 18,
            "sample_count": 40,
            "testing_cents": 36500,
            "tested_on": "2029-05-03",
        },
    )
    assert sesame_seed_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "sesame_harvest_lot_by_farm_name": {"Gedaref sesame farm": 1},
        "sesame_purity_assay_by_state": {"sampled": 1},
    }
    assert sesame_seed_logistics_by_seed_kind(engine, ACTOR) == {
        "freight_cents_by_seed_kind": {"hulled": 764000},
        "freight_total_cents": 1146000,
        "freight_known": 2,
    }
    assert sesame_seed_logistics_harvest_lot_costs(engine, ACTOR) == {
        "accepted_sesame_harvest_lot_totals": {"seed_cents": 241000, "bag_count": 880},
        "testing_cents_by_state": {"sampled": 36500},
    }


def test_flax_fibre_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "flax_consignment",
        {
            "reference": "FLX-724-R1",
            "retting_kind": "dew_retted",
            "output_kind": "linen_yarn",
            "freight_cents": 832000,
        },
        {
            "reference": "FLX-724-R2",
            "retting_kind": "water_retted",
            "output_kind": "linen_yarn",
            "freight_cents": 416000,
        },
    )
    child = seed(
        "flax_straw_lot",
        flax_consignment=pid,
        **{
            "code": "FSL-17-R1",
            "grower_name": "Normandy flax grower",
            "bale_count": 520,
            "straw_grams": 62400000,
            "straw_cents": 173000,
            "received_on": "2029-07-26",
        },
    )
    engine.transition(ACTOR, "flax_straw_lot", child["id"], "retted")
    engine.transition(ACTOR, "flax_straw_lot", child["id"], "scotched")
    seed(
        "flax_fineness_assay",
        flax_consignment=pid,
        **{
            "code": "FFA-35-R1",
            "fibre_fineness_bp": 7250,
            "shive_bp": 420,
            "sample_count": 30,
            "fineness_cents": 39500,
            "measured_on": "2029-08-07",
        },
    )
    assert flax_fibre_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "flax_straw_lot_by_grower_name": {"Normandy flax grower": 1},
        "flax_fineness_assay_by_state": {"sampled": 1},
    }
    assert flax_fibre_logistics_by_retting_kind(engine, ACTOR) == {
        "freight_cents_by_retting_kind": {"dew_retted": 832000},
        "freight_total_cents": 1248000,
        "freight_known": 2,
    }
    assert flax_fibre_logistics_straw_lot_costs(engine, ACTOR) == {
        "scotched_flax_straw_lot_totals": {"straw_cents": 173000, "bale_count": 520},
        "fineness_cents_by_state": {"sampled": 39500},
    }


def test_hemp_fibre_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "hemp_consignment",
        {
            "reference": "HMP-734-R1",
            "cultivar_kind": "futura_75",
            "output_kind": "insulation_batt",
            "freight_cents": 796000,
        },
        {
            "reference": "HMP-734-R2",
            "cultivar_kind": "finola",
            "output_kind": "insulation_batt",
            "freight_cents": 398000,
        },
    )
    child = seed(
        "hemp_stalk_lot",
        hemp_consignment=pid,
        **{
            "code": "HSL-17-R1",
            "grower_name": "Champagne hemp grower",
            "bale_count": 460,
            "stalk_grams": 55200000,
            "stalk_cents": 158500,
            "received_on": "2029-08-29",
        },
    )
    engine.transition(ACTOR, "hemp_stalk_lot", child["id"], "dried")
    engine.transition(ACTOR, "hemp_stalk_lot", child["id"], "decorticated")
    seed(
        "hemp_thc_assay",
        hemp_consignment=pid,
        **{
            "code": "HTA-35-R1",
            "thc_bp": 12,
            "cbd_bp": 310,
            "sample_count": 36,
            "lab_cents": 52000,
            "tested_on": "2029-09-09",
        },
    )
    assert hemp_fibre_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "hemp_stalk_lot_by_grower_name": {"Champagne hemp grower": 1},
        "hemp_thc_assay_by_state": {"sampled": 1},
    }
    assert hemp_fibre_logistics_by_cultivar_kind(engine, ACTOR) == {
        "freight_cents_by_cultivar_kind": {"futura_75": 796000},
        "freight_total_cents": 1194000,
        "freight_known": 2,
    }
    assert hemp_fibre_logistics_stalk_lot_costs(engine, ACTOR) == {
        "decorticated_hemp_stalk_lot_totals": {"stalk_cents": 158500, "bale_count": 460},
        "lab_cents_by_state": {"sampled": 52000},
    }


def test_sisal_fibre_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "sisal_consignment",
        {
            "reference": "SIS-744-R1",
            "grade_kind": "ug",
            "output_kind": "baler_twine",
            "freight_cents": 884000,
        },
        {
            "reference": "SIS-744-R2",
            "grade_kind": "ssug",
            "output_kind": "baler_twine",
            "freight_cents": 442000,
        },
    )
    child = seed(
        "sisal_leaf_lot",
        sisal_consignment=pid,
        **{
            "code": "SLL-17-R1",
            "estate_name": "Tanga sisal estate",
            "bale_count": 610,
            "leaf_grams": 76250000,
            "leaf_cents": 189000,
            "received_on": "2029-09-30",
        },
    )
    engine.transition(ACTOR, "sisal_leaf_lot", child["id"], "decorticated")
    engine.transition(ACTOR, "sisal_leaf_lot", child["id"], "brushed")
    seed(
        "sisal_tensile_assay",
        sisal_consignment=pid,
        **{
            "code": "STA-35-R1",
            "elongation_bp": 480,
            "moisture_bp": 1150,
            "sample_count": 28,
            "tensile_cents": 38000,
            "tested_on": "2029-10-10",
        },
    )
    assert sisal_fibre_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "sisal_leaf_lot_by_estate_name": {"Tanga sisal estate": 1},
        "sisal_tensile_assay_by_state": {"sampled": 1},
    }
    assert sisal_fibre_logistics_by_grade_kind(engine, ACTOR) == {
        "freight_cents_by_grade_kind": {"ug": 884000},
        "freight_total_cents": 1326000,
        "freight_known": 2,
    }
    assert sisal_fibre_logistics_leaf_lot_costs(engine, ACTOR) == {
        "brushed_sisal_leaf_lot_totals": {"leaf_cents": 189000, "bale_count": 610},
        "tensile_cents_by_state": {"sampled": 38000},
    }


def test_coir_fibre_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "coir_consignment",
        {
            "reference": "COI-754-R1",
            "coir_kind": "brown",
            "output_kind": "growing_medium",
            "freight_cents": 812000,
        },
        {
            "reference": "COI-754-R2",
            "coir_kind": "white",
            "output_kind": "growing_medium",
            "freight_cents": 406000,
        },
    )
    child = seed(
        "coir_husk_lot",
        coir_consignment=pid,
        **{
            "code": "CHL-17-R1",
            "grove_name": "Kerala coconut grove",
            "bale_count": 540,
            "husk_grams": 64800000,
            "husk_cents": 164000,
            "received_on": "2029-10-31",
        },
    )
    engine.transition(ACTOR, "coir_husk_lot", child["id"], "soaked")
    engine.transition(ACTOR, "coir_husk_lot", child["id"], "defibred")
    seed(
        "coir_salt_assay",
        coir_consignment=pid,
        **{
            "code": "CSA-35-R1",
            "salt_bp": 640,
            "ec_bp": 1250,
            "sample_count": 34,
            "salt_testing_cents": 34500,
            "tested_on": "2029-11-10",
        },
    )
    assert coir_fibre_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "coir_husk_lot_by_grove_name": {"Kerala coconut grove": 1},
        "coir_salt_assay_by_state": {"sampled": 1},
    }
    assert coir_fibre_logistics_by_coir_kind(engine, ACTOR) == {
        "freight_cents_by_coir_kind": {"brown": 812000},
        "freight_total_cents": 1218000,
        "freight_known": 2,
    }
    assert coir_fibre_logistics_husk_lot_costs(engine, ACTOR) == {
        "defibred_coir_husk_lot_totals": {"husk_cents": 164000, "bale_count": 540},
        "salt_testing_cents_by_state": {"sampled": 34500},
    }


def test_ramie_fibre_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ramie_consignment",
        {
            "reference": "RAM-764-R1",
            "cultivar_kind": "zhongzhu",
            "output_kind": "spinning_fibre",
            "freight_cents": 698000,
        },
        {
            "reference": "RAM-764-R2",
            "cultivar_kind": "xiangzhu",
            "output_kind": "spinning_fibre",
            "freight_cents": 349000,
        },
    )
    child = seed(
        "ramie_ribbon_lot",
        ramie_consignment=pid,
        **{
            "code": "RRL-17-R1",
            "grower_name": "Hunan ramie grower",
            "bale_count": 380,
            "ribbon_grams": 30400000,
            "ribbon_cents": 201000,
            "received_on": "2029-12-02",
        },
    )
    engine.transition(ACTOR, "ramie_ribbon_lot", child["id"], "scraped")
    engine.transition(ACTOR, "ramie_ribbon_lot", child["id"], "degummed")
    seed(
        "ramie_gum_assay",
        ramie_consignment=pid,
        **{
            "code": "RGA-35-R1",
            "residual_gum_bp": 185,
            "whiteness_bp": 8420,
            "sample_count": 26,
            "gum_testing_cents": 43000,
            "tested_on": "2029-12-11",
        },
    )
    assert ramie_fibre_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "ramie_ribbon_lot_by_grower_name": {"Hunan ramie grower": 1},
        "ramie_gum_assay_by_state": {"sampled": 1},
    }
    assert ramie_fibre_logistics_by_cultivar_kind(engine, ACTOR) == {
        "freight_cents_by_cultivar_kind": {"zhongzhu": 698000},
        "freight_total_cents": 1047000,
        "freight_known": 2,
    }
    assert ramie_fibre_logistics_ribbon_lot_costs(engine, ACTOR) == {
        "degummed_ramie_ribbon_lot_totals": {"ribbon_cents": 201000, "bale_count": 380},
        "gum_testing_cents_by_state": {"sampled": 43000},
    }
