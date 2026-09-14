"""Freight arithmetic, wired into the CLI calculator registry.

All money is integer cents, rates basis points, mass grams, length
millimetres. Every helper here is reachable through ``calc run``; a
guard test fails if a helper is added without wiring.
"""

from __future__ import annotations

from manifestline import calculators_agri_health as _agri
from manifestline import calculators_allied as _allied
from manifestline import calculators_battery_minerals as _minerals
from manifestline import calculators_bulk_cargo as _bulk_cargo
from manifestline import calculators_commodities as _commodities
from manifestline import calculators_commodities2 as _commodities2
from manifestline import calculators_consumer_equipment as _consumer
from manifestline import calculators_freight as _freight
from manifestline import calculators_fruit as _fruit
from manifestline import calculators_industrial as _industrial
from manifestline import calculators_marine as _marine
from manifestline import calculators_marine_works as _marine_works
from manifestline import calculators_materials_trade as _materials
from manifestline import calculators_practice as _practice
from manifestline import calculators_secure_cargo as _secure_cargo
from manifestline import calculators_services as _services
from manifestline import calculators_specialist as _specialist
from manifestline import calculators_trade as _trade
from manifestline.calc_common import Calculator
from manifestline.calc_common import calc as _calc
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp, ratio_bp
from manifestline.validation import positive as _positive


def volumetric_grams(length_mm: int, width_mm: int, height_mm: int, divisor: int) -> int:
    """Volumetric mass: cm3 / divisor, expressed in grams (ceil)."""
    _positive("length_mm", length_mm)
    _positive("width_mm", width_mm)
    _positive("height_mm", height_mm)
    _positive("divisor", divisor)
    mm3 = length_mm * width_mm * height_mm
    # mm3 -> cm3 divides by 1000; kg = cm3/divisor; grams = kg*1000
    numerator = mm3
    denominator = divisor
    return -(-numerator // denominator)


def chargeable_grams(actual_grams: int, volumetric: int) -> int:
    return max(_positive("actual_grams", actual_grams), max(volumetric, 0))


def cbm_mm3(length_mm: int, width_mm: int, height_mm: int, pieces: int) -> int:
    _positive("pieces", pieces)
    return length_mm * width_mm * height_mm * pieces


def duty_cents(customs_value_cents: int, duty_bp: int) -> int:
    return apply_bp(customs_value_cents, duty_bp)


def vat_cents(taxable_cents: int, vat_bp: int) -> int:
    return apply_bp(taxable_cents, vat_bp)


def landed_cost_cents(freight: int, duty: int, vat: int, fees: int) -> int:
    return freight + duty + vat + fees


def insurance_premium_cents(declared_cents: int, rate_bp: int, minimum_cents: int) -> int:
    return max(apply_bp(declared_cents, rate_bp), minimum_cents)


def demurrage_cents(days_over: int, daily_cents: int, free_days: int) -> int:
    billable = max(days_over - free_days, 0)
    return billable * daily_cents


def detention_cents(days_over: int, daily_cents: int) -> int:
    return max(days_over, 0) * daily_cents


def margin_bp(revenue_cents: int, cost_cents: int) -> int | None:
    if revenue_cents <= 0:
        return None
    return ratio_bp(revenue_cents - cost_cents, revenue_cents)


def markup_cents(cost_cents: int, markup_bp: int) -> int:
    return cost_cents + apply_bp(cost_cents, markup_bp)


def discount_cents(amount_cents: int, discount_bp: int) -> int:
    if discount_bp > FULL_BP:
        raise refuse("bad_value", "discount cannot exceed 100%")
    return amount_cents - apply_bp(amount_cents, discount_bp)


def convert_cents(amount_cents: int, rate_bp: int) -> int:
    """Convert at a basis-point rate (10000 bp = 1.0)."""
    return apply_bp(amount_cents, rate_bp)


def teu_utilisation_bp(used_mm3: int, capacity_mm3: int) -> int | None:
    return ratio_bp(used_mm3, capacity_mm3)


def pallet_positions(floor_mm2: int, pallet_mm2: int) -> int:
    _positive("pallet_mm2", pallet_mm2)
    return floor_mm2 // pallet_mm2


def stowage_factor_mm3_per_gram(volume_mm3: int, grams: int) -> int | None:
    if grams <= 0:
        return None
    return volume_mm3 // grams


def late_fee_cents(principal_cents: int, days_late: int, annual_bp: int) -> int:
    if days_late <= 0:
        return 0
    return apply_bp(principal_cents, annual_bp) * days_late // 365


def split_cents(total_cents: int, parts: int) -> list[int]:
    """Split cents into parts summing exactly to the total."""
    _positive("parts", parts)
    base, remainder = divmod(total_cents, parts)
    return [base + (1 if index < remainder else 0) for index in range(parts)]


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "volumetric-grams",
            "Volumetric mass in grams",
            "length_mm width_mm height_mm divisor",
            volumetric_grams,
        ),
        _calc(
            "chargeable-grams",
            "Chargeable mass in grams",
            "actual_grams volumetric",
            chargeable_grams,
        ),
        _calc(
            "cbm-mm3",
            "Total volume in cubic millimetres",
            "length_mm width_mm height_mm pieces",
            cbm_mm3,
        ),
        _calc("duty", "Customs duty in cents", "customs_value_cents duty_bp", duty_cents),
        _calc("vat", "VAT in cents", "taxable_cents vat_bp", vat_cents),
        _calc("landed-cost", "Landed cost in cents", "freight duty vat fees", landed_cost_cents),
        _calc(
            "insurance-premium",
            "Cargo insurance premium in cents",
            "declared_cents rate_bp minimum_cents",
            insurance_premium_cents,
        ),
        _calc(
            "demurrage",
            "Demurrage in cents after free days",
            "days_over daily_cents free_days",
            demurrage_cents,
        ),
        _calc("detention", "Detention in cents", "days_over daily_cents", detention_cents),
        _calc("margin-bp", "Margin in basis points", "revenue_cents cost_cents", margin_bp),
        _calc("markup", "Cost plus markup in cents", "cost_cents markup_bp", markup_cents),
        _calc(
            "discount", "Amount after discount in cents", "amount_cents discount_bp", discount_cents
        ),
        _calc("convert", "Currency conversion at bp rate", "amount_cents rate_bp", convert_cents),
        _calc(
            "teu-utilisation-bp",
            "Container utilisation in bp",
            "used_mm3 capacity_mm3",
            teu_utilisation_bp,
        ),
        _calc(
            "pallet-positions", "Whole pallet positions", "floor_mm2 pallet_mm2", pallet_positions
        ),
        _calc(
            "stowage-factor", "Cubic mm per gram", "volume_mm3 grams", stowage_factor_mm3_per_gram
        ),
        _calc(
            "late-fee",
            "Late payment fee in cents",
            "principal_cents days_late annual_bp",
            late_fee_cents,
        ),
        _calc("split", "Split cents exactly", "total_cents parts", split_cents),
    )
}


