"""Position depth for the fruit services (banana through berry).

Two seeded consignments per area vary the assay pass mix, which lot,
cold-store and packing states count, and the despatched share of the
declared count. Head fields come from the shared fruit rows with
reference, kind, pack and declared count overridden per case. Child
entity names and count/grams fields are read from the catalogue, so
the tables below carry only each case's distinct values. Expected
tails are, in order: accepted count, accepted lot cents, despatched
count, despatched packed grams, despatched share bp, chilled count
(chilled plus released receipts), assay pass bp, failed assays; the
asserted dict is built with the area's exact key names.
"""

from __future__ import annotations

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import ACTOR, child_walker, refuses
from manifestline import catalog, services_fruit
from manifestline.engine import Engine

# (consignment, reference, kind, pack, declared count)
HEADS = [
    ("banana_consignment", "BAN-P480", "plantain", "crate", 480),
    ("banana_consignment", "BAN-P333", "red_banana", "bag_liner", 333),
    ("citrus_consignment", "CIT-P640", "valencia", "bin", 640),
    ("citrus_consignment", "CIT-P097", "lemon", "mesh_bag", 97),
    ("avocado_consignment", "AVO-P512", "fuerte", "crate", 512),
    ("avocado_consignment", "AVO-P129", "reed", "bag_liner", 129),
    ("mango_consignment", "MGO-P275", "kent", "foam_net", 275),
    ("mango_consignment", "MGO-P1000", "keitt", "crate", 1000),
    ("pineapple_consignment", "PIN-P720", "smooth_cayenne", "bulk_bin", 720),
    ("pineapple_consignment", "PIN-P041", "queen", "tray_pack", 41),
    ("grape_consignment", "GRP-P389", "crimson", "clamshell", 389),
    ("grape_consignment", "GRP-P058", "flame", "bag_liner", 58),
    ("berry_consignment", "BER-P2400", "blueberry", "punnet", 2400),
    ("berry_consignment", "BER-P777", "raspberry", "tray_pack", 777),
]

# Assay states walked to, per reference.
ASSAYS = {
    "BAN-P480": ("passed", "passed", "passed", "failed"),
    "BAN-P333": ("failed", "failed"),
    "CIT-P640": ("passed", "failed", "failed", "passed", "passed"),
    "CIT-P097": ("sampled", "retested"),
    "AVO-P512": ("passed",) * 5 + ("failed",),
    "AVO-P129": ("failed", "passed"),
    "MGO-P275": ("passed", "failed", "failed"),
    "MGO-P1000": (),
    "PIN-P720": ("passed",) * 7 + ("failed",) * 2,
    "PIN-P041": ("failed",) * 3,
    "GRP-P389": ("passed",) * 4 + ("failed",) * 3,
    "GRP-P058": ("sampled",) * 3,
    "BER-P2400": ("passed",) * 9 + ("failed",),
    "BER-P777": ("passed",) + ("failed",) * 4,
}

# Lots as (state, count, fruit cents) per reference.
LOTS = {
    "BAN-P480": (("accepted", 210, 987_654), ("accepted", 90, 123_456), ("graded", 500, 999_999)),
    "BAN-P333": (("rejected", 333, 111_222),),
    "CIT-P640": (("accepted", 401, 765_432), ("received", 239, 88_888)),
    "CIT-P097": (("graded", 50, 40_000), ("received", 47, 31_000)),
    "AVO-P512": (("accepted", 300, 1_500_000), ("accepted", 212, 1_060_000)),
    "AVO-P129": (("accepted", 200, 777_000), ("rejected", 29, 9_999)),
    "MGO-P275": (("accepted", 140, 672_000), ("graded", 135, 500_000)),
    "MGO-P1000": (),
    "PIN-P720": (("accepted", 555, 1_110_000), ("rejected", 165, 123_000)),
    "PIN-P041": (("accepted", 41, 82_000),),
    "GRP-P389": (("accepted", 201, 904_500), ("graded", 188, 700_000)),
    "GRP-P058": (("rejected", 58, 44_444),),
    "BER-P2400": (("accepted", 1800, 432_000), ("accepted", 300, 72_000), ("graded", 300, 60_000)),
    "BER-P777": (("accepted", 500, 135_000), ("rejected", 277, 55_500)),
}

