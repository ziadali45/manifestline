"""Exact outcomes for the specialist specialist calculators.

The functions are called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY`` (and so the CLI dispatch), after
which these cases can move to ``calculators.run`` unchanged.
"""

import pytest

from manifestline.calculators_agri_health import (
    REGISTRY,
    clinical_trial_shipper_cents,
    edible_oil_heating_cents,
    emissions_allowance_cents,
    farm_machinery_transport_cents,
    flexitank_disposal_cents,
    frozen_meat_blast_freezing_cents,
    general_average_contribution_cents,
    leather_hide_curing_cents,
    natural_rubber_bale_cents,
    nickel_escort_cents,
    ship_recycling_recovery_cents,
    solar_module_replacement_cents,
    spice_sterilisation_cents,
    stone_slab_area_cents,
    tobacco_excise_cents,
    wool_scouring_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "clinical-trial-shipper",
        "edible-oil-heating",
        "emissions-allowance",
        "farm-machinery-transport",
        "flexitank-disposal",
        "frozen-meat-blast-freezing",
        "general-average-contribution",
        "leather-hide-curing",
        "natural-rubber-bale",
        "nickel-escort",
        "ship-recycling-recovery",
        "solar-module-replacement",
        "spice-sterilisation",
        "stone-slab-area",
        "tobacco-excise",
        "wool-scouring",
    ]
    assert REGISTRY["general-average-contribution"].params == (
        "contributory_cents",
        "contribution_bp",
        "deposit_cents",
        "interest_bp",
        "deposit_days",
    )
    assert REGISTRY["leather-hide-curing"].params == (
        "hides",
        "hide_cents",
        "salt_grams_per_hide",
        "salt_tonne_cents",
        "pallets",
        "cure_days",
        "pallet_day_cents",
    )


def test_farm_machinery_transport() -> None:
    # 14 units at 1850.00; 3100 mm over standard is 7 started 500 mm units
    # at 42.00 a unit; cleaning share 3.5% of the unit cost.
    assert farm_machinery_transport_cents(14, 185000, 9100, 6000, 4200, 350) == (
        2_590_000 + 411_600 + 90_650
    )
    assert farm_machinery_transport_cents(1, 185000, 6000, 6000, 4200, 0) == 185_000
    with pytest.raises(DomainError):
        farm_machinery_transport_cents(0, 185000, 9100, 6000, 4200, 350)


def test_clinical_trial_shipper() -> None:
    # 1250 kits at 48 a shipper is 27 shippers at 385.00; 6 coolant packs
    # at 12.50 a shipper carry the 18% ultra-low uplift.
    assert clinical_trial_shipper_cents(1250, 48, 38500, 6, 1250, 1800) == (
        1_039_500 + 202_500 + 36_450
    )
    assert clinical_trial_shipper_cents(96, 48, 38500, 0, 1250, 1800) == 77_000


def test_edible_oil_heating() -> None:
    # 42.5 t bills 43 t at 68.00 less 2.5% ullage; 36 heating hours at 145.00.
    assert edible_oil_heating_cents(42_500_000, 6800, 36, 14500, 250) == (292_400 - 7_310 + 522_000)
    assert edible_oil_heating_cents(1_000_000, 6800, 0, 14500, 0) == 6800


def test_flexitank_disposal() -> None:
    # 18 tanks at 920.00 plus 145.00 disposal; leak share 1.25% of tank cost.
    assert flexitank_disposal_cents(18, 92000, 380_000_000, 24_000_000, 14500, 125) == (
        1_917_000 + 20_700
    )
    with pytest.raises(DomainError) as caught:
        flexitank_disposal_cents(18, 92000, 432_000_001, 24_000_000, 14500, 125)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "loaded grams exceed flexitank capacity",
    )


def test_frozen_meat_blast_freezing() -> None:
    # 2400 cartons at 18.50; 18 freezing hours at 0.12 a carton-hour;
    # excursion allowance 3% of the carton cost only.
    assert frozen_meat_blast_freezing_cents(2400, 1850, 18, 12, 300) == (
        4_440_000 + 518_400 - 133_200
    )
    assert frozen_meat_blast_freezing_cents(1, 1850, 0, 12, 0) == 1850


def test_general_average_contribution() -> None:
    # Contribution 4.25% of 1,850,000.00; deposit interest 3.1% on
    # 120,000.00 for 219 of 365 days.
    assert general_average_contribution_cents(185_000_000, 425, 12_000_000, 310, 219) == (
        7_862_500 + 223_200
    )
    assert general_average_contribution_cents(185_000_000, 425, 0, 310, 219) == 7_862_500
    with pytest.raises(DomainError) as caught:
        general_average_contribution_cents(100, 425, 101, 310, 219)
    assert caught.value.message == "cash deposit cannot exceed contributory value"


def test_stone_slab_area() -> None:
    # 640 slabs of 3.2 m by 1.8 m is 3686.4 m2, billing 3687 m2 at 48.50;
    # 80 crates at 96.00.
    assert stone_slab_area_cents(640, 3200, 1800, 4850, 9600, 8) == (17_881_950 + 768_000)
    assert stone_slab_area_cents(1, 1000, 1000, 4850, 9600, 8) == 4850 + 9600


