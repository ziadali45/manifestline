"""Additional freight calculators, merged into the calculator registry."""

from __future__ import annotations

from manifestline.calc_common import Calculator
from manifestline.calc_common import calc as _calc
from manifestline.errors import refuse
from manifestline.validation import apply_bp, ratio_bp
from manifestline.validation import positive as _positive


def revenue_tonne_grams(actual_grams: int, volume_mm3: int) -> int:
    """Revenue tonne: greater of mass (t) and volume (cbm), in grams-equiv."""
    volumetric = volume_mm3 // 1000  # 1 cbm = 1 revenue tonne = 1e6 g; mm3/1000
    return max(actual_grams, volumetric)


def stack_weight_grams(tier_weights_grams: int, tiers: int) -> int:
    _positive("tiers", tiers)
    return tier_weights_grams * tiers


def axle_load_grams(total_grams: int, axles: int) -> int:
    _positive("axles", axles)
    return -(-total_grams // axles)


def insurance_value_cents(invoice_cents: int, uplift_bp: int) -> int:
    """Insured value: invoice plus uplift (commonly 10%)."""
    return invoice_cents + apply_bp(invoice_cents, uplift_bp)


def freight_all_kinds_cents(base_cents: int, surcharge_bp: int, discount_bp: int) -> int:
    gross = base_cents + apply_bp(base_cents, surcharge_bp)
    return gross - apply_bp(gross, discount_bp)


def transit_days(distance_km: int, speed_km_per_day: int) -> int:
    _positive("speed_km_per_day", speed_km_per_day)
    return -(-distance_km // speed_km_per_day)


def co2_grams(distance_km: int, grams_per_tonne_km: int, tonnes: int) -> int:
    if distance_km < 0 or grams_per_tonne_km < 0 or tonnes < 0:
        raise refuse("bad_value", "emission inputs cannot be negative")
    return distance_km * grams_per_tonne_km * tonnes


def load_factor_bp(used_grams: int, capacity_grams: int) -> int | None:
    return ratio_bp(used_grams, capacity_grams)


def break_even_units(fixed_cents: int, price_cents: int, variable_cents: int) -> int | None:
    margin = price_cents - variable_cents
    if margin <= 0:
        return None
    return -(-fixed_cents // margin)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "revenue-tonne-grams",
            "Revenue tonne in gram-equivalents",
            "actual_grams volume_mm3",
            revenue_tonne_grams,
        ),
        _calc(
            "stack-weight",
            "Stacked weight in grams",
            "tier_weights_grams tiers",
            stack_weight_grams,
        ),
        _calc("axle-load", "Load per axle in grams", "total_grams axles", axle_load_grams),
        _calc(
            "insurance-value",
            "Insured value with uplift in cents",
            "invoice_cents uplift_bp",
            insurance_value_cents,
        ),
        _calc(
            "freight-all-kinds",
            "Freight after surcharge and discount",
            "base_cents surcharge_bp discount_bp",
            freight_all_kinds_cents,
        ),
        _calc(
            "transit-days",
            "Transit days at daily speed",
            "distance_km speed_km_per_day",
            transit_days,
        ),
        _calc(
            "co2-grams", "CO2 grams for a leg", "distance_km grams_per_tonne_km tonnes", co2_grams
        ),
        _calc(
            "load-factor-bp",
            "Load factor in basis points",
            "used_grams capacity_grams",
            load_factor_bp,
        ),
        _calc(
            "break-even-units",
            "Break-even units",
            "fixed_cents price_cents variable_cents",
            break_even_units,
        ),
    )
}
