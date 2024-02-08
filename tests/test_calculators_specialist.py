"""Exact outcomes for the specialist freight calculators.

The functions are called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY`` (and so the CLI dispatch), after
which these cases can move to ``calculators.run`` unchanged.
"""

import pytest

from manifestline.calculators_specialist import (
    REGISTRY,
    aggregate_load_cents,
    battery_pack_cents,
    capture_tonnes_cents,
    crane_standby_cents,
    device_freight_cents,
    dry_ice_samples_cents,
    engine_stand_cents,
    event_freight_cents,
    film_trucks_cents,
    home_modules_cents,
    instrument_tour_cents,
    paddock_freight_cents,
    peak_season_cents,
    satellite_freight_cents,
    tube_trailer_cents,
    yacht_transport_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert {name: item.params for name, item in REGISTRY.items()} == {
        "cement-aggregate-load": (
            "grams",
            "rate_cents",
            "moisture_bp",
            "washout_cents",
        ),
        "film-equipment-trucks": (
            "trucks",
            "days",
            "day_cents",
            "permit_bp",
        ),
        "sports-event-freight": ("crates", "crate_cents", "screening_cents", "rush_bp"),
        "orchestra-instrument-tour": (
            "cases",
            "case_cents",
            "value_cents",
            "insurance_bp",
        ),
        "motorsport-paddock-freight": (
            "cars",
            "car_cents",
            "tyre_sets",
            "set_cents",
            "weekend_bp",
        ),
        "satellite-cleanroom-freight": (
            "grams",
            "kg_cents",
            "room_days",
            "day_cents",
        ),
        "battery-pack-freight": (
            "packs",
            "pack_cents",
            "damaged",
            "damaged_cents",
            "soc_bp",
        ),
        "hydrogen-tube-trailer": ("grams", "kg_cents", "boiloff_bp", "escort_cents"),
        "carbon-capture-tonnes": (
            "grams",
            "tonne_cents",
            "credit_bp",
            "injection_cents",
        ),
        "hospital-device-freight": (
            "devices",
            "device_cents",
            "kit_cents",
            "white_glove_bp",
        ),
        "laboratory-dry-ice": (
            "samples",
            "sample_cents",
            "ice_grams",
            "block_grams",
            "block_cents",
        ),
        "retail-peak-season": ("cartons", "base_cents", "peak_cartons", "peak_bp"),
        "yacht-deck-transport": ("length_mm", "metre_cents", "cradle_cents", "wrap_bp"),
        "aircraft-engine-stand": (
            "engines",
            "days",
            "stand_day_cents",
            "premium_bp",
        ),
        "crane-hire-standby": (
            "capacity_t",
            "hours",
            "rate_cents",
            "standby_bp",
        ),
        "modular-home-modules": (
            "modules",
            "module_cents",
            "width_mm",
            "free_width_mm",
            "oversize_cents",
        ),
    }
    assert all(item.description.endswith("in cents") for item in REGISTRY.values())


def test_cement_aggregate_load_rounds_up() -> None:
    # 48.5 t bills as 49 started tonnes at 32.00, 4% moisture, washout.
    assert aggregate_load_cents(48_500_000, 3200, 400, 15_000) == 156_800 - 6272 + 15_000
    assert aggregate_load_cents(48_000_000, 3200, 0, 0) == 153_600
    with pytest.raises(DomainError) as caught:
        aggregate_load_cents(48_500_000, 3200, 10_001, 15_000)
    assert caught.value.code == "bad_value"


def test_film_equipment_trucks() -> None:
    # 6 trucks for 9 days at 850.00, permits 7.5% of hire.
    assert film_trucks_cents(6, 9, 85_000, 750) == 4_590_000 + 344_250
    with pytest.raises(DomainError) as caught:
        film_trucks_cents(0, 9, 85_000, 750)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "trucks must be positive",
    )


def test_sports_event_freight() -> None:
    # 420 crates at 18.50 plus 3.20 screening, rush uplift 12%.
    assert event_freight_cents(420, 1850, 320, 1200) == 911_400 + 109_368
    with pytest.raises(DomainError) as caught:
        event_freight_cents(420, 1850, 320, 10_001)
    assert caught.value.code == "bad_value"


def test_orchestra_instrument_tour() -> None:
    # 86 cases at 125.00, declared value 2400000.00 insured at 0.85%.
    assert instrument_tour_cents(86, 12_500, 240_000_000, 85) == 1_075_000 + 2_040_000
    with pytest.raises(DomainError) as caught:
        instrument_tour_cents(86, 12_500, -1, 85)
    assert caught.value.code == "bad_value"


def test_motorsport_paddock_freight() -> None:
    # 4 cars at 28000.00, 96 tyre sets at 420.00, weekend uplift 15%.
    assert paddock_freight_cents(4, 2_800_000, 96, 42_000, 1500) == (15_232_000 + 2_284_800)
    with pytest.raises(DomainError) as caught:
        paddock_freight_cents(4, 2_800_000, 96, 42_000, 10_001)
    assert caught.value.code == "bad_value"


