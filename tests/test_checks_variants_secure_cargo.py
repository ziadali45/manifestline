"""Reconciliation check variants for secure cargo packing orders.

Boundary, below, above-by-one, multi-order sums, sibling parents in
excluded states, excluded child states and shipped/delivered
parents, each with distinct quantities and exact finding details.
"""

from datetime import date

import pytest

from conftest import ACTOR, seed_walk
from manifestline import checks_secure_cargo
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# area: check, parent, counted parent state, count field, packing child.
AREAS = {
    "vaccine": "vaccine-packed-shippers-exceed-consignment|vaccine_consignment|packed|"
    "shipper_count|vaccine_shipper_packing_order",
    "blood": "blood-product-packed-coolers-exceed-consignment|blood_product_consignment|"
    "packed|cooler_count|blood_product_cooler_packing_order",
    "organ": "organ-transport-packed-cases-exceed-consignment|organ_transport_consignment|"
    "packed|case_count|organ_transport_case_packing_order",
    "currency": "currency-shipment-packed-cassettes-exceed-consignment|"
    "currency_shipment_consignment|counted|cassette_count|"
    "currency_shipment_cassette_packing_order",
    "bullion": "bullion-packed-crates-exceed-consignment|bullion_consignment|assayed|"
    "crate_count|bullion_crate_packing_order",
    "gemstone": "gemstone-packed-parcels-exceed-consignment|gemstone_consignment|sorted|"
    "parcel_count|gemstone_parcel_packing_order",
    "watch": "watch-jewellery-packed-boxes-exceed-consignment|watch_jewellery_consignment|"
    "inspected|box_count|watch_jewellery_box_packing_order",
}

# area, reference, consigned count, packing orders as state:count,
# extra seeding, exact finding detail or None when clean.
CHECK_ROWS = [
    "vaccine|CHK-VACC-0|20|despatched:6,sealed:14||",
    "vaccine|CHK-VACC-1|23|despatched:21||",
    "vaccine|CHK-VACC-2|26|despatched:27||packing orders sealed 27 shippers against 26 consigned",
    "vaccine|CHK-VACC-3|29|lined:8,filled:7,sealed:7,despatched:10||"
    "packing orders sealed 32 shippers against 29 consigned",
    "vaccine|CHK-VACC-4|32|despatched:36|siblings|"
    "packing orders sealed 36 shippers against 32 consigned",
    "vaccine|CHK-VACC-5|35|despatched:35,requested:900,cancelled:800|shipped|",
    "blood|CHK-BLOO-0|27|despatched:10,sealed:17||",
    "blood|CHK-BLOO-1|30|despatched:27||",
    "blood|CHK-BLOO-2|33|despatched:34||packing orders sealed 34 coolers against 33 consigned",
    "blood|CHK-BLOO-3|36|conditioned:10,filled:9,sealed:9,despatched:12||"
    "packing orders sealed 40 coolers against 36 consigned",
    "blood|CHK-BLOO-4|39|despatched:44|siblings|"
    "packing orders sealed 44 coolers against 39 consigned",
    "blood|CHK-BLOO-5|42|despatched:42,requested:911,cancelled:813|shipped|",
    "organ|CHK-ORGA-0|34|despatched:13,sealed:21||",
    "organ|CHK-ORGA-1|37|despatched:33||",
    "organ|CHK-ORGA-2|40|despatched:41||packing orders sealed 41 cases against 40 consigned",
    "organ|CHK-ORGA-3|43|lined:11,filled:10,sealed:10,despatched:17||"
    "packing orders sealed 48 cases against 43 consigned",
    "organ|CHK-ORGA-4|46|despatched:52|siblings|"
    "packing orders sealed 52 cases against 46 consigned",
    "organ|CHK-ORGA-5|49|despatched:49,requested:922,cancelled:826|shipped|",
    "currency|CHK-CURR-0|41|despatched:16,sealed:25||",
    "currency|CHK-CURR-1|44|despatched:39||",
    "currency|CHK-CURR-2|47|despatched:48||packing orders sealed 48 cassettes against 47 consigned",
    "currency|CHK-CURR-3|50|lined:13,filled:12,sealed:12,despatched:19||"
    "packing orders sealed 56 cassettes against 50 consigned",
    "currency|CHK-CURR-4|53|despatched:60|siblings|"
    "packing orders sealed 60 cassettes against 53 consigned",
    "currency|CHK-CURR-5|56|despatched:56,requested:933,cancelled:839|shipped|",
    "bullion|CHK-BULL-0|48|despatched:20,sealed:28||",
    "bullion|CHK-BULL-1|51|despatched:45||",
    "bullion|CHK-BULL-2|54|despatched:55||packing orders sealed 55 crates against 54 consigned",
    "bullion|CHK-BULL-3|57|lined:15,filled:14,sealed:14,despatched:21||"
    "packing orders sealed 64 crates against 57 consigned",
    "bullion|CHK-BULL-4|60|despatched:68|siblings|"
    "packing orders sealed 68 crates against 60 consigned",
    "bullion|CHK-BULL-5|63|despatched:63,requested:944,cancelled:852|shipped|",
    "gemstone|CHK-GEMS-0|55|despatched:23,sealed:32||",
    "gemstone|CHK-GEMS-1|58|despatched:51||",
    "gemstone|CHK-GEMS-2|61|despatched:62||packing orders sealed 62 parcels against 61 consigned",
    "gemstone|CHK-GEMS-3|64|lined:17,filled:16,sealed:16,despatched:23||"
    "packing orders sealed 72 parcels against 64 consigned",
    "gemstone|CHK-GEMS-4|67|despatched:76|siblings|"
    "packing orders sealed 76 parcels against 67 consigned",
    "gemstone|CHK-GEMS-5|70|despatched:70,requested:955,cancelled:865|shipped|",
    "watch|CHK-WATC-0|62|despatched:26,sealed:36||",
    "watch|CHK-WATC-1|65|despatched:57||",
    "watch|CHK-WATC-2|68|despatched:69||packing orders sealed 69 boxes against 68 consigned",
    "watch|CHK-WATC-3|71|lined:18,filled:17,sealed:17,despatched:28||"
    "packing orders sealed 80 boxes against 71 consigned",
    "watch|CHK-WATC-4|74|despatched:84|siblings|"
    "packing orders sealed 84 boxes against 74 consigned",
    "watch|CHK-WATC-5|77|despatched:77,requested:966,cancelled:878|shipped|",
]


