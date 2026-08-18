"""Exact outcomes for the industrial calculators.

Called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY``.
"""

import pytest

from manifestline.calculators_industrial import (
    REGISTRY,
    data_centre_rack_freight_cents,
    medical_imaging_scanner_freight_cents,
    power_transformer_oil_freight_cents,
    rolling_stock_haulage_cents,
    semiconductor_esd_freight_cents,
    ship_engine_heavylift_cents,
    turbine_blade_escort_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "data-centre-rack-freight",
        "medical-imaging-scanner-freight",
        "power-transformer-oil-freight",
        "rolling-stock-haulage",
        "semiconductor-esd-freight",
        "ship-engine-heavylift",
        "turbine-blade-escort",
    ]
    assert REGISTRY["semiconductor-esd-freight"].params == (
        "cassette_count",
        "cassette_cents",
        "shielded_bp",
        "shield_surcharge_bp",
        "logger_count",
        "logger_cents",
    )


def test_semiconductor_esd_freight() -> None:
    # 240 cassettes at 18.50; a quarter shielded at an 8% surcharge;
    # 180 shock loggers at 4.20.
    assert semiconductor_esd_freight_cents(240, 1850, 2500, 800, 180, 420) == (
        444_000 + 8_880 + 75_600
    )
    # Nothing shielded and no loggers is plain cassette freight.
    assert semiconductor_esd_freight_cents(100, 1000, 0, 800, 0, 420) == 100_000
    with pytest.raises(DomainError) as caught:
        semiconductor_esd_freight_cents(10, 1850, 2500, 800, 11, 420)
    assert caught.value.message == "more shock loggers than cassettes to carry them"


def test_turbine_blade_escort() -> None:
    # 12 blades of 18.5 t bill 222 tonne-kilometres a kilometre over
    # 620 km at 1.45; 12 escorts for 3 days at 485.00.
    assert turbine_blade_escort_cents(12, 18_500_000, 145, 620, 12, 3, 48500) == (
        19_957_800 + 1_746_000
    )
    assert turbine_blade_escort_cents(1, 1_000_000, 100, 10, 2, 1, 5000) == 11_000
    with pytest.raises(DomainError) as caught:
        turbine_blade_escort_cents(12, 18_500_000, 145, 620, 11, 3, 48500)
    assert caught.value.message == "every blade needs its own escort vehicle"


def test_rolling_stock_haulage() -> None:
    # 48 coaches of 42 t need 34 wagons of 60 t at 1850.00, plus a
    # brake test per coach at 125.00.
    assert rolling_stock_haulage_cents(48, 42_000_000, 60_000_000, 185000, 12500) == (
        6_290_000 + 600_000
    )
    # Two 30 t vehicles fill one wagon exactly.
    assert rolling_stock_haulage_cents(2, 30_000_000, 60_000_000, 185000, 12500) == 210_000
    with pytest.raises(DomainError) as caught:
        rolling_stock_haulage_cents(48, 61_000_000, 60_000_000, 185000, 12500)
    assert caught.value.message == "a single vehicle exceeds wagon capacity"


def test_ship_engine_heavylift() -> None:
    # 12 lifts at 4850.00 plus 6.5% rigging.
    assert ship_engine_heavylift_cents(12, 280_000_000, 320_000_000, 485000, 650) == (
        5_820_000 + 378_300
    )
    assert ship_engine_heavylift_cents(1, 100_000_000, 320_000_000, 485000, 0) == 485_000
    with pytest.raises(DomainError) as caught:
        ship_engine_heavylift_cents(12, 321_000_000, 320_000_000, 485000, 650)
    assert caught.value.message == "a single engine exceeds crane capacity"


def test_power_transformer_oil_freight() -> None:
    # Three quarters of 18 units' 24 t of oil stays in the tanks, so
    # 108 t ships in 4 tankers of 30 t at 2150.00, plus a spill kit
    # per unit at 185.00.
    assert power_transformer_oil_freight_cents(18, 24_000_000, 7500, 30_000_000, 215000, 18500) == (
        860_000 + 333_000
    )
    assert (
        power_transformer_oil_freight_cents(1, 10_000_000, 0, 30_000_000, 215000, 18500) == 233_500
    )
    with pytest.raises(DomainError) as caught:
        power_transformer_oil_freight_cents(18, 24_000_000, 10000, 30_000_000, 215000, 18500)
    assert caught.value.message == "retained oil leaves nothing to ship"


def test_data_centre_rack_freight() -> None:
    # 260 racks of 1.15 t need 25 vehicles of 12 t at 965.00; 40%
    # shock-mounted at 72.00 a rack.
    assert data_centre_rack_freight_cents(260, 1_150_000, 12_000_000, 96500, 4000, 7200) == (
        2_412_500 + 748_800
    )
    assert data_centre_rack_freight_cents(10, 1_000_000, 12_000_000, 96500, 0, 7200) == 96_500
    with pytest.raises(DomainError) as caught:
        data_centre_rack_freight_cents(260, 12_000_001, 12_000_000, 96500, 4000, 7200)
    assert caught.value.message == "a single rack exceeds vehicle capacity"


def test_medical_imaging_scanner_freight() -> None:
    # 14 scanners on air-ride at 1420.00, plus 385 kg of coolant at
    # 18.50 a started kilogram.
    assert medical_imaging_scanner_freight_cents(
        14, 6_800_000, 9_000_000, 142000, 385_000, 1850
    ) == (1_988_000 + 712_250)
    assert (
        medical_imaging_scanner_freight_cents(1, 5_000_000, 9_000_000, 142000, 0, 1850) == 142_000
    )
    with pytest.raises(DomainError) as caught:
        medical_imaging_scanner_freight_cents(14, 9_000_001, 9_000_000, 142000, 385_000, 1850)
    assert caught.value.message == "a single scanner exceeds deck capacity"


def test_industrial_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        semiconductor_esd_freight_cents(240, -1, 2500, 800, 180, 420)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "cassette_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        semiconductor_esd_freight_cents(240, 1850, 10001, 800, 180, 420)
    with pytest.raises(DomainError):
        turbine_blade_escort_cents(0, 18_500_000, 145, 620, 12, 3, 48500)