def test_satellite_cleanroom_freight() -> None:
    # 2450 kg at 9.50 plus 6 cleanroom days at 1800.00.
    assert satellite_freight_cents(2_450_000, 950, 6, 180_000) == 2_327_500 + 1_080_000
    with pytest.raises(DomainError) as caught:
        satellite_freight_cents(0, 950, 6, 180_000)
    assert caught.value.code == "bad_value"


def test_battery_pack_freight() -> None:
    # 640 packs at 23.50, 12 damaged at 180.00, charge held at 28%.
    assert battery_pack_cents(640, 2350, 12, 18_000, 2800) == 1_504_000 + 216_000
    with pytest.raises(DomainError) as caught:
        battery_pack_cents(640, 2350, 12, 18_000, 3001)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "state of charge cannot exceed 30% for air carriage",
    )
    with pytest.raises(DomainError) as caught:
        battery_pack_cents(640, 2350, 641, 18_000, 2800)
    assert caught.value.code == "bad_value"


def test_hydrogen_tube_trailer() -> None:
    # 485 kg at 42.00, boil-off 2.5%, escort 650.00.
    assert tube_trailer_cents(485_000, 4200, 250, 65_000) == (2_037_000 - 50_925 + 65_000)
    with pytest.raises(DomainError) as caught:
        tube_trailer_cents(485_000, 4200, 10_001, 65_000)
    assert caught.value.code == "bad_value"


def test_carbon_capture_tonnes() -> None:
    # 12400 t at 68.50, credit 18%, injection 4500.00.
    assert capture_tonnes_cents(12_400_000_000, 6850, 1800, 450_000) == (
        84_940_000 - 15_289_200 + 450_000
    )
    with pytest.raises(DomainError) as caught:
        capture_tonnes_cents(0, 6850, 1800, 450_000)
    assert caught.value.code == "bad_value"


def test_hospital_device_freight() -> None:
    # 38 devices at 460.00 plus a 27.50 sterile kit each, white glove 22%.
    assert device_freight_cents(38, 46_000, 2750, 2200) == 1_852_500 + 407_550
    with pytest.raises(DomainError) as caught:
        device_freight_cents(0, 46_000, 2750, 2200)
    assert caught.value.code == "bad_value"


def test_laboratory_dry_ice_rounds_up() -> None:
    # 240 samples at 18.50; 97.5 kg dry ice bills as 20 blocks of 5 kg.
    assert dry_ice_samples_cents(240, 1850, 97_500, 5000, 3200) == 444_000 + 64_000
    assert dry_ice_samples_cents(240, 1850, 0, 5000, 3200) == 444_000
    with pytest.raises(DomainError) as caught:
        dry_ice_samples_cents(240, 1850, 97_500, 0, 3200)
    assert caught.value.code == "bad_value"


def test_retail_peak_season() -> None:
    # 5200 cartons at 6.40; the 1800 peak cartons carry a 35% uplift.
    assert peak_season_cents(5200, 640, 1800, 3500) == 3_328_000 + 403_200
    assert peak_season_cents(5200, 640, 0, 3500) == 3_328_000
    with pytest.raises(DomainError) as caught:
        peak_season_cents(5200, 640, 5201, 3500)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "peak cartons cannot exceed total cartons",
    )


def test_yacht_deck_transport_rounds_up() -> None:
    # 24.35 m bills as 25 started metres at 1450.00, cradle, wrap 6%.
    assert yacht_transport_cents(24_350, 145_000, 380_000, 600) == (3_625_000 + 380_000 + 217_500)
    with pytest.raises(DomainError) as caught:
        yacht_transport_cents(0, 145_000, 380_000, 600)
    assert caught.value.code == "bad_value"


def test_aircraft_engine_stand() -> None:
    # 3 engines, 26 stand days at 195.00, premium 9% of hire.
    assert engine_stand_cents(3, 26, 19_500, 900) == 1_521_000 + 136_890
    with pytest.raises(DomainError) as caught:
        engine_stand_cents(0, 26, 19_500, 900)
    assert caught.value.code == "bad_value"


def test_crane_hire_standby() -> None:
    # 250 t capacity, 14 hours at 3.80 per tonne-hour, standby 10%.
    assert crane_standby_cents(250, 14, 380, 1000) == 1_330_000 - 133_000
    with pytest.raises(DomainError) as caught:
        crane_standby_cents(250, 14, 380, 10_001)
    assert caught.value.code == "bad_value"


def test_modular_home_modules() -> None:
    # 8 modules at 18500.00; 4.20 m wide against 2.50 m free: 17 units.
    assert home_modules_cents(8, 1_850_000, 4200, 2500, 9500) == 8 * (1_850_000 + 17 * 9500)
    assert home_modules_cents(8, 1_850_000, 2500, 2500, 9500) == 8 * 1_850_000
    with pytest.raises(DomainError) as caught:
        home_modules_cents(0, 1_850_000, 4200, 2500, 9500)
    assert caught.value.code == "bad_value"
