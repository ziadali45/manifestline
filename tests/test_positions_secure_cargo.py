"""Cross-record position depth for the secure cargo consignments.

Variants cover empty, assay-only, lot-and-warehouse, over-despatched
and rich consignments; non-counted states and a second parent's
children must never leak into a position. Expected values are exact.
"""

import pytest

from commodity_rows import SECURE_CARGO_ROWS
from conftest import ACTOR, refuses
from manifestline import services_secure_cargo as services
from manifestline.engine import Engine

# area: parent, service, assay, lot, lot state, lot cents field,
# receipt, packing order, count field, excluded lot/receipt/packing states.
AREAS = {
    "vaccine": "vaccine_consignment|vaccine_consignment_position|vaccine_potency_assay|"
    "vaccine_batch_lot|released|batch_cents|vaccine_depot_receipt|"
    "vaccine_shipper_packing_order|shipper_count|quarantined,damaged,sealed",
    "blood": "blood_product_consignment|blood_product_consignment_position|"
    "blood_product_compatibility_assay|blood_product_donation_lot|cleared|"
    "collection_cents|blood_product_blood_bank_receipt|"
    "blood_product_cooler_packing_order|cooler_count|screened,quarantined,sealed",
    "organ": "organ_transport_consignment|organ_transport_consignment_position|"
    "organ_transport_viability_assay|organ_transport_donor_referral_lot|accepted|"
    "referral_cents|organ_transport_theatre_receipt|"
    "organ_transport_case_packing_order|case_count|assessed,compromised,sealed",
    "currency": "currency_shipment_consignment|currency_shipment_consignment_position|"
    "currency_shipment_authenticity_assay|currency_shipment_vault_lot|verified|"
    "counting_cents|currency_shipment_vault_receipt|"
    "currency_shipment_cassette_packing_order|cassette_count|counted,breached,sealed",
    "bullion": "bullion_consignment|bullion_consignment_position|bullion_fineness_assay|"
    "bullion_refinery_lot|accepted|refining_cents|bullion_vault_receipt|"
    "bullion_crate_packing_order|crate_count|weighed,damaged,sealed",
    "gemstone": "gemstone_consignment|gemstone_consignment_position|gemstone_grading_assay|"
    "gemstone_mine_lot|accepted|sorting_cents|gemstone_gem_vault_receipt|"
    "gemstone_parcel_packing_order|parcel_count|sorted,damaged,sealed",
    "watch": "watch_jewellery_consignment|watch_jewellery_consignment_position|"
    "watch_jewellery_authenticity_assay|watch_jewellery_atelier_lot|accepted|"
    "inspection_cents|watch_jewellery_boutique_receipt|"
    "watch_jewellery_box_packing_order|box_count|inspected,damaged,sealed",
}

