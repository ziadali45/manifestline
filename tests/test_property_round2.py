"""Seeded property tests over round-two calculators and aggregates."""

import random

import pytest

from conftest import ACTOR, make
from manifestline import calculators
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_survey_fee_split_always_sums_exactly() -> None:
    rng = random.Random(20271227)
    for _ in range(200):
        fee = rng.randrange(0, 1_000_000)
        parties = rng.randrange(1, 12)
        parts = calculators.run("survey-fee-split", {"fee_cents": fee, "parties": parties})
        assert isinstance(parts, list)
        assert sum(parts) == fee
        assert max(parts) - min(parts) <= 1


def test_air_chargeable_never_below_actual() -> None:
    rng = random.Random(42)
    for _ in range(200):
        actual = rng.randrange(1, 500_000)
        result = calculators.run(
            "air-chargeable-grams",
            {
                "actual_grams": actual,
                "length_mm": rng.randrange(1, 3000),
                "width_mm": rng.randrange(1, 3000),
                "height_mm": rng.randrange(1, 3000),
            },
        )
        assert isinstance(result, int)
        assert result >= actual


def test_credit_exposure_monotone_in_committed() -> None:
    previous = -1
    for committed in range(0, 2_000_001, 100_000):
        result = calculators.run(
            "credit-exposure",
            {
                "outstanding_cents": 500_000,
                "committed_cents": committed,
                "limit_cents": 1_000_000,
            },
        )
        assert isinstance(result, int)
        assert result >= previous
        previous = result


def test_group_totals_match_python_sum(engine: Engine) -> None:
    rng = random.Random(7)
    expected: dict[str, int] = {}
    for index in range(30):
        reason = rng.choice(["overdue_balance", "dispute", "limit_exceeded"])
        held = rng.randrange(0, 100_000)
        make(
            engine,
            "credit_hold",
            reference=f"CH-P{index}",
            reason=reason,
            held_cents=held,
        )
        expected[reason] = expected.get(reason, 0) + held
    totals = engine.group_totals(ACTOR, "credit_hold", "reason", "held_cents")
    assert totals == expected


def test_ratio_calculators_bounded() -> None:
    rng = random.Random(99)
    for _ in range(100):
        whole = rng.randrange(1, 1_000_000)
        part = rng.randrange(0, whole + 1)
        result = calculators.run("hedge-cover-bp", {"hedged_cents": part, "exposure_cents": whole})
        assert isinstance(result, int)
        assert 0 <= result <= 10_000


def test_negative_calculator_inputs_refused() -> None:
    for name, values in [
        ("reefer-energy", {"kwh": -1, "rate_cents_per_kwh": 1, "days": 1}),
        ("packaging-cost", {"units": 0, "material_cents": 1, "labour_cents": 1}),
        ("fumigant-dose-grams", {"volume_mm3": 0, "dose_grams_per_cbm": 1}),
        ("reposition-cost", {"distance_km": -1, "rate_cents_per_km": 1, "units": 1}),
    ]:
        with pytest.raises(DomainError):
            calculators.run(name, values)
