"""Specialist freight calculators: project and sensitive cargo charges.

Integer cents, basis points, grams and millimetres throughout. Billable
quantities round up, allowances round through ``apply_bp``.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive

#: Air carriage caps lithium-battery state of charge at 30%.
MAX_BATTERY_SOC_BP = 3000


def _ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def _share_bp(name: str, bp: int) -> None:
    if bp < 0 or bp > FULL_BP:
        raise refuse("bad_value", f"{name} cannot exceed 100%")


def aggregate_load_cents(grams: int, rate_cents: int, moisture_bp: int, washout_cents: int) -> int:
    """Aggregate by started tonne, net of moisture, plus the washout."""
    _positive("grams", grams)
    _non_negative(rate_cents=rate_cents, washout_cents=washout_cents)
    _share_bp("moisture share", moisture_bp)
    gross = _ceil_div(grams, 1_000_000) * rate_cents
    return gross - apply_bp(gross, moisture_bp) + washout_cents


def film_trucks_cents(trucks: int, days: int, day_cents: int, permit_bp: int) -> int:
    """Location equipment trucks by the day plus the permit share."""
    _positive("trucks", trucks)
    _positive("days", days)
    _non_negative(day_cents=day_cents)
    _share_bp("permit share", permit_bp)
    base = trucks * days * day_cents
    return base + apply_bp(base, permit_bp)


def event_freight_cents(crates: int, crate_cents: int, screening_cents: int, rush_bp: int) -> int:
    """Event crates with security screening and a rush uplift."""
    _positive("crates", crates)
    _non_negative(crate_cents=crate_cents, screening_cents=screening_cents)
    _share_bp("rush uplift", rush_bp)
    subtotal = crates * (crate_cents + screening_cents)
    return subtotal + apply_bp(subtotal, rush_bp)


def instrument_tour_cents(cases: int, case_cents: int, value_cents: int, insurance_bp: int) -> int:
    """Instrument cases on tour plus declared-value insurance."""
    _positive("cases", cases)
    _non_negative(case_cents=case_cents, value_cents=value_cents)
    _share_bp("insurance share", insurance_bp)
    return cases * case_cents + apply_bp(value_cents, insurance_bp)


def paddock_freight_cents(
    cars: int, car_cents: int, tyre_sets: int, set_cents: int, weekend_bp: int
) -> int:
    """Race cars and tyre sets to the paddock with a weekend uplift."""
    _positive("cars", cars)
    _non_negative(car_cents=car_cents, tyre_sets=tyre_sets, set_cents=set_cents)
    _share_bp("weekend uplift", weekend_bp)
    base = cars * car_cents + tyre_sets * set_cents
    return base + apply_bp(base, weekend_bp)


def satellite_freight_cents(grams: int, kg_cents: int, room_days: int, day_cents: int) -> int:
    """Satellite freight by started kilogram plus cleanroom days."""
    _positive("grams", grams)
    _non_negative(kg_cents=kg_cents, room_days=room_days, day_cents=day_cents)
    return _ceil_div(grams, 1000) * kg_cents + room_days * day_cents


def battery_pack_cents(
    packs: int, pack_cents: int, damaged: int, damaged_cents: int, soc_bp: int
) -> int:
    """Battery packs plus damaged-pack handling, state of charge capped."""
    _positive("packs", packs)
    _non_negative(pack_cents=pack_cents, damaged=damaged, damaged_cents=damaged_cents)
    _share_bp("state of charge", soc_bp)
    if soc_bp > MAX_BATTERY_SOC_BP:
        raise refuse("bad_value", "state of charge cannot exceed 30% for air carriage")
    if damaged > packs:
        raise refuse("bad_value", "damaged packs cannot exceed total packs")
    return packs * pack_cents + damaged * damaged_cents


def tube_trailer_cents(grams: int, kg_cents: int, boiloff_bp: int, escort_cents: int) -> int:
    """Hydrogen by started kilogram net of boil-off, plus the escort."""
    _positive("grams", grams)
    _non_negative(kg_cents=kg_cents, escort_cents=escort_cents)
    _share_bp("boil-off share", boiloff_bp)
    gross = _ceil_div(grams, 1000) * kg_cents
    return gross - apply_bp(gross, boiloff_bp) + escort_cents


def capture_tonnes_cents(grams: int, tonne_cents: int, credit_bp: int, injection_cents: int) -> int:
    """Captured CO2 by started tonne net of the credit, plus injection."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, injection_cents=injection_cents)
    _share_bp("credit share", credit_bp)
    gross = _ceil_div(grams, 1_000_000) * tonne_cents
    return gross - apply_bp(gross, credit_bp) + injection_cents


def device_freight_cents(
    devices: int, device_cents: int, kit_cents: int, white_glove_bp: int
) -> int:
    """Medical devices with sterile kits and a white-glove uplift."""
    _positive("devices", devices)
    _non_negative(device_cents=device_cents, kit_cents=kit_cents)
    _share_bp("white-glove uplift", white_glove_bp)
    base = devices * (device_cents + kit_cents)
    return base + apply_bp(base, white_glove_bp)


def dry_ice_samples_cents(
    samples: int, sample_cents: int, ice_grams: int, block_grams: int, block_cents: int
) -> int:
    """Samples plus dry ice billed by the started block."""
    _positive("samples", samples)
    _positive("block_grams", block_grams)
    _non_negative(sample_cents=sample_cents, ice_grams=ice_grams, block_cents=block_cents)
    blocks = _ceil_div(ice_grams, block_grams)
    return samples * sample_cents + blocks * block_cents


