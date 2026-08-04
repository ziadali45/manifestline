"""Freight calculators: semiconductors through medical imaging."""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def semiconductor_esd_freight_cents(
    cassette_count: int,
    cassette_cents: int,
    shielded_bp: int,
    shield_surcharge_bp: int,
    logger_count: int,
    logger_cents: int,
) -> int:
    """Cassette freight plus ESD shielding surcharge and one logger per cassette at most."""
    _positive("cassette_count", cassette_count)
    _non_negative(
        cassette_cents=cassette_cents,
        logger_count=logger_count,
        logger_cents=logger_cents,
    )
    share_bp("shielded share", shielded_bp)
    share_bp("shield surcharge share", shield_surcharge_bp)
    if logger_count > cassette_count:
        raise refuse("bad_value", "more shock loggers than cassettes to carry them")
    base = cassette_count * cassette_cents
    shielded = ceil_div(cassette_count * shielded_bp, FULL_BP) * cassette_cents
    return base + apply_bp(shielded, shield_surcharge_bp) + logger_count * logger_cents


def turbine_blade_escort_cents(
    blade_count: int,
    blade_grams: int,
    tonne_km_cents: int,
    distance_km: int,
    escort_count: int,
    escort_days: int,
    escort_day_cents: int,
) -> int:
    """Blade freight by started tonne-kilometre plus an escort vehicle per blade."""
    _positive("blade_count", blade_count)
    _positive("blade_grams", blade_grams)
    _positive("distance_km", distance_km)
    _positive("escort_days", escort_days)
    _non_negative(
        tonne_km_cents=tonne_km_cents,
        escort_count=escort_count,
        escort_day_cents=escort_day_cents,
    )
    if escort_count < blade_count:
        raise refuse("bad_value", "every blade needs its own escort vehicle")
    tonnes = ceil_div(blade_count * blade_grams, 1_000_000)
    freight = tonnes * distance_km * tonne_km_cents
    return freight + escort_count * escort_days * escort_day_cents


def rolling_stock_haulage_cents(
    vehicle_count: int,
    vehicle_grams: int,
    wagon_capacity_grams: int,
    wagon_cents: int,
    brake_test_cents: int,
) -> int:
    """Wagons to carry the vehicles by weight, plus a brake test per vehicle."""
    _positive("vehicle_count", vehicle_count)
    _positive("vehicle_grams", vehicle_grams)
    _positive("wagon_capacity_grams", wagon_capacity_grams)
    _non_negative(wagon_cents=wagon_cents, brake_test_cents=brake_test_cents)
    if vehicle_grams > wagon_capacity_grams:
        raise refuse("bad_value", "a single vehicle exceeds wagon capacity")
    wagons = ceil_div(vehicle_count * vehicle_grams, wagon_capacity_grams)
    return wagons * wagon_cents + vehicle_count * brake_test_cents


def ship_engine_heavylift_cents(
    engine_count: int,
    engine_grams: int,
    crane_capacity_grams: int,
    lift_cents: int,
    rigging_bp: int,
) -> int:
    """One heavy lift per engine within crane capacity, plus rigging share."""
    _positive("engine_count", engine_count)
    _positive("engine_grams", engine_grams)
    _positive("crane_capacity_grams", crane_capacity_grams)
    _non_negative(lift_cents=lift_cents)
    share_bp("rigging share", rigging_bp)
    if engine_grams > crane_capacity_grams:
        raise refuse("bad_value", "a single engine exceeds crane capacity")
    base = engine_count * lift_cents
    return base + apply_bp(base, rigging_bp)


def power_transformer_oil_freight_cents(
    unit_count: int,
    oil_grams_per_unit: int,
    retained_bp: int,
    tanker_capacity_grams: int,
    tanker_cents: int,
    spill_kit_cents: int,
) -> int:
    """Tankers for the oil not retained in the tanks, plus a spill kit per unit."""
    _positive("unit_count", unit_count)
    _positive("oil_grams_per_unit", oil_grams_per_unit)
    _positive("tanker_capacity_grams", tanker_capacity_grams)
    _non_negative(tanker_cents=tanker_cents, spill_kit_cents=spill_kit_cents)
    share_bp("retained oil share", retained_bp)
    shipped_grams = unit_count * oil_grams_per_unit * (FULL_BP - retained_bp) // FULL_BP
    if shipped_grams == 0:
        raise refuse("bad_value", "retained oil leaves nothing to ship")
    tankers = ceil_div(shipped_grams, tanker_capacity_grams)
    return tankers * tanker_cents + unit_count * spill_kit_cents


