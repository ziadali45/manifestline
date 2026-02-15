"""Commodity calculators refuse unusable inputs with typed errors."""

import pytest

from manifestline.calculators import REGISTRY
from manifestline.errors import DomainError


def test_tank_heating_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["tank-heating"].func(days=0, steam_cents_per_day=0, cleaning_cents=0)
    assert caught.value.code == "bad_value"


def test_machinery_crating_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["machinery-crating"].func(
            machines=0, crate_cents=0, grams=0, tonne_cents=0, oversize_machines=0, oversize_bp=0
        )
    assert caught.value.code == "bad_value"


def test_edible_oil_heating_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["edible-oil-heating"].func(
            grams=0, tonne_cents=0, heating_hours=0, hour_cents=0, ullage_bp=0
        )
    assert caught.value.code == "bad_value"


def test_tea_made_outturn_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["tea-made-outturn"].func(
            green_leaf_grams=0,
            outturn_bp=0,
            tonne_cents=0,
            moisture_bp=0,
            chest_grams=0,
            chest_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_sesame_moisture_shrink_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["sesame-moisture-shrink"].func(
            grams=0,
            moisture_bp=0,
            standard_bp=0,
            tonne_cents=0,
            foreign_bp=0,
            bag_grams=0,
            bag_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_flax_fibre_retting_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["flax-fibre-retting"].func(
            straw_grams=0, fibre_yield_bp=0, fibre_tonne_cents=0, retting_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_hemp_bast_hurd_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["hemp-bast-hurd"].func(
            stalk_grams=0,
            bast_bp=0,
            hurd_bp=0,
            bast_tonne_cents=0,
            hurd_tonne_cents=0,
            decortication_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_sisal_leaf_fibre_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["sisal-leaf-fibre"].func(
            leaf_grams=0, fibre_bp=0, fibre_tonne_cents=0, drying_bp=0, bale_grams=0, bale_cents=0
        )
    assert caught.value.code == "bad_value"


def test_coir_fibre_pith_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["coir-fibre-pith"].func(
            husk_grams=0, fibre_bp=0, pith_bp=0, fibre_tonne_cents=0, block_grams=0, block_cents=0
        )
    assert caught.value.code == "bad_value"


def test_ramie_degummed_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["ramie-degummed"].func(
            stalk_grams=0, degummed_yield_bp=0, tonne_cents=0, degumming_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_quinoa_saponin_wash_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["quinoa-saponin-wash"].func(
            grams=0,
            moisture_bp=0,
            standard_bp=0,
            wash_loss_bp=0,
            tonne_cents=0,
            bag_grams=0,
            bag_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_lentil_split_yield_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["lentil-split-yield"].func(
            grams=0,
            split_yield_bp=0,
            split_tonne_cents=0,
            hull_bp=0,
            hull_tonne_cents=0,
            milling_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_chickpea_calibre_premium_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["chickpea-calibre-premium"].func(
            grams=0,
            tonne_cents=0,
            premium_bp=0,
            count_per_100g=0,
            threshold=0,
            moisture_bp=0,
            bag_grams=0,
            bag_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_soybean_crush_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["soybean-crush"].func(
            grams=0, oil_bp=0, meal_bp=0, oil_tonne_cents=0, meal_tonne_cents=0, crush_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_maize_drying_shrink_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["maize-drying-shrink"].func(
            grams=0, moisture_bp=0, standard_bp=0, tonne_cents=0, drying_cents_per_tonne_point=0
        )
    assert caught.value.code == "bad_value"


def test_sorghum_tannin_discount_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["sorghum-tannin-discount"].func(
            grams=0,
            tonne_cents=0,
            tannin_bp=0,
            threshold_bp=0,
            discount_bp=0,
            foreign_bp=0,
            wagon_grams=0,
            wagon_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_millet_dehull_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["millet-dehull"].func(
            grams=0,
            hulled_yield_bp=0,
            hulled_tonne_cents=0,
            bran_bp=0,
            bran_tonne_cents=0,
            milling_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_zinc_concentrate_payable_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["zinc-concentrate-payable"].func(
            grams=0,
            moisture_bp=0,
            zinc_bp=0,
            payable_bp=0,
            zinc_tonne_cents=0,
            treatment_tonne_cents=0,
            silver_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_lead_concentrate_deduction_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["lead-concentrate-deduction"].func(
            grams=0,
            moisture_bp=0,
            lead_bp=0,
            deduction_bp=0,
            lead_tonne_cents=0,
            treatment_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_tin_concentrate_recovery_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["tin-concentrate-recovery"].func(
            grams=0, tin_bp=0, recovery_bp=0, tin_tonne_cents=0, smelting_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_cobalt_hydroxide_payable_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["cobalt-hydroxide-payable"].func(
            grams=0,
            moisture_bp=0,
            cobalt_bp=0,
            payable_bp=0,
            cobalt_tonne_cents=0,
            freight_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_tungsten_apt_conversion_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["tungsten-apt-conversion"].func(
            grams=0, wo3_bp=0, recovery_bp=0, apt_tonne_cents=0, conversion_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_molybdenum_oxide_roasting_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["molybdenum-oxide-roasting"].func(
            grams=0, molybdenum_bp=0, recovery_bp=0, oxide_tonne_cents=0, roasting_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_vanadium_slag_leach_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["vanadium-slag-leach"].func(
            grams=0, v2o5_bp=0, recovery_bp=0, v2o5_tonne_cents=0, leach_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_slate_slab_yield_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["slate-slab-yield"].func(
            block_grams=0, slab_yield_bp=0, slab_tonne_cents=0, waste_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_limestone_cao_yield_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["limestone-cao-yield"].func(
            grams=0, caco3_bp=0, cao_tonne_cents=0, quarrying_tonne_cents=0
        )
    assert caught.value.code == "bad_value"


def test_silica_sand_purity_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["silica-sand-purity"].func(
            grams=0,
            sio2_bp=0,
            threshold_bp=0,
            tonne_cents=0,
            premium_bp=0,
            iron_bp=0,
            iron_max_bp=0,
            penalty_bp=0,
            wash_tonne_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_feldspar_alkali_premium_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["feldspar-alkali-premium"].func(
            grams=0,
            k2o_bp=0,
            na2o_bp=0,
            base_bp=0,
            tonne_cents=0,
            premium_cents_per_bp=0,
            iron_bp=0,
        )
    assert caught.value.code == "bad_value"


def test_kaolin_washed_brightness_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["kaolin-washed-brightness"].func(
            crude_grams=0,
            yield_bp=0,
            brightness_bp=0,
            threshold_bp=0,
            tonne_cents=0,
            premium_bp=0,
            bag_grams=0,
            bag_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_bentonite_activation_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["bentonite-activation"].func(
            grams=0,
            montmorillonite_bp=0,
            minimum_bp=0,
            tonne_cents=0,
            moisture_bp=0,
            soda_grams_per_tonne=0,
            soda_kg_cents=0,
        )
    assert caught.value.code == "bad_value"


def test_perlite_expansion_refuses_zero_inputs() -> None:
    with pytest.raises(DomainError) as caught:
        REGISTRY["perlite-expansion"].func(
            crude_grams=0,
            yield_bp=0,
            grams_per_m3=0,
            cubic_metre_cents=0,
            furnace_hours=0,
            hour_cents=0,
        )
    assert caught.value.code == "bad_value"
