"""Lifecycle depth for the fruit areas (banana through berry).

Every child entity is created, fetched, listed and
moved once through the shared lifecycle helper, refuses an empty
payload, and refuses a jump that skips its declared route. Assays,
lots, cold-store receipts and packing orders additionally walk
their full routes with distinct field values per area.
"""

from __future__ import annotations

import pytest

from conftest import ACTOR, assert_lifecycle, assert_requires_fields, make, payload_for, refuses
from manifestline.engine import Engine
from manifestline.errors import DomainError

# Per-area child entities with a state unreachable directly from
# the initial state.
BANANA_ENTITIES = [
    ("banana_plantation_lot", "accepted"),
    ("banana_dehanding_batch", "clustered"),
    ("banana_ripeness_assay", "passed"),
    ("banana_fungicide_treatment", "dried"),
    ("banana_export_certificate", "verified"),
    ("banana_cold_store_receipt", "released"),
    ("banana_carton_packing_order", "despatched"),
]
CITRUS_ENTITIES = [
    ("citrus_grove_lot", "accepted"),
    ("citrus_degreening_batch", "polished"),
    ("citrus_brix_assay", "failed"),
    ("citrus_waxing_run", "buffed"),
    ("citrus_export_certificate", "verified"),
    ("citrus_cold_store_receipt", "chilled"),
    ("citrus_carton_packing_order", "sealed"),
]
AVOCADO_ENTITIES = [
    ("avocado_orchard_lot", "accepted"),
    ("avocado_brushing_batch", "sized"),
    ("avocado_dry_matter_assay", "passed"),
    ("avocado_ripening_run", "cooled"),
    ("avocado_export_certificate", "rejected"),
    ("avocado_cold_store_receipt", "released"),
    ("avocado_tray_packing_order", "despatched"),
]
MANGO_ENTITIES = [
    ("mango_orchard_lot", "accepted"),
    ("mango_desapping_batch", "drained"),
    ("mango_brix_assay", "passed"),
    ("mango_hot_water_treatment", "dried"),
    ("mango_export_certificate", "verified"),
    ("mango_cold_store_receipt", "chilled"),
    ("mango_carton_packing_order", "despatched"),
]
PINEAPPLE_ENTITIES = [
    ("pineapple_field_lot", "accepted"),
    ("pineapple_waxing_batch", "polished"),
    ("pineapple_brix_assay", "failed"),
    ("pineapple_crown_trimming_run", "graded"),
    ("pineapple_export_certificate", "verified"),
    ("pineapple_cold_store_receipt", "released"),
    ("pineapple_carton_packing_order", "sealed"),
]
GRAPE_ENTITIES = [
    ("grape_vineyard_lot", "accepted"),
    ("grape_trimming_batch", "clustered"),
    ("grape_brix_assay", "passed"),
    ("grape_sulphur_fumigation_run", "cooled"),
    ("grape_export_certificate", "rejected"),
    ("grape_cold_store_receipt", "chilled"),
    ("grape_carton_packing_order", "despatched"),
]
BERRY_ENTITIES = [
    ("berry_field_lot", "accepted"),
    ("berry_sorting_batch", "clustered"),
    ("berry_firmness_assay", "failed"),
    ("berry_precooling_run", "packed"),
    ("berry_export_certificate", "verified"),
    ("berry_cold_store_receipt", "released"),
    ("berry_punnet_packing_order", "sealed"),
]
ALL_ENTITIES = (
    BANANA_ENTITIES
    + CITRUS_ENTITIES
    + AVOCADO_ENTITIES
    + MANGO_ENTITIES
    + PINEAPPLE_ENTITIES
    + GRAPE_ENTITIES
    + BERRY_ENTITIES
)


@pytest.mark.parametrize("entity", [row[0] for row in ALL_ENTITIES])
def test_entity_lifecycle_and_required_fields(engine: Engine, entity: str) -> None:
    assert_lifecycle(engine, entity)
    assert_requires_fields(engine, entity)


@pytest.mark.parametrize(("entity", "illegal"), ALL_ENTITIES, ids=[row[0] for row in ALL_ENTITIES])
def test_entity_refuses_skipping_its_route(engine: Engine, entity: str, illegal: str) -> None:
    row = make(engine, entity)
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, row["id"], illegal)
    assert engine.get(ACTOR, entity, row["id"])["state"] == row["state"]


# (assay, measured state, code, sample count, testing cents):
# sampled -> measured -> failed -> retested -> passed.
ASSAY_WALKS = [
    ("banana_ripeness_assay", "measured", "BAN-AS-11", 48, 12_400),
    ("citrus_brix_assay", "juiced", "CIT-AS-12", 60, 9_850),
    ("avocado_dry_matter_assay", "sliced", "AVO-AS-13", 36, 15_275),
    ("mango_brix_assay", "pulped", "MGO-AS-14", 42, 11_600),
    ("pineapple_brix_assay", "cored", "PIN-AS-15", 54, 10_430),
    ("grape_brix_assay", "crushed", "GRP-AS-16", 66, 13_915),
    ("berry_firmness_assay", "pressed", "BER-AS-17", 120, 8_260),
]


def _count_field(entity: str) -> str:
    if entity.startswith("avocado_"):
        return "tray_count"
    return "punnet_count" if entity.startswith("berry_") else "carton_count"


@pytest.mark.parametrize("case", ASSAY_WALKS, ids=[row[0] for row in ASSAY_WALKS])
def test_assay_retest_route(engine: Engine, case) -> None:
    entity, measured, code, samples, cents = case
    row = make(engine, entity, code=code, sample_count=samples, testing_cents=cents)
    assert (row["code"], row["sample_count"], row["testing_cents"]) == (code, samples, cents)
    for state in (measured, "failed", "retested", "passed"):
        row = engine.transition(ACTOR, entity, row["id"], state)
        assert row["state"] == state
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, row["id"], "failed")


