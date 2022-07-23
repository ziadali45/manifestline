"""Seeded property checks over free time, interest and landed cost."""

from __future__ import annotations

import random

from manifestline import calculators_services, services_operations
from manifestline.validation import apply_bp, ratio_bp


def test_demurrage_monotonic_in_days() -> None:
    rng = random.Random(41)
    for _ in range(200):
        free = rng.randint(0, 14)
        days = rng.randint(0, 60)
        charge = services_operations.free_time_charge(days, free)["charge_cents"]
        later = services_operations.free_time_charge(days + 1, free)["charge_cents"]
        assert later >= charge
        if days < free:
            assert charge == 0


def test_demurrage_scales_with_containers() -> None:
    rng = random.Random(43)
    for _ in range(100):
        days = rng.randint(0, 40)
        free = rng.randint(0, 10)
        boxes = rng.randint(1, 12)
        single = calculators_services.demurrage_cents(days, free, 1)
        assert calculators_services.demurrage_cents(days, free, boxes) == single * boxes


def test_landed_cost_at_least_value_plus_freight() -> None:
    rng = random.Random(47)
    for _ in range(200):
        value = rng.randint(0, 5_000_000)
        duty_bp = rng.randint(0, 3_000)
        freight = rng.randint(0, 500_000)
        landed = calculators_services.landed_cost_cents(value, duty_bp, freight)
        assert landed == value + apply_bp(value, duty_bp) + freight
        assert landed >= value + freight


def test_late_interest_monotonic_and_zero_at_zero() -> None:
    rng = random.Random(53)
    for _ in range(200):
        outstanding = rng.randint(0, 2_000_000)
        annual_bp = rng.randint(0, 2_000)
        days = rng.randint(0, 365)
        interest = calculators_services.late_interest_cents(outstanding, annual_bp, days)
        assert interest >= 0
        assert calculators_services.late_interest_cents(outstanding, annual_bp, 0) == 0
        later = calculators_services.late_interest_cents(outstanding, annual_bp, days + 30)
        assert later >= interest


def test_ratio_bp_bounds() -> None:
    rng = random.Random(59)
    for _ in range(200):
        whole = rng.randint(1, 1_000_000)
        part = rng.randint(0, whole)
        ratio = ratio_bp(part, whole)
        assert ratio is not None
        assert 0 <= ratio <= 10_000
    assert ratio_bp(5, 0) is None


def test_storage_linear() -> None:
    rng = random.Random(61)
    for _ in range(100):
        pallets = rng.randint(0, 100)
        days = rng.randint(0, 90)
        rate = rng.randint(0, 1_000)
        assert calculators_services.storage_cents(pallets, days, rate) == pallets * days * rate