# Cold-store receipts as (state, count) per reference.
RECEIPTS = {
    "BAN-P480": (("chilled", 130), ("released", 70), ("expected", 999)),
    "BAN-P333": (("damaged", 200), ("received", 133)),
    "CIT-P640": (("released", 222), ("expected", 418)),
    "CIT-P097": (("chilled", 97),),
    "AVO-P512": (("chilled", 256), ("released", 128), ("damaged", 64)),
    "AVO-P129": (("released", 129),),
    "MGO-P275": (("chilled", 88), ("released", 44), ("expected", 500)),
    "MGO-P1000": (),
    "PIN-P720": (("chilled", 360), ("released", 180), ("damaged", 90)),
    "PIN-P041": (("chilled", 20), ("released", 21)),
    "GRP-P389": (("released", 301), ("received", 88)),
    "GRP-P058": (("expected", 58),),
    "BER-P2400": (("chilled", 1500), ("released", 600), ("expected", 300)),
    "BER-P777": (("chilled", 333), ("damaged", 111)),
}

# Packing orders as (state, count, packed grams) per reference.
PACKINGS = {
    "BAN-P480": (
        ("despatched", 120, 2_160_000),
        ("despatched", 60, 1_080_000),
        ("sealed", 999, 9_999),
    ),
    "BAN-P333": (("requested", 333, 5_994_000), ("lined", 111, 1_998_000)),
    "CIT-P640": (("despatched", 481, 3_848_000), ("filled", 159, 1_272_000)),
    "CIT-P097": (("despatched", 97, 776_000),),
    "AVO-P512": (("despatched", 384, 1_536_000), ("sealed", 128, 512_000)),
    "AVO-P129": (("despatched", 150, 600_000),),
    "MGO-P275": (("despatched", 110, 660_000), ("sealed", 165, 990_000)),
    "MGO-P1000": (),
    "PIN-P720": (("despatched", 541, 6_492_000), ("lined", 179, 2_148_000)),
    "PIN-P041": (("despatched", 13, 156_000), ("cancelled", 28, 336_000)),
    "GRP-P389": (("despatched", 233, 1_980_500), ("filled", 156, 1_326_000)),
    "GRP-P058": (("despatched", 29, 246_500), ("requested", 29, 246_500)),
    "BER-P2400": (("despatched", 1920, 768_000), ("sealed", 480, 192_000)),
    "BER-P777": (("despatched", 259, 103_600), ("lined", 518, 207_200)),
}

# Exact expected tails, in the order named in the module docstring.
EXPECTED = {
    "BAN-P480": (300, 1_111_110, 180, 3_240_000, 3750, 200, 7500, 1),
    "BAN-P333": (0, 0, 0, 0, 0, 0, 0, 2),
    "CIT-P640": (401, 765_432, 481, 3_848_000, 7516, 222, 6000, 2),
    "CIT-P097": (0, 0, 97, 776_000, 10_000, 97, None, 0),
    "AVO-P512": (512, 2_560_000, 384, 1_536_000, 7500, 384, 8333, 1),
    "AVO-P129": (200, 777_000, 150, 600_000, 11_628, 129, 5000, 1),
    "MGO-P275": (140, 672_000, 110, 660_000, 4000, 132, 3333, 2),
    "MGO-P1000": (0, 0, 0, 0, 0, 0, None, 0),
    "PIN-P720": (555, 1_110_000, 541, 6_492_000, 7514, 540, 7778, 2),
    "PIN-P041": (41, 82_000, 13, 156_000, 3171, 41, 0, 3),
    "GRP-P389": (201, 904_500, 233, 1_980_500, 5990, 301, 5714, 3),
    "GRP-P058": (0, 0, 29, 246_500, 5000, 0, None, 0),
    "BER-P2400": (2100, 504_000, 1920, 768_000, 8000, 2100, 9000, 1),
    "BER-P777": (500, 135_000, 259, 103_600, 3333, 333, 2000, 4),
}