def peak_season_cents(cartons: int, base_cents: int, peak_cartons: int, peak_bp: int) -> int:
    """Seasonal cartons at base rate, peak cartons carrying the uplift."""
    _non_negative(cartons=cartons, base_cents=base_cents, peak_cartons=peak_cartons)
    _share_bp("peak uplift", peak_bp)
    if peak_cartons > cartons:
        raise refuse("bad_value", "peak cartons cannot exceed total cartons")
    return cartons * base_cents + apply_bp(peak_cartons * base_cents, peak_bp)


def yacht_transport_cents(length_mm: int, metre_cents: int, cradle_cents: int, wrap_bp: int) -> int:
    """Yacht deck freight by started metre, cradle, and shrink-wrap."""
    _positive("length_mm", length_mm)
    _non_negative(metre_cents=metre_cents, cradle_cents=cradle_cents)
    _share_bp("shrink-wrap share", wrap_bp)
    base = _ceil_div(length_mm, 1000) * metre_cents
    return base + cradle_cents + apply_bp(base, wrap_bp)


def engine_stand_cents(engines: int, days: int, stand_day_cents: int, premium_bp: int) -> int:
    """Engine stand hire by the day plus the premium share."""
    _positive("engines", engines)
    _positive("days", days)
    _non_negative(stand_day_cents=stand_day_cents)
    _share_bp("premium share", premium_bp)
    base = engines * days * stand_day_cents
    return base + apply_bp(base, premium_bp)


def crane_standby_cents(capacity_t: int, hours: int, rate_cents: int, standby_bp: int) -> int:
    """Crane hire by capacity tonne-hour net of wind standby."""
    _positive("capacity_t", capacity_t)
    _positive("hours", hours)
    _non_negative(rate_cents=rate_cents)
    _share_bp("standby share", standby_bp)
    gross = capacity_t * hours * rate_cents
    return gross - apply_bp(gross, standby_bp)


def home_modules_cents(
    modules: int, module_cents: int, width_mm: int, free_width_mm: int, oversize_cents: int
) -> int:
    """Housing modules plus oversize per started 100 mm over free width."""
    _positive("modules", modules)
    _positive("width_mm", width_mm)
    _non_negative(
        module_cents=module_cents, free_width_mm=free_width_mm, oversize_cents=oversize_cents
    )
    excess_units = _ceil_div(max(width_mm - free_width_mm, 0), 100)
    return modules * (module_cents + excess_units * oversize_cents)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "cement-aggregate-load",
            "Cement and aggregate load in cents",
            "grams rate_cents moisture_bp washout_cents",
            aggregate_load_cents,
        ),
        _calc(
            "film-equipment-trucks",
            "Film equipment trucks in cents",
            "trucks days day_cents permit_bp",
            film_trucks_cents,
        ),
        _calc(
            "sports-event-freight",
            "Sports event freight in cents",
            "crates crate_cents screening_cents rush_bp",
            event_freight_cents,
        ),
        _calc(
            "orchestra-instrument-tour",
            "Orchestra instrument tour in cents",
            "cases case_cents value_cents insurance_bp",
            instrument_tour_cents,
        ),
        _calc(
            "motorsport-paddock-freight",
            "Motorsport paddock freight in cents",
            "cars car_cents tyre_sets set_cents weekend_bp",
            paddock_freight_cents,
        ),
        _calc(
            "satellite-cleanroom-freight",
            "Satellite cleanroom freight in cents",
            "grams kg_cents room_days day_cents",
            satellite_freight_cents,
        ),
        _calc(
            "battery-pack-freight",
            "Battery pack freight in cents",
            "packs pack_cents damaged damaged_cents soc_bp",
            battery_pack_cents,
        ),
        _calc(
            "hydrogen-tube-trailer",
            "Hydrogen tube trailer in cents",
            "grams kg_cents boiloff_bp escort_cents",
            tube_trailer_cents,
        ),
        _calc(
            "carbon-capture-tonnes",
            "Carbon capture tonnes in cents",
            "grams tonne_cents credit_bp injection_cents",
            capture_tonnes_cents,
        ),
        _calc(
            "hospital-device-freight",
            "Hospital device freight in cents",
            "devices device_cents kit_cents white_glove_bp",
            device_freight_cents,
        ),
        _calc(
            "laboratory-dry-ice",
            "Laboratory dry ice in cents",
            "samples sample_cents ice_grams block_grams block_cents",
            dry_ice_samples_cents,
        ),
        _calc(
            "retail-peak-season",
            "Retail peak season in cents",
            "cartons base_cents peak_cartons peak_bp",
            peak_season_cents,
        ),
        _calc(
            "yacht-deck-transport",
            "Yacht deck transport in cents",
            "length_mm metre_cents cradle_cents wrap_bp",
            yacht_transport_cents,
        ),
        _calc(
            "aircraft-engine-stand",
            "Aircraft engine stand in cents",
            "engines days stand_day_cents premium_bp",
            engine_stand_cents,
        ),
        _calc(
            "crane-hire-standby",
            "Crane hire and standby in cents",
            "capacity_t hours rate_cents standby_bp",
            crane_standby_cents,
        ),
        _calc(
            "modular-home-modules",
            "Modular home modules in cents",
            "modules module_cents width_mm free_width_mm oversize_cents",
            home_modules_cents,
        ),
    )
}
