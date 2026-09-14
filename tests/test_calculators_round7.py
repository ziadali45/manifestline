"""Exact outcomes for the round-seven freight calculators.

The functions are called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY`` (and so the CLI dispatch), after
which these cases can move to ``calculators.run`` unchanged.
"""

import pytest

from manifestline.calculators_materials_trade import (
    REGISTRY,
    aluminium_bundle_freight_cents,
    coffee_export_bagging_cents,
    cotton_bale_compression_cents,
    cruise_provisioning_cents,
    garment_consolidation_cents,
    glass_crate_packing_cents,
    household_move_cents,
    machinery_crating_cents,
    parcel_cross_border_cents,
    produce_precooling_cents,
    recycled_metal_assay_cents,
    steel_coil_levelling_cents,
    timber_kiln_drying_cents,
    valuable_vault_custody_cents,
    waste_disposal_cents,
    wine_excise_stamp_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "aluminium-bundle-freight",
        "coffee-export-bagging",
        "cotton-bale-compression",
        "cruise-provisioning-turnaround",
        "garment-carton-consolidation",
        "glass-crate-packing",
        "household-move-storage",
        "machinery-crating",
        "parcel-cross-border-duty",
        "produce-precooling",
        "recycled-metal-assay",
        "steel-coil-levelling",
        "timber-kiln-drying",
        "valuable-vault-custody",
        "waste-consignment-disposal",
        "wine-excise-stamps",
    ]
    assert REGISTRY["cruise-provisioning-turnaround"].params == (
        "pallets",
        "pallet_cents",
        "chilled_pallets",
        "chilled_bp",
        "window_hours",
        "free_hours",
        "hour_cents",
    )
    assert REGISTRY["timber-kiln-drying"].params == (
        "boards",
        "board_cents",
        "starting_moisture_bp",
        "target_moisture_bp",
        "point_cents",
    )


def test_aluminium_bundle_freight_rounds_up() -> None:
    # 1250 ingots at 25 a bundle is 50 bundles at 42.00; 18.4 t bills 19 t.
    assert aluminium_bundle_freight_cents(1250, 25, 4200, 18_400_000, 6500) == (210_000 + 123_500)
    assert aluminium_bundle_freight_cents(26, 25, 4200, 1, 6500) == 8400 + 6500
    with pytest.raises(DomainError):
        aluminium_bundle_freight_cents(1250, 0, 4200, 18_400_000, 6500)


def test_cotton_bale_compression() -> None:
    # 480 bales at 18.50 less 6.5% moisture; 21 storage days at 0.35 a bale.
    assert cotton_bale_compression_cents(480, 1850, 650, 21, 35) == (888_000 - 57_720 + 352_800)
    assert cotton_bale_compression_cents(480, 1850, 0, 0, 35) == 888_000


def test_glass_crate_packing() -> None:
    # 320 crates at 24.00; 96 fragile carry 12.5%; 12450 kg at 0.18.
    assert glass_crate_packing_cents(320, 2400, 96, 1250, 12_450_000, 18) == (
        768_000 + 28_800 + 224_100
    )
    with pytest.raises(DomainError) as caught:
        glass_crate_packing_cents(320, 2400, 321, 1250, 12_450_000, 18)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "fragile crates cannot exceed total crates",
    )


def test_cruise_provisioning_turnaround() -> None:
    # 86 pallets at 145.00; 34 chilled carry 8%; 3 overtime hours at 275.00.
    assert cruise_provisioning_cents(86, 14500, 34, 800, 11, 8, 27500) == (
        1_247_000 + 39_440 + 82_500
    )
    assert cruise_provisioning_cents(86, 14500, 0, 800, 6, 8, 27500) == 1_247_000
    with pytest.raises(DomainError):
        cruise_provisioning_cents(86, 14500, 87, 800, 11, 8, 27500)


def test_steel_coil_levelling() -> None:
    # Width 1850 over standard 1500 is 4 started 100 mm units at 6.50 a coil.
    assert steel_coil_levelling_cents(42, 9800, 1850, 1500, 650) == 42 * (9800 + 2600)
    assert steel_coil_levelling_cents(42, 9800, 1400, 1500, 650) == 411_600


def test_timber_kiln_drying() -> None:
    # 48% down to 12% removes 36 points at 0.09 on top of 3.15 a board.
    assert timber_kiln_drying_cents(2400, 315, 4800, 1200, 9) == 2400 * (315 + 324)
    # A 36.5-point drop bills 37 started points.
    assert timber_kiln_drying_cents(100, 315, 4850, 1200, 9) == 100 * (315 + 333)
    with pytest.raises(DomainError) as caught:
        timber_kiln_drying_cents(2400, 315, 1200, 1200, 9)
    assert caught.value.message == "target moisture must be below starting moisture"


