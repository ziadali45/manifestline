"""Trade-lane calculators: exact outcomes and refusals."""

from conftest import refuses
from manifestline import calculators


def test_consolidation_share_rounds_up() -> None:
    values = {"total_cents": 100001, "part_grams": 1, "total_grams": 3}
    assert calculators.run("consolidation-share", values) == 33334
    with refuses("bad_value"):
        calculators.run("consolidation-share", {**values, "total_grams": 0})


def test_feeder_leg_and_cross_trade_margin() -> None:
    assert (
        calculators.run(
            "feeder-leg", {"base_cents": 500000, "transhipments": 2, "handling_cents": 45000}
        )
        == 590000
    )
    assert (
        calculators.run(
            "cross-trade-margin", {"sell_cents": 900000, "buy_cents": 700000, "agent_bp": 250}
        )
        == 177500
    )


def test_bonded_storage_and_tariff_duty() -> None:
    assert (
        calculators.run(
            "bonded-storage",
            {"pallets": 10, "days": 30, "rate_cents": 1200, "duty_bp": 500},
        )
        == 378000
    )
    assert (
        calculators.run(
            "tariff-duty",
            {"customs_value_cents": 1000000, "duty_bp": 1000, "excise_bp": 500},
        )
        == 155000
    )


def test_origin_saving_and_phyto_sampling() -> None:
    assert (
        calculators.run("origin-saving", {"mfn_duty_cents": 200000, "preference_bp": 7500}) == 50000
    )
    assert (
        calculators.run(
            "phyto-inspection", {"containers": 41, "fee_cents": 9000, "sampled_bp": 1000}
        )
        == 45000
    )


def test_livestock_space_and_pharma_lane() -> None:
    assert (
        calculators.run("livestock-space", {"head_count": 120, "length_mm": 900, "width_mm": 600})
        == 64800000
    )
    assert (
        calculators.run(
            "pharma-lane",
            {"base_cents": 685000, "qualification_cents": 240001, "shipments": 4},
        )
        == 745001
    )


def test_vehicle_deck_and_tank_heating() -> None:
    assert (
        calculators.run("vehicle-deck", {"units": 850, "rate_cents": 42000, "damage_bp": 75})
        == 35967750
    )
    assert (
        calculators.run(
            "tank-heating", {"days": 6, "steam_cents_per_day": 38000, "cleaning_cents": 95000}
        )
        == 323000
    )


def test_steel_timber_and_produce() -> None:
    assert (
        calculators.run(
            "steel-bundle-grams", {"coils": 12, "coil_grams": 24000000, "dunnage_bp": 40}
        )
        == 289152000
    )
    assert (
        calculators.run(
            "timber-volume",
            {"pieces": 400, "length_mm": 4200, "width_mm": 200, "thickness_mm": 50},
        )
        == 16800000000
    )
    assert (
        calculators.run("produce-shrink-grams", {"packed_grams": 18000000, "shrink_bp": 320})
        == 17424000
    )


def test_exhibition_and_relief() -> None:
    assert (
        calculators.run(
            "exhibition-stand",
            {"area_mm2": 54000000, "rate_cents_per_m2": 18500, "days": 5},
        )
        == 4995000
    )
    assert (
        calculators.run("relief-kit", {"kits": 2000, "unit_cents": 3400, "airlift_bp": 1800})
        == 8024000
    )
    with refuses("bad_value"):
        calculators.run("relief-kit", {"kits": -1, "unit_cents": 3400, "airlift_bp": 1800})
