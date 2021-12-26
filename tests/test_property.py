"""Seeded property checks over money, splits and screening."""

import random
from datetime import date

from conftest import ACTOR
from manifestline import calculators, services
from manifestline.engine import Engine
from manifestline.validation import format_cents, parse_cents


def test_cents_round_trip_property() -> None:
    rng = random.Random(20261227)
    for _ in range(500):
        cents = rng.randint(-10_000_000, 10_000_000)
        assert parse_cents(format_cents(cents)) == cents


def test_split_always_sums_exactly() -> None:
    rng = random.Random(7)
    for _ in range(200):
        total = rng.randint(0, 1_000_000)
        parts = rng.randint(1, 24)
        split = calculators.split_cents(total, parts)
        assert sum(split) == total
        assert max(split) - min(split) <= 1


def test_chargeable_is_max_property() -> None:
    rng = random.Random(11)
    for _ in range(200):
        actual = rng.randint(1, 10_000_000)
        volumetric = rng.randint(0, 10_000_000)
        assert calculators.chargeable_grams(actual, volumetric) == max(actual, volumetric)


def test_screening_never_hits_unlisted(engine: Engine) -> None:
    rng = random.Random(3)
    for index in range(20):
        name = f"Party {rng.randint(0, 10**6)} {index}"
        result = services.screen_party(engine, ACTOR, name, today=date(2026, 12, 27))
        assert result["state"] == "clear"