# area, reference, consigned count, seed numbers, expected tail values.
# Seed numbers: passed, failed, retested, sampled assays; two counted
# lots (count, cents) and an excluded lot; stored, released and
# excluded receipts; two despatched orders (count, grams), an
# excluded order, and whether a second parent is seeded alongside.
# Expected tail: counted lot units and cents, despatched units,
# packed grams and share, stored units, test pass share, failures.
POSITION_ROWS = [
    "vaccine|POS-VACC-0|40|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "vaccine|POS-VACC-1|42|2,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,6667,1",
    "vaccine|POS-VACC-2|44|0,0,0,0,5,11003,3,7001,91,4,2,83,0,0,0,0,0,0|8,18004,0,0,0,6,None,0",
    "vaccine|POS-VACC-3|46|0,0,0,0,0,0,0,0,0,0,0,0,31,31007,17,17011,97,0|"
    "0,0,48,48018,10435,0,None,0",
    "vaccine|POS-VACC-4|48|3,2,1,1,6,21001,4,9001,71,5,3,67,9,19013,5,11027,59,1|"
    "10,30002,14,30040,2917,8,6000,2",
    "blood|POS-BLOO-0|36|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "blood|POS-BLOO-1|38|3,2,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,6000,2",
    "blood|POS-BLOO-2|40|0,0,0,0,8,18922,4,21730,92,5,3,84,0,0,0,0,0,0|12,40652,0,0,0,8,None,0",
    "blood|POS-BLOO-3|42|0,0,0,0,0,0,0,0,0,0,0,0,34,39198,18,21110,98,0|"
    "0,0,52,60308,12381,0,None,0",
    "blood|POS-BLOO-4|44|4,1,1,1,9,36482,5,15152,72,6,4,68,12,26344,6,14598,60,1|"
    "14,51634,18,40942,4091,10,8000,1",
    "organ|POS-ORGA-0|24|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "organ|POS-ORGA-1|26|4,3,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,5714,3",
    "organ|POS-ORGA-2|28|0,0,0,0,11,26841,5,36459,93,6,4,85,0,0,0,0,0,0|16,63300,0,0,0,10,None,0",
    "organ|POS-ORGA-3|30|0,0,0,0,0,0,0,0,0,0,0,0,37,47389,19,25209,99,0|"
    "0,0,56,72598,18667,0,None,0",
    "organ|POS-ORGA-4|32|5,2,1,1,12,51963,6,21303,73,7,5,69,15,33675,7,18169,61,1|"
    "18,73266,22,51844,6875,12,7143,2",
    "currency|POS-CURR-0|60|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "currency|POS-CURR-1|62|5,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,8333,1",
    "currency|POS-CURR-2|64|0,0,0,0,14,34760,6,51188,94,7,5,86,0,0,0,0,0,0|"
    "20,85948,0,0,0,12,None,0",
    "currency|POS-CURR-3|66|0,0,0,0,0,0,0,0,0,0,0,0,40,55580,20,29308,100,0|"
    "0,0,60,84888,9091,0,None,0",
    "currency|POS-CURR-4|68|6,1,1,1,15,67444,7,27454,74,8,3,70,18,41006,8,21740,62,1|"
    "22,94898,26,62746,3824,11,8571,1",
    "bullion|POS-BULL-0|48|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "bullion|POS-BULL-1|50|6,2,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,7500,2",
    "bullion|POS-BULL-2|52|0,0,0,0,17,42679,7,65917,95,8,2,87,0,0,0,0,0,0|"
    "24,108596,0,0,0,10,None,0",
    "bullion|POS-BULL-3|54|0,0,0,0,0,0,0,0,0,0,0,0,43,63771,21,33407,101,0|"
    "0,0,64,97178,11852,0,None,0",
    "bullion|POS-BULL-4|56|3,2,1,1,18,82925,8,33605,75,9,4,71,21,48337,9,25311,63,1|"
    "26,116530,30,73648,5357,13,6000,2",
    "gemstone|POS-GEMS-0|56|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "gemstone|POS-GEMS-1|58|7,3,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,7000,3",
    "gemstone|POS-GEMS-2|60|0,0,0,0,20,50598,8,80646,96,9,3,88,0,0,0,0,0,0|"
    "28,131244,0,0,0,12,None,0",
    "gemstone|POS-GEMS-3|62|0,0,0,0,0,0,0,0,0,0,0,0,46,71962,22,37506,102,0|"
    "0,0,68,109468,10968,0,None,0",
    "gemstone|POS-GEMS-4|64|4,1,1,1,21,98406,9,39756,76,10,5,72,24,55668,10,28882,64,1|"
    "30,138162,34,84550,5313,15,8000,1",
    "watch|POS-WATC-0|44|0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,None,0",
    "watch|POS-WATC-1|46|8,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0|0,0,0,0,0,0,8889,1",
    "watch|POS-WATC-2|48|0,0,0,0,23,58517,9,95375,97,10,4,89,0,0,0,0,0,0|32,153892,0,0,0,14,None,0",
    "watch|POS-WATC-3|50|0,0,0,0,0,0,0,0,0,0,0,0,49,80153,23,41605,103,0|"
    "0,0,72,121758,14400,0,None,0",
    "watch|POS-WATC-4|52|5,2,1,1,24,113887,10,45907,77,11,3,73,27,62999,11,32453,65,1|"
    "34,159794,38,95452,7308,14,7143,2",
]


def _expected_keys(consignment: dict, count_field: str, lot_state: str) -> tuple:
    kind = next(name for name in consignment if name.endswith("_kind") and name != "pack_kind")
    unit = "boxes" if count_field == "box_count" else count_field[:-6] + "s"
    return (
        "reference",
        kind,
        "pack_kind",
        count_field,
        f"{lot_state}_{unit}",
        f"{lot_state}_lot_cents",
        f"despatched_{unit}",
        "despatched_packed_grams",
        f"despatched_{unit}_bp",
        f"stored_{unit}",
        "test_pass_bp",
        "failed_tests",
    )


def _area(key: str) -> tuple:
    parts = AREAS[key].split("|")
    return (*parts[:9], tuple(parts[9].split(",")))