def test_produce_precooling() -> None:
    # 1750 crates at 6.20 plus 26400 kg at 0.14, less 4.5% shrink.
    assert produce_precooling_cents(1750, 620, 26_400_000, 14, 450) == 1_454_600 - 65_457
    assert produce_precooling_cents(1, 620, 1, 14, 0) == 634


def test_wine_excise_stamps() -> None:
    # 9600 bottles at 1.85 duty less 2% breakage; 20 stamp rolls at 42.00.
    assert wine_excise_stamp_cents(9600, 185, 500, 4200, 200) == (1_776_000 - 35_520 + 84_000)
    assert wine_excise_stamp_cents(501, 185, 500, 4200, 0) == 501 * 185 + 8400


def test_garment_consolidation() -> None:
    # 840 cartons at 9.75 plus 210 hanging at 6.40, peak share 7.5%.
    assert garment_consolidation_cents(840, 975, 210, 640, 750) == 953_400 + 71_505
    with pytest.raises(DomainError):
        garment_consolidation_cents(840, 975, 841, 640, 750)


def test_machinery_crating() -> None:
    # 17 crates at 485.00; 63.2 t bills 64 t at 72.00; 5 oversize carry 18%.
    assert machinery_crating_cents(17, 48500, 63_200_000, 7200, 5, 1800) == (
        824_500 + 460_800 + 43_650
    )
    with pytest.raises(DomainError):
        machinery_crating_cents(17, 48500, 63_200_000, 7200, 18, 1800)


def test_coffee_export_bagging() -> None:
    # 29.4 t in 60 kg bags is 490 bags at 13.50, less 3% defects, fumigation.
    assert coffee_export_bagging_cents(29_400_000, 60_000, 1350, 300, 18500) == (
        661_500 - 19_845 + 18_500
    )
    assert coffee_export_bagging_cents(60_001, 60_000, 1350, 0, 0) == 2700


def test_recycled_metal_assay() -> None:
    # 42.5 t bills 43 t at 385.00, 82% payable, refining 29.00 a tonne.
    assert recycled_metal_assay_cents(42_500_000, 38500, 8200, 2900) == (1_357_510 - 124_700)
    with pytest.raises(DomainError) as caught:
        recycled_metal_assay_cents(1_000_000, 38500, 1000, 29000)
    assert caught.value.message == "refining charge exceeds payable metal value"


def test_household_move_storage() -> None:
    # 9 rooms at 685.00 plus 12% packing and 6 storage weeks at 240.00.
    assert household_move_cents(9, 68500, 1200, 6, 24000) == 616_500 + 73_980 + 144_000
    assert household_move_cents(1, 68500, 0, 0, 24000) == 68_500


def test_valuable_vault_custody() -> None:
    # Custody 0.35% of 485000.00; 12 vault days; 3 escorts for 12 days.
    assert valuable_vault_custody_cents(48_500_000, 35, 12, 18500, 3, 42000) == (
        169_750 + 222_000 + 1_512_000
    )
    with pytest.raises(DomainError):
        valuable_vault_custody_cents(48_500_000, 35, 0, 18500, 3, 42000)


def test_waste_disposal() -> None:
    # 27.3 t bills 28 t at 94.00 plus gate fee; 12.5% rejected bills 4 t.
    assert waste_disposal_cents(27_300_000, 9400, 15000, 1250, 6100) == (263_200 + 15_000 + 24_400)
    assert waste_disposal_cents(1_000_000, 9400, 15000, 0, 6100) == 24_400


def test_parcel_cross_border_duty() -> None:
    # 12500 parcels at 8.40; duty 11% on 62.00 average; returns 4% of freight.
    assert parcel_cross_border_cents(12500, 840, 6200, 1100, 400) == (
        10_500_000 + 8_525_000 - 420_000
    )
    assert parcel_cross_border_cents(1, 840, 6200, 0, 10000) == 0


def test_round7_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        cotton_bale_compression_cents(480, -1, 650, 21, 35)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "bale_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        glass_crate_packing_cents(320, 2400, 96, 10001, 12_450_000, 18)
    with pytest.raises(DomainError):
        parcel_cross_border_cents(0, 840, 6200, 1100, 400)