def test_leather_hide_curing() -> None:
    # 12500 hides at 6.40; 4.2 kg of salt a hide is 52.5 t, billing 53 t at
    # 185.00; 26 pallets curing 21 days at 8.50 a pallet-day.
    assert leather_hide_curing_cents(12500, 640, 4200, 18500, 26, 21, 850) == (
        8_000_000 + 980_500 + 464_100
    )
    assert leather_hide_curing_cents(1, 640, 0, 18500, 0, 21, 850) == 640


def test_natural_rubber_bale() -> None:
    # 38.4 t in 35 kg bales is 1098 bales at 42.00, less 1.8% dirt
    # (rounded through apply_bp), plus 96 smokehouse hours at 38.00.
    assert natural_rubber_bale_cents(38_400_000, 35000, 4200, 180, 96, 3800) == (
        4_611_600 - 83_009 + 364_800
    )
    assert natural_rubber_bale_cents(35_000, 35000, 4200, 0, 0, 3800) == 4200


def test_nickel_escort() -> None:
    # 27.3 t bills 28 t at 14,250.00, 96.5% payable; 4 guards over 640 km
    # at 1.85 a guard-kilometre.
    assert nickel_escort_cents(27_300_000, 1_425_000, 9650, 4, 640, 185) == (38_503_500 + 473_600)
    assert nickel_escort_cents(1_000_000, 1_425_000, 10000, 0, 640, 185) == 1_425_000


def test_ship_recycling_recovery() -> None:
    # 92% of 18,400 t lightweight is 16,928 t of steel at 385.00, plus
    # equipment resale, less 640 t of waste at 610.00 a tonne.
    assert ship_recycling_recovery_cents(
        18_400_000_000, 38500, 9200, 640_000_000, 61000, 48_500_000
    ) == (651_728_000 + 48_500_000 - 39_040_000)
    with pytest.raises(DomainError) as caught:
        ship_recycling_recovery_cents(1_000_000, 38500, 1000, 640_000_000, 61000, 0)
    assert caught.value.message == "recycling costs exceed recovered value"


def test_emissions_allowance() -> None:
    # 70% coverage of 12,480 t of CO2 is 8736 one-tonne allowances at
    # 84.00, plus 6 verifier days at 1450.00.
    assert emissions_allowance_cents(12_480_000_000, 7000, 1_000_000, 8400, 6, 145000) == (
        73_382_400 + 870_000
    )
    # One covered gram still bills a whole allowance.
    assert emissions_allowance_cents(2, 5000, 1_000_000, 8400, 0, 145000) == 8400


def test_solar_module_replacement() -> None:
    # 18400 modules at 68.50; 594 started pallets at 42.00; 0.85% cracked
    # bills 157 whole replacement modules.
    assert solar_module_replacement_cents(18400, 6850, 31, 4200, 85) == (
        126_040_000 + 2_494_800 + 1_075_450
    )
    assert solar_module_replacement_cents(31, 6850, 31, 4200, 0) == 31 * 6850 + 4200


def test_spice_sterilisation() -> None:
    # 3200 bags at 14.50 with 6.25% grinding uplift and 2.4% residue
    # allowance; 18.4 t sterilised bills 19 t at 92.00.
    assert spice_sterilisation_cents(3200, 1450, 625, 240, 18_400_000, 9200) == (
        4_640_000 + 290_000 - 111_360 + 174_800
    )
    assert spice_sterilisation_cents(1, 1450, 0, 0, 0, 9200) == 1450


def test_tobacco_excise() -> None:
    # 840 cases packed at 38.50; duty 11.5% on 4250.00 a case; 72
    # fumigation hours at 64.00.
    assert tobacco_excise_cents(840, 3850, 425000, 1150, 72, 6400) == (
        3_234_000 + 41_055_000 + 460_800
    )
    assert tobacco_excise_cents(1, 3850, 425000, 0, 0, 6400) == 3850


def test_wool_scouring() -> None:
    # 62% yield on 24.6 t greasy is 15.252 t clean, billing 16 t at
    # 6850.00 less 1.8% vegetable matter; scouring on 25 greasy tonnes.
    assert wool_scouring_cents(24_600_000, 6200, 685000, 180, 42000) == (
        10_960_000 - 197_280 - 1_050_000
    )
    with pytest.raises(DomainError) as caught:
        wool_scouring_cents(24_600_000, 100, 685000, 180, 42000)
    assert caught.value.message == "scouring costs exceed clean wool value"


def test_round7b_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        edible_oil_heating_cents(42_500_000, -1, 36, 14500, 250)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "tonne_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        spice_sterilisation_cents(3200, 1450, 10001, 240, 18_400_000, 9200)
    with pytest.raises(DomainError):
        emissions_allowance_cents(0, 7000, 1_000_000, 8400, 6, 145000)