def _child(parent: str, suffix: str) -> str:
    area = parent.removesuffix("_consignment")
    return next(
        entity.name
        for entity in catalog.ENTITIES
        if entity.name.startswith(f"{area}_") and entity.name.endswith(suffix)
    )


def _fields(parent: str) -> tuple[str, str, str]:
    """Kind, count and packed-grams field names for one consignment."""
    row = FRUIT_ROWS[parent]
    kind = next(name for name in row if name.endswith("_kind") and name != "pack_kind")
    count = next(name for name in row if name.endswith("_count"))
    packing = catalog.entity(_child(parent, "_packing_order"))
    grams = next(field.name for field in packing.fields if field.name.endswith("_grams"))
    return kind, count, grams


def _expected(head, tail) -> dict:
    parent, reference, kind, pack, declared = head
    kind_field, count_field, grams_field = _fields(parent)
    unit = count_field.removesuffix("_count") + "s"
    keys = (
        "reference",
        kind_field,
        "pack_kind",
        count_field,
        f"accepted_{unit}",
        "accepted_lot_cents",
        f"despatched_{unit}",
        f"despatched_{grams_field}",
        f"despatched_{unit}_bp",
        f"chilled_{unit}",
        "test_pass_bp",
        "failed_tests",
    )
    return dict(zip(keys, (reference, kind, pack, declared, *tail), strict=True))


def _position(engine: Engine, parent: str, parent_id: str) -> dict:
    return getattr(services_fruit, f"{parent}_position")(engine, ACTOR, parent_id)


@pytest.mark.parametrize("head", HEADS, ids=[row[1] for row in HEADS])
def test_position_exact_dict(engine: Engine, seed, head) -> None:
    parent, reference, kind, pack, declared = head
    kind_field, count_field, grams_field = _fields(parent)
    row = dict(FRUIT_ROWS[parent])
    row.update(reference=reference, pack_kind=pack, **{kind_field: kind, count_field: declared})
    parent_id = seed(parent, **row)["id"]
    walk = child_walker(engine, seed, parent, parent_id)
    for state in ASSAYS[reference]:
        walk(_child(parent, "_assay"), state)
    for state, count, cents in LOTS[reference]:
        walk(_child(parent, "_lot"), state, **{count_field: count, "fruit_cents": cents})
    for state, count in RECEIPTS[reference]:
        walk(_child(parent, "_cold_store_receipt"), state, **{count_field: count})
    for state, count, grams in PACKINGS[reference]:
        walk(_child(parent, "_packing_order"), state, **{count_field: count, grams_field: grams})
    assert _position(engine, parent, parent_id) == _expected(head, EXPECTED[reference])


@pytest.mark.parametrize("parent", sorted(FRUIT_ROWS))
def test_position_unknown_consignment_refuses(engine: Engine, parent: str) -> None:
    with refuses("not_found"):
        _position(engine, parent, f"{parent}-999999")


def test_position_zero_declared_share_is_unknown(engine: Engine, seed) -> None:
    row = {**FRUIT_ROWS["citrus_consignment"], "reference": "CIT-P000", "carton_count": 0}
    parent_id = seed("citrus_consignment", **row)["id"]
    walk = child_walker(engine, seed, "citrus_consignment", parent_id)
    walk("citrus_carton_packing_order", "despatched", carton_count=5, packed_fruit_grams=40_000)
    head = ("citrus_consignment", "CIT-P000", "navel_orange", "carton", 0)
    assert _position(engine, "citrus_consignment", parent_id) == _expected(
        head, (0, 0, 5, 40_000, None, 0, None, 0)
    )