# (lot, count, fruit cents, code): received -> graded -> accepted -> rejected.
LOT_WALKS = [
    ("banana_plantation_lot", 412, 905_120, "BAN-LT-21"),
    ("citrus_grove_lot", 368, 640_880, "CIT-LT-22"),
    ("avocado_orchard_lot", 294, 1_058_400, "AVO-LT-23"),
    ("mango_orchard_lot", 257, 874_650, "MGO-LT-24"),
    ("pineapple_field_lot", 431, 689_600, "PIN-LT-25"),
    ("grape_vineyard_lot", 319, 1_020_800, "GRP-LT-26"),
    ("berry_field_lot", 1_864, 447_360, "BER-LT-27"),
]


@pytest.mark.parametrize("case", LOT_WALKS, ids=[row[0] for row in LOT_WALKS])
def test_lot_accept_then_reject_route(engine: Engine, case) -> None:
    entity, count, cents, code = case
    field = _count_field(entity)
    row = make(engine, entity, code=code, fruit_cents=cents, **{field: count})
    assert (row[field], row["fruit_cents"], row["code"]) == (count, cents, code)
    for state in ("graded", "accepted", "rejected"):
        row = engine.transition(ACTOR, entity, row["id"], state)
        assert row["state"] == state


# (receipt, count, chilling cents, code):
# expected -> received -> damaged -> chilled -> released.
RECEIPT_WALKS = [
    ("banana_cold_store_receipt", 388, 54_320, "BAN-CS-31"),
    ("citrus_cold_store_receipt", 342, 47_880, "CIT-CS-32"),
    ("avocado_cold_store_receipt", 276, 63_480, "AVO-CS-33"),
    ("mango_cold_store_receipt", 239, 41_615, "MGO-CS-34"),
    ("pineapple_cold_store_receipt", 405, 52_650, "PIN-CS-35"),
    ("grape_cold_store_receipt", 301, 57_190, "GRP-CS-36"),
    ("berry_cold_store_receipt", 1_742, 69_680, "BER-CS-37"),
]


@pytest.mark.parametrize("case", RECEIPT_WALKS, ids=[row[0] for row in RECEIPT_WALKS])
def test_cold_store_damage_recovery_route(engine: Engine, case) -> None:
    entity, count, cents, code = case
    field = _count_field(entity)
    row = make(engine, entity, code=code, chilling_cents=cents, **{field: count})
    assert (row[field], row["chilling_cents"], row["code"]) == (count, cents, code)
    for state in ("received", "damaged", "chilled", "released"):
        row = engine.transition(ACTOR, entity, row["id"], state)
        assert row["state"] == state
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, row["id"], "received")


# (packing order, count, packed grams, packing cents, code):
# requested -> lined -> filled -> sealed -> despatched, no skipping.
PACKING_WALKS = [
    ("banana_carton_packing_order", 264, 4_752_000, 110_880, "BAN-PK-41"),
    ("citrus_carton_packing_order", 228, 1_824_000, 82_080, "CIT-PK-42"),
    ("avocado_tray_packing_order", 196, 784_000, 66_640, "AVO-PK-43"),
    ("mango_carton_packing_order", 171, 1_026_000, 53_010, "MGO-PK-44"),
    ("pineapple_carton_packing_order", 247, 2_964_000, 76_570, "PIN-PK-45"),
    ("grape_carton_packing_order", 213, 1_810_500, 71_355, "GRP-PK-46"),
    ("berry_punnet_packing_order", 1_536, 614_400, 73_728, "BER-PK-47"),
]


@pytest.mark.parametrize("case", PACKING_WALKS, ids=[row[0] for row in PACKING_WALKS])
def test_packing_order_route_and_duplicate_code(engine: Engine, case) -> None:
    entity, count, grams, cents, code = case
    field = _count_field(entity)
    grams_field = "packed_berry_grams" if entity.startswith("berry_") else "packed_fruit_grams"
    row = make(engine, entity, code=code, packing_cents=cents, **{field: count, grams_field: grams})
    assert (row[field], row[grams_field], row["packing_cents"]) == (count, grams, cents)
    engine.transition(ACTOR, entity, row["id"], "lined")
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, row["id"], "despatched")
    for state in ("filled", "sealed", "despatched"):
        row = engine.transition(ACTOR, entity, row["id"], state)
        assert row["state"] == state
    with refuses("unique_violation"):
        make(engine, entity, code=code)


# Dropping one named required field refuses with that field named.
MISSING_FIELDS = [
    ("banana_fungicide_treatment", "treatment_kind"),
    ("citrus_waxing_run", "wax_kind"),
    ("avocado_ripening_run", "conditioning_kind"),
    ("avocado_export_certificate", "certificate_kind"),
    ("mango_hot_water_treatment", "treatment_kind"),
    ("mango_orchard_lot", "orchard_name"),
    ("pineapple_crown_trimming_run", "trim_kind"),
    ("pineapple_field_lot", "field_name"),
    ("grape_sulphur_fumigation_run", "fumigation_kind"),
    ("grape_vineyard_lot", "vineyard_name"),
    ("berry_precooling_run", "cooling_kind"),
]


@pytest.mark.parametrize(
    ("entity", "field"), MISSING_FIELDS, ids=[row[0] for row in MISSING_FIELDS]
)
def test_missing_named_required_field(engine: Engine, entity: str, field: str) -> None:
    payload = payload_for(engine, entity)
    del payload[field]
    with pytest.raises(DomainError) as caught:
        engine.create(ACTOR, entity, payload)
    assert caught.value.code == "missing_field"
    assert caught.value.message == f"{entity}.{field} is required"
