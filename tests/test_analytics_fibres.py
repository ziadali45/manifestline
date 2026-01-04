"""Exact health analytics for the fibres commodity areas."""

from conftest import ACTOR
from manifestline.analytics_fibres import (
    tea_export_logistics_health,
    sesame_seed_logistics_health,
    flax_fibre_logistics_health,
    hemp_fibre_logistics_health,
    sisal_fibre_logistics_health,
    coir_fibre_logistics_health,
    ramie_fibre_logistics_health,
)
from manifestline.engine import Engine


def test_tea_export_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "tea_consignment",
        {
            "reference": "TEA-704-H1",
            "leaf_kind": "assam",
            "pack_kind": "chest",
            "chest_count": 640,
            "freight_cents": 918000,
        },
        {
            "reference": "TEA-704-H2",
            "leaf_kind": "darjeeling",
            "pack_kind": "chest",
            "chest_count": 640,
            "freight_cents": 459000,
        },
    )
    walk = walker("tea_consignment", pid)
    walk("tea_tasting_assay", "passed")
    walk("tea_tasting_assay", "passed")
    walk("tea_tasting_assay", "passed")
    walk("tea_tasting_assay", "failed")
    walk("tea_garden_lot", "accepted", leaf_grams=30720000, garden_name="Assam valley garden")
    seed(
        "tea_export_certificate",
        tea_consignment=pid,
        code="TEC-53-H1",
        certificate_kind="pesticide_residue",
    )
    assert tea_export_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_leaf_kind": {"assam": 1, "darjeeling": 1},
        "chest_count": 640,
        "freight_cents": 918000,
        "tea_tasting_assay_by_state": {"passed": 3, "failed": 1},
        "tea_tasting_assay_pass_bp": 7500,
        "accepted_leaf_grams": 30720000,
        "accepted_leaf_grams_by_garden_name": {"Assam valley garden": 30720000},
        "tea_export_certificate_by_certificate_kind": {"pesticide_residue": 1},
    }


def test_sesame_seed_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "sesame_consignment",
        {
            "reference": "SES-714-H1",
            "seed_kind": "hulled",
            "grade_kind": "bakery_grade",
            "bag_count": 880,
            "freight_cents": 764000,
        },
        {
            "reference": "SES-714-H2",
            "seed_kind": "natural_white",
            "grade_kind": "bakery_grade",
            "bag_count": 880,
            "freight_cents": 382000,
        },
    )
    walk = walker("sesame_consignment", pid)
    walk("sesame_purity_assay", "passed")
    walk("sesame_purity_assay", "passed")
    walk("sesame_purity_assay", "passed")
    walk("sesame_purity_assay", "failed")
    walk("sesame_harvest_lot", "accepted", seed_grams=22000000, farm_name="Gedaref sesame farm")
    seed(
        "sesame_export_declaration",
        sesame_consignment=pid,
        code="SED-53-H1",
        filing_kind="aflatoxin_free",
    )
    assert sesame_seed_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_seed_kind": {"hulled": 1, "natural_white": 1},
        "bag_count": 880,
        "freight_cents": 764000,
        "sesame_purity_assay_by_state": {"passed": 3, "failed": 1},
        "sesame_purity_assay_pass_bp": 7500,
        "accepted_seed_grams": 22000000,
        "accepted_seed_grams_by_farm_name": {"Gedaref sesame farm": 22000000},
        "sesame_export_declaration_by_filing_kind": {"aflatoxin_free": 1},
    }


def test_flax_fibre_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "flax_consignment",
        {
            "reference": "FLX-724-H1",
            "retting_kind": "dew_retted",
            "output_kind": "linen_yarn",
            "bale_count": 520,
            "freight_cents": 832000,
        },
        {
            "reference": "FLX-724-H2",
            "retting_kind": "water_retted",
            "output_kind": "linen_yarn",
            "bale_count": 520,
            "freight_cents": 416000,
        },
    )
    walk = walker("flax_consignment", pid)
    walk("flax_fineness_assay", "passed")
    walk("flax_fineness_assay", "passed")
    walk("flax_fineness_assay", "passed")
    walk("flax_fineness_assay", "failed")
    walk("flax_straw_lot", "scotched", straw_grams=62400000, grower_name="Normandy flax grower")
    seed(
        "flax_origin_declaration",
        flax_consignment=pid,
        code="FOD-53-H1",
        provenance_kind="retting_method",
    )
    assert flax_fibre_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_retting_kind": {"dew_retted": 1, "water_retted": 1},
        "bale_count": 520,
        "freight_cents": 832000,
        "flax_fineness_assay_by_state": {"passed": 3, "failed": 1},
        "flax_fineness_assay_pass_bp": 7500,
        "scotched_straw_grams": 62400000,
        "scotched_straw_grams_by_grower_name": {"Normandy flax grower": 62400000},
        "flax_origin_declaration_by_provenance_kind": {"retting_method": 1},
    }