@pytest.mark.parametrize(
    "row", POSITION_ROWS, ids=["-".join(r.split("|")[:2]) for r in POSITION_ROWS]
)
def test_position_variants(engine: Engine, seed, walker, row: str) -> None:
    key, reference, parent_count, numbers, expected = row.split("|")
    parent_count = int(parent_count)
    expected = tuple(None if v == "None" else int(v) for v in expected.split(","))
    (
        parent,
        service_name,
        assay,
        lot,
        lot_state,
        lot_cents,
        receipt,
        packing,
        count_field,
        excluded,
    ) = _area(key)
    service = getattr(services, service_name)
    keys = _expected_keys(SECURE_CARGO_ROWS[parent], count_field, lot_state)
    consignment = dict(SECURE_CARGO_ROWS[parent], reference=reference)
    consignment[count_field] = parent_count
    created = seed(parent, **consignment)
    walk = walker(parent, created["id"])
    (
        passed,
        failed,
        retested,
        sampled,
        lot1,
        lot1_cents,
        lot2,
        lot2_cents,
        lot_excl,
        stored,
        released,
        receipt_excl,
        packed1,
        packed1_grams,
        packed2,
        packed2_grams,
        packed_excl,
        other,
    ) = map(int, numbers.split(","))
    for state, count in (
        ("passed", passed),
        ("failed", failed),
        ("retested", retested),
        ("sampled", sampled),
    ):
        for _ in range(count):
            walk(assay, state)
    lots = (
        (lot_state, lot1, lot1_cents),
        (lot_state, lot2, lot2_cents),
        (excluded[0], lot_excl, 999983),
    )
    for state, count, cents in lots:
        if count:
            walk(lot, state, **{count_field: count, lot_cents: cents})
    receipts = (("stored", stored), ("released", released), (excluded[1], receipt_excl))
    for state, count in receipts:
        if count:
            walk(receipt, state, **{count_field: count})
    orders = (
        ("despatched", packed1, packed1_grams),
        ("despatched", packed2, packed2_grams),
        (excluded[2], packed_excl, 888887),
    )
    for state, count, grams in orders:
        if count:
            walk(packing, state, **{count_field: count, "packed_grams": grams})
    if other:
        sibling = seed(parent, **dict(consignment, reference=reference + "-OTHER"))
        sibling_walk = walker(parent, sibling["id"])
        sibling_walk(assay, "failed")
        sibling_walk(lot, lot_state, **{count_field: 777, lot_cents: 777777})
        sibling_walk(receipt, "stored", **{count_field: 666})
        sibling_walk(packing, "despatched", **{count_field: 555, "packed_grams": 555555})
    result = service(engine, ACTOR, created["id"])
    assert tuple(result) == keys
    assert result["reference"] == reference
    assert result[keys[1]] == consignment[keys[1]]
    assert result["pack_kind"] == consignment["pack_kind"]
    assert result[count_field] == parent_count
    assert tuple(result[name] for name in keys[4:]) == expected


# area, despatched count, packed grams: with no consigned count the
# despatched share stays unknown instead of dividing by zero, and an
# unknown parent is refused.
NO_COUNT_ROWS = [
    ("vaccine", 7, 7001),
    ("blood", 10, 10002),
    ("organ", 13, 13003),
    ("currency", 16, 16004),
    ("bullion", 19, 19005),
    ("gemstone", 22, 22006),
    ("watch", 25, 25007),
]


@pytest.mark.parametrize("key,despatched,grams", NO_COUNT_ROWS)
def test_position_without_consigned_count(
    engine: Engine, seed, walker, key: str, despatched: int, grams: int
) -> None:
    area = _area(key)
    parent, packing, count_field = area[0], area[7], area[8]
    service = getattr(services, area[1])
    keys = _expected_keys(SECURE_CARGO_ROWS[parent], count_field, area[4])
    with refuses("not_found"):
        service(engine, ACTOR, f"{parent}-999999")
    consignment = dict(SECURE_CARGO_ROWS[parent])
    consignment["reference"] = consignment["reference"] + "-NC"
    consignment.pop(count_field)
    created = seed(parent, **consignment)
    walker(parent, created["id"])(
        packing, "despatched", **{count_field: despatched, "packed_grams": grams}
    )
    result = service(engine, ACTOR, created["id"])
    assert tuple(result) == keys
    assert result[keys[6]] == despatched
    assert result["despatched_packed_grams"] == grams
    assert result[keys[8]] is None
    assert result["test_pass_bp"] is None
    assert result["failed_tests"] == 0
