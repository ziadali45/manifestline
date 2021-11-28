"""Additional freight calculators: free time, landed cost, dunning."""

from __future__ import annotations

from manifestline import services_depth3
from manifestline.calculators import Calculator, _calc, _positive
from manifestline.errors import refuse
from manifestline.validation import apply_bp


def demurrage_cents(days_used: int, free_days: int, containers: int) -> int:
    _positive("containers", containers)
    per_box = services_depth3.free_time_charge(days_used, free_days)
    return per_box["charge_cents"] * containers


def landed_cost_cents(value_cents: int, duty_bp: int, freight_cents: int) -> int:
    if value_cents < 0 or freight_cents < 0:
        raise refuse("bad_value", "landed cost inputs cannot be negative")
    return value_cents + apply_bp(value_cents, duty_bp) + freight_cents


def late_interest_cents(outstanding_cents: int, annual_bp: int, days_overdue: int) -> int:
    """Simple late-payment interest, exact integer cents (365-day year)."""
    if outstanding_cents < 0 or days_overdue < 0:
        raise refuse("bad_value", "interest inputs cannot be negative")
    return (outstanding_cents * annual_bp * days_overdue) // (10_000 * 365)


def storage_cents(pallets: int, days: int, rate_cents_per_day: int) -> int:
    if pallets < 0 or days < 0 or rate_cents_per_day < 0:
        raise refuse("bad_value", "storage inputs cannot be negative")
    return pallets * days * rate_cents_per_day


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "demurrage-tiered",
            "Tiered demurrage beyond free time",
            "days_used free_days containers",
            demurrage_cents,
        ),
        _calc(
            "landed-cost-duty",
            "Value plus duty plus freight",
            "value_cents duty_bp freight_cents",
            landed_cost_cents,
        ),
        _calc(
            "late-interest",
            "Simple late-payment interest",
            "outstanding_cents annual_bp days_overdue",
            late_interest_cents,
        ),
        _calc(
            "storage",
            "Pallet storage by day",
            "pallets days rate_cents_per_day",
            storage_cents,
        ),
    )
}