def run(name: str, values: dict[str, int]) -> int | list[int] | None:
    try:
        calculator = REGISTRY[name]
    except KeyError:
        raise refuse("bad_value", f"unknown calculator: {name!r}") from None
    missing = [param for param in calculator.params if param not in values]
    extra = [key for key in values if key not in calculator.params]
    if missing:
        raise refuse("missing_field", f"missing parameters: {', '.join(missing)}")
    if extra:
        raise refuse("unknown_field", f"unknown parameters: {', '.join(extra)}")
    return calculator.func(*(values[param] for param in calculator.params))


REGISTRY.update(_freight.REGISTRY)


REGISTRY.update(
    {name: _calc(name, desc, params, func) for name, desc, params, func in _services.FUNCTIONS}
)
REGISTRY.update(_practice.REGISTRY)
REGISTRY.update(_trade.REGISTRY)
REGISTRY.update(_marine.REGISTRY)
REGISTRY.update(_allied.REGISTRY)
REGISTRY.update(_specialist.REGISTRY)
REGISTRY.update(_marine_works.REGISTRY)
REGISTRY.update(_consumer.REGISTRY)
REGISTRY.update(_materials.REGISTRY)
REGISTRY.update(_agri.REGISTRY)
REGISTRY.update(_minerals.REGISTRY)
REGISTRY.update(_commodities.REGISTRY)
REGISTRY.update(_commodities2.REGISTRY)
REGISTRY.update(_fruit.REGISTRY)
REGISTRY.update(_industrial.REGISTRY)
REGISTRY.update(_bulk_cargo.REGISTRY)
REGISTRY.update(_secure_cargo.REGISTRY)