def test_hemp_fibre_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "hemp_consignment",
        {
            "reference": "HMP-734-H1",
            "cultivar_kind": "futura_75",
            "output_kind": "insulation_batt",
            "bale_count": 460,
            "freight_cents": 796000,
        },
        {
            "reference": "HMP-734-H2",
            "cultivar_kind": "finola",
            "output_kind": "insulation_batt",
            "bale_count": 460,
            "freight_cents": 398000,
        },
    )
    walk = walker("hemp_consignment", pid)
    walk("hemp_thc_assay", "passed")
    walk("hemp_thc_assay", "passed")
    walk("hemp_thc_assay", "passed")
    walk("hemp_thc_assay", "failed")
    walk(
        "hemp_stalk_lot", "decorticated", stalk_grams=55200000, grower_name="Champagne hemp grower"
    )
    seed(
        "hemp_licence_declaration",
        hemp_consignment=pid,
        code="HLD-53-H1",
        licence_kind="thc_compliance",
    )
    assert hemp_fibre_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_cultivar_kind": {"futura_75": 1, "finola": 1},
        "bale_count": 460,
        "freight_cents": 796000,
        "hemp_thc_assay_by_state": {"passed": 3, "failed": 1},
        "hemp_thc_assay_pass_bp": 7500,
        "decorticated_stalk_grams": 55200000,
        "decorticated_stalk_grams_by_grower_name": {"Champagne hemp grower": 55200000},
        "hemp_licence_declaration_by_licence_kind": {"thc_compliance": 1},
    }


def test_sisal_fibre_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "sisal_consignment",
        {
            "reference": "SIS-744-H1",
            "grade_kind": "ug",
            "output_kind": "baler_twine",
            "bale_count": 610,
            "freight_cents": 884000,
        },
        {
            "reference": "SIS-744-H2",
            "grade_kind": "ssug",
            "output_kind": "baler_twine",
            "bale_count": 610,
            "freight_cents": 442000,
        },
    )
    walk = walker("sisal_consignment", pid)
    walk("sisal_tensile_assay", "passed")
    walk("sisal_tensile_assay", "passed")
    walk("sisal_tensile_assay", "passed")
    walk("sisal_tensile_assay", "failed")
    walk("sisal_leaf_lot", "brushed", leaf_grams=76250000, estate_name="Tanga sisal estate")
    seed(
        "sisal_export_certificate",
        sisal_consignment=pid,
        code="SEC-53-H1",
        certificate_kind="grade",
    )
    assert sisal_fibre_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_grade_kind": {"ug": 1, "ssug": 1},
        "bale_count": 610,
        "freight_cents": 884000,
        "sisal_tensile_assay_by_state": {"passed": 3, "failed": 1},
        "sisal_tensile_assay_pass_bp": 7500,
        "brushed_leaf_grams": 76250000,
        "brushed_leaf_grams_by_estate_name": {"Tanga sisal estate": 76250000},
        "sisal_export_certificate_by_certificate_kind": {"grade": 1},
    }


def test_coir_fibre_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "coir_consignment",
        {
            "reference": "COI-754-H1",
            "coir_kind": "brown",
            "output_kind": "growing_medium",
            "bale_count": 540,
            "freight_cents": 812000,
        },
        {
            "reference": "COI-754-H2",
            "coir_kind": "white",
            "output_kind": "growing_medium",
            "bale_count": 540,
            "freight_cents": 406000,
        },
    )
    walk = walker("coir_consignment", pid)
    walk("coir_salt_assay", "passed")
    walk("coir_salt_assay", "passed")
    walk("coir_salt_assay", "passed")
    walk("coir_salt_assay", "failed")
    walk("coir_husk_lot", "defibred", husk_grams=64800000, grove_name="Kerala coconut grove")
    seed(
        "coir_export_declaration",
        coir_consignment=pid,
        code="CED-53-H1",
        filing_kind="salt_content",
    )
    assert coir_fibre_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_coir_kind": {"brown": 1, "white": 1},
        "bale_count": 540,
        "freight_cents": 812000,
        "coir_salt_assay_by_state": {"passed": 3, "failed": 1},
        "coir_salt_assay_pass_bp": 7500,
        "defibred_husk_grams": 64800000,
        "defibred_husk_grams_by_grove_name": {"Kerala coconut grove": 64800000},
        "coir_export_declaration_by_filing_kind": {"salt_content": 1},
    }


def test_ramie_fibre_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "ramie_consignment",
        {
            "reference": "RAM-764-H1",
            "cultivar_kind": "zhongzhu",
            "output_kind": "spinning_fibre",
            "bale_count": 380,
            "freight_cents": 698000,
        },
        {
            "reference": "RAM-764-H2",
            "cultivar_kind": "xiangzhu",
            "output_kind": "spinning_fibre",
            "bale_count": 380,
            "freight_cents": 349000,
        },
    )
    walk = walker("ramie_consignment", pid)
    walk("ramie_gum_assay", "passed")
    walk("ramie_gum_assay", "passed")
    walk("ramie_gum_assay", "passed")
    walk("ramie_gum_assay", "failed")
    walk("ramie_ribbon_lot", "degummed", ribbon_grams=30400000, grower_name="Hunan ramie grower")
    seed(
        "ramie_origin_certificate",
        ramie_consignment=pid,
        code="ROC-53-H1",
        certificate_kind="degumming_method",
    )
    assert ramie_fibre_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_cultivar_kind": {"zhongzhu": 1, "xiangzhu": 1},
        "bale_count": 380,
        "freight_cents": 698000,
        "ramie_gum_assay_by_state": {"passed": 3, "failed": 1},
        "ramie_gum_assay_pass_bp": 7500,
        "degummed_ribbon_grams": 30400000,
        "degummed_ribbon_grams_by_grower_name": {"Hunan ramie grower": 30400000},
        "ramie_origin_certificate_by_certificate_kind": {"degumming_method": 1},
    }