def test_registry_names_and_clean(engine: Engine, seed) -> None:
    assert sorted(checks_secure_cargo.REGISTRY) == sorted(
        area.split("|")[0] for area in AREAS.values()
    )
    assert {
        name: check(engine, ACTOR, TODAY) for name, check in checks_secure_cargo.REGISTRY.items()
    } == {name: [] for name in checks_secure_cargo.REGISTRY}


@pytest.mark.parametrize("row", CHECK_ROWS, ids=["-".join(r.split("|")[:2]) for r in CHECK_ROWS])
def test_check_variants(engine: Engine, seed, walker, row: str) -> None:
    key, reference, declared, children, extra, detail = row.split("|")
    declared = int(declared)
    detail = detail or None
    check, parent, parent_state, field, child = AREAS[key].split("|")
    if extra in {"shipped", "delivered"}:
        path = (parent_state, "shipped")
        path += ("delivered",) if extra == "delivered" else ()
    else:
        path = (parent_state,)
    created = seed_walk(engine, seed, parent, path, reference=reference, **{field: declared})
    walk = walker(parent, created["id"])
    for spec in children.split(","):
        state, _, count = spec.partition(":")
        walk(child, state, **{field: int(count)})
    if extra == "siblings":
        siblings = (
            (parent_state, "-U", declared + 50, declared),
            ("cancelled", "-C", 1, 999),
            (None, "-I", 1, 888),
        )
        for state, suffix, sibling_declared, packed in siblings:
            if state is None:
                sibling = seed(parent, reference=reference + suffix, **{field: sibling_declared})
            else:
                sibling = seed_walk(
                    engine,
                    seed,
                    parent,
                    (state,),
                    reference=reference + suffix,
                    **{field: sibling_declared},
                )
            walker(parent, sibling["id"])(child, "despatched", **{field: packed})
    findings = checks_secure_cargo.REGISTRY[check](engine, ACTOR, TODAY)
    if detail is None:
        assert findings == []
    else:
        assert findings == [
            {"check": check, "entity": parent, "id": created["id"], "detail": detail}
        ]