def data_centre_rack_freight_cents(
    rack_count: int,
    rack_grams: int,
    vehicle_capacity_grams: int,
    vehicle_cents: int,
    shock_mounted_bp: int,
    shock_mount_cents: int,
) -> int:
    """Vehicles to carry the racks by weight, plus shock mounts on the mounted share."""
    _positive("rack_count", rack_count)
    _positive("rack_grams", rack_grams)
    _positive("vehicle_capacity_grams", vehicle_capacity_grams)
    _non_negative(vehicle_cents=vehicle_cents, shock_mount_cents=shock_mount_cents)
    share_bp("shock-mounted share", shock_mounted_bp)
    if rack_grams > vehicle_capacity_grams:
        raise refuse("bad_value", "a single rack exceeds vehicle capacity")
    vehicles = ceil_div(rack_count * rack_grams, vehicle_capacity_grams)
    mounted = ceil_div(rack_count * shock_mounted_bp, FULL_BP)
    return vehicles * vehicle_cents + mounted * shock_mount_cents


def medical_imaging_scanner_freight_cents(
    scanner_count: int,
    scanner_grams: int,
    deck_capacity_grams: int,
    air_ride_cents: int,
    coolant_grams: int,
    coolant_kg_cents: int,
) -> int:
    """Air-ride carriage per scanner within deck capacity, plus coolant by started kilogram."""
    _positive("scanner_count", scanner_count)
    _positive("scanner_grams", scanner_grams)
    _positive("deck_capacity_grams", deck_capacity_grams)
    _non_negative(
        air_ride_cents=air_ride_cents,
        coolant_grams=coolant_grams,
        coolant_kg_cents=coolant_kg_cents,
    )
    if scanner_grams > deck_capacity_grams:
        raise refuse("bad_value", "a single scanner exceeds deck capacity")
    coolant = ceil_div(coolant_grams, 1_000) * coolant_kg_cents
    return scanner_count * air_ride_cents + coolant


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "semiconductor-esd-freight",
            "Semiconductor cassette ESD freight in cents",
            "cassette_count cassette_cents shielded_bp shield_surcharge_bp "
            "logger_count logger_cents",
            semiconductor_esd_freight_cents,
        ),
        _calc(
            "turbine-blade-escort",
            "Wind turbine blade escort freight in cents",
            "blade_count blade_grams tonne_km_cents distance_km escort_count "
            "escort_days escort_day_cents",
            turbine_blade_escort_cents,
        ),
        _calc(
            "rolling-stock-haulage",
            "Rail rolling stock haulage in cents",
            "vehicle_count vehicle_grams wagon_capacity_grams wagon_cents brake_test_cents",
            rolling_stock_haulage_cents,
        ),
        _calc(
            "ship-engine-heavylift",
            "Ship engine heavy-lift freight in cents",
            "engine_count engine_grams crane_capacity_grams lift_cents rigging_bp",
            ship_engine_heavylift_cents,
        ),
        _calc(
            "power-transformer-oil-freight",
            "Power transformer oil freight in cents",
            "unit_count oil_grams_per_unit retained_bp tanker_capacity_grams "
            "tanker_cents spill_kit_cents",
            power_transformer_oil_freight_cents,
        ),
        _calc(
            "data-centre-rack-freight",
            "Data centre rack freight in cents",
            "rack_count rack_grams vehicle_capacity_grams vehicle_cents "
            "shock_mounted_bp shock_mount_cents",
            data_centre_rack_freight_cents,
        ),
        _calc(
            "medical-imaging-scanner-freight",
            "Medical imaging scanner freight in cents",
            "scanner_count scanner_grams deck_capacity_grams air_ride_cents "
            "coolant_grams coolant_kg_cents",
            medical_imaging_scanner_freight_cents,
        ),
    )
}
