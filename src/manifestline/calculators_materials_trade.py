"""Round-seven freight calculators: metals, fibres, fragile and perishable cargo.

Integer cents, basis points, grams and millimetres throughout. Billable
quantities round up, allowances round through ``apply_bp``.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def aluminium_bundle_freight_cents(
    ingots: int, ingots_per_bundle: int, bundle_cents: int, grams: int, tonne_cents: int
) -> int:
    """Started ingot bundles plus freight by started tonne."""
    _positive("ingots", ingots)
    _positive("ingots_per_bundle", ingots_per_bundle)
    _positive("grams", grams)
    _non_negative(bundle_cents=bundle_cents, tonne_cents=tonne_cents)
    bundles = ceil_div(ingots, ingots_per_bundle)
    return bundles * bundle_cents + ceil_div(grams, 1_000_000) * tonne_cents


def cotton_bale_compression_cents(
    bales: int, bale_cents: int, moisture_bp: int, storage_days: int, day_cents: int
) -> int:
    """Compressed bales net of the moisture allowance, plus bale-day storage."""
    _positive("bales", bales)
    _non_negative(bale_cents=bale_cents, storage_days=storage_days, day_cents=day_cents)
    share_bp("moisture share", moisture_bp)
    gross = bales * bale_cents
    return gross - apply_bp(gross, moisture_bp) + bales * storage_days * day_cents


def glass_crate_packing_cents(
    crates: int,
    crate_cents: int,
    fragile_crates: int,
    fragile_bp: int,
    grams: int,
    kg_cents: int,
) -> int:
    """Crates with a fragile uplift on the fragile share, plus mass by kilogram."""
    _positive("crates", crates)
    _non_negative(
        crate_cents=crate_cents, fragile_crates=fragile_crates, grams=grams, kg_cents=kg_cents
    )
    share_bp("fragile uplift", fragile_bp)
    if fragile_crates > crates:
        raise refuse("bad_value", "fragile crates cannot exceed total crates")
    fragile = fragile_crates * crate_cents
    return crates * crate_cents + apply_bp(fragile, fragile_bp) + ceil_div(grams, 1000) * kg_cents


def cruise_provisioning_cents(
    pallets: int,
    pallet_cents: int,
    chilled_pallets: int,
    chilled_bp: int,
    window_hours: int,
    free_hours: int,
    hour_cents: int,
) -> int:
    """Provision pallets, chilled uplift, and turnaround hours past the free window."""
    _positive("pallets", pallets)
    _non_negative(
        pallet_cents=pallet_cents,
        chilled_pallets=chilled_pallets,
        window_hours=window_hours,
        free_hours=free_hours,
        hour_cents=hour_cents,
    )
    share_bp("chilled uplift", chilled_bp)
    if chilled_pallets > pallets:
        raise refuse("bad_value", "chilled pallets cannot exceed total pallets")
    chilled = chilled_pallets * pallet_cents
    overtime = max(window_hours - free_hours, 0) * hour_cents
    return pallets * pallet_cents + apply_bp(chilled, chilled_bp) + overtime


def steel_coil_levelling_cents(
    coils: int, coil_cents: int, width_mm: int, standard_width_mm: int, excess_cents: int
) -> int:
    """Coil levelling plus width over the standard, per started 100 mm per coil."""
    _positive("coils", coils)
    _positive("width_mm", width_mm)
    _non_negative(
        coil_cents=coil_cents, standard_width_mm=standard_width_mm, excess_cents=excess_cents
    )
    excess_units = ceil_div(max(width_mm - standard_width_mm, 0), 100)
    return coils * (coil_cents + excess_units * excess_cents)


def timber_kiln_drying_cents(
    boards: int,
    board_cents: int,
    starting_moisture_bp: int,
    target_moisture_bp: int,
    point_cents: int,
) -> int:
    """Boards plus each started moisture point removed, per board."""
    _positive("boards", boards)
    _non_negative(board_cents=board_cents, point_cents=point_cents)
    share_bp("starting moisture", starting_moisture_bp)
    share_bp("target moisture", target_moisture_bp)
    if target_moisture_bp >= starting_moisture_bp:
        raise refuse("bad_value", "target moisture must be below starting moisture")
    points = ceil_div(starting_moisture_bp - target_moisture_bp, 100)
    return boards * (board_cents + points * point_cents)


def produce_precooling_cents(
    crates: int, crate_cents: int, grams: int, kg_cents: int, shrink_bp: int
) -> int:
    """Crates and mass by started kilogram, net of the shrink allowance."""
    _positive("crates", crates)
    _positive("grams", grams)
    _non_negative(crate_cents=crate_cents, kg_cents=kg_cents)
    share_bp("shrink share", shrink_bp)
    gross = crates * crate_cents + ceil_div(grams, 1000) * kg_cents
    return gross - apply_bp(gross, shrink_bp)


def wine_excise_stamp_cents(
    bottles: int, duty_cents: int, stamps_per_roll: int, roll_cents: int, breakage_bp: int
) -> int:
    """Bottle duty net of breakage, plus started rolls of duty stamps."""
    _positive("bottles", bottles)
    _positive("stamps_per_roll", stamps_per_roll)
    _non_negative(duty_cents=duty_cents, roll_cents=roll_cents)
    share_bp("breakage share", breakage_bp)
    duty = bottles * duty_cents
    rolls = ceil_div(bottles, stamps_per_roll)
    return duty - apply_bp(duty, breakage_bp) + rolls * roll_cents


def garment_consolidation_cents(
    cartons: int, carton_cents: int, hanging_cartons: int, hanging_cents: int, peak_bp: int
) -> int:
    """Cartons and hanging-garment handling carrying the peak-season share."""
    _positive("cartons", cartons)
    _non_negative(
        carton_cents=carton_cents, hanging_cartons=hanging_cartons, hanging_cents=hanging_cents
    )
    share_bp("peak share", peak_bp)
    if hanging_cartons > cartons:
        raise refuse("bad_value", "hanging cartons cannot exceed total cartons")
    base = cartons * carton_cents + hanging_cartons * hanging_cents
    return base + apply_bp(base, peak_bp)


def machinery_crating_cents(
    machines: int,
    crate_cents: int,
    grams: int,
    tonne_cents: int,
    oversize_machines: int,
    oversize_bp: int,
) -> int:
    """Machine crates and mass by started tonne, oversize uplift on crate cost."""
    _positive("machines", machines)
    _positive("grams", grams)
    _non_negative(
        crate_cents=crate_cents,
        tonne_cents=tonne_cents,
        oversize_machines=oversize_machines,
    )
    share_bp("oversize uplift", oversize_bp)
    if oversize_machines > machines:
        raise refuse("bad_value", "oversize machines cannot exceed total machines")
    oversize = oversize_machines * crate_cents
    freight = ceil_div(grams, 1_000_000) * tonne_cents
    return machines * crate_cents + freight + apply_bp(oversize, oversize_bp)


def coffee_export_bagging_cents(
    grams: int, bag_grams: int, bag_cents: int, defect_bp: int, fumigation_cents: int
) -> int:
    """Coffee by started export bag net of defects, plus fumigation."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _non_negative(bag_cents=bag_cents, fumigation_cents=fumigation_cents)
    share_bp("defect share", defect_bp)
    gross = ceil_div(grams, bag_grams) * bag_cents
    return gross - apply_bp(gross, defect_bp) + fumigation_cents


def recycled_metal_assay_cents(
    grams: int, tonne_cents: int, payable_bp: int, refining_cents: int
) -> int:
    """Payable metal content by started tonne, less refining on the same tonnage."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, refining_cents=refining_cents)
    share_bp("payable share", payable_bp)
    tonnes = ceil_div(grams, 1_000_000)
    payable = apply_bp(tonnes * tonne_cents, payable_bp)
    refining = tonnes * refining_cents
    if refining > payable:
        raise refuse("bad_value", "refining charge exceeds payable metal value")
    return payable - refining


def household_move_cents(
    rooms: int, room_cents: int, packing_bp: int, storage_weeks: int, week_cents: int
) -> int:
    """Rooms moved with a packing share, plus flat weekly storage."""
    _positive("rooms", rooms)
    _non_negative(room_cents=room_cents, storage_weeks=storage_weeks, week_cents=week_cents)
    share_bp("packing share", packing_bp)
    base = rooms * room_cents
    return base + apply_bp(base, packing_bp) + storage_weeks * week_cents


def valuable_vault_custody_cents(
    declared_cents: int,
    custody_bp: int,
    days: int,
    day_cents: int,
    escorts: int,
    escort_day_cents: int,
) -> int:
    """Vault custody on declared value, daily vault fee, and escort days."""
    _positive("declared_cents", declared_cents)
    _positive("days", days)
    _non_negative(day_cents=day_cents, escorts=escorts, escort_day_cents=escort_day_cents)
    share_bp("custody share", custody_bp)
    custody = apply_bp(declared_cents, custody_bp)
    return custody + days * day_cents + escorts * days * escort_day_cents


def waste_disposal_cents(
    grams: int,
    tonne_cents: int,
    gate_cents: int,
    rejected_bp: int,
    rejected_tonne_cents: int,
) -> int:
    """Disposal by started tonne and gate fee, rejected tonnes re-handled."""
    _positive("grams", grams)
    _non_negative(
        tonne_cents=tonne_cents, gate_cents=gate_cents, rejected_tonne_cents=rejected_tonne_cents
    )
    share_bp("rejected share", rejected_bp)
    tonnes = ceil_div(grams, 1_000_000)
    rejected = ceil_div(tonnes * rejected_bp, FULL_BP)
    return tonnes * tonne_cents + gate_cents + rejected * rejected_tonne_cents


def parcel_cross_border_cents(
    parcels: int,
    parcel_cents: int,
    average_value_cents: int,
    duty_bp: int,
    returns_bp: int,
) -> int:
    """Parcel freight and duty on aggregate value, net of the returns allowance."""
    _positive("parcels", parcels)
    _non_negative(parcel_cents=parcel_cents, average_value_cents=average_value_cents)
    share_bp("duty share", duty_bp)
    share_bp("returns share", returns_bp)
    freight = parcels * parcel_cents
    duty = apply_bp(parcels * average_value_cents, duty_bp)
    return freight + duty - apply_bp(freight, returns_bp)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "aluminium-bundle-freight",
            "Aluminium bundle freight in cents",
            "ingots ingots_per_bundle bundle_cents grams tonne_cents",
            aluminium_bundle_freight_cents,
        ),
        _calc(
            "cotton-bale-compression",
            "Cotton bale compression in cents",
            "bales bale_cents moisture_bp storage_days day_cents",
            cotton_bale_compression_cents,
        ),
        _calc(
            "glass-crate-packing",
            "Glass crate packing in cents",
            "crates crate_cents fragile_crates fragile_bp grams kg_cents",
            glass_crate_packing_cents,
        ),
        _calc(
            "cruise-provisioning-turnaround",
            "Cruise provisioning turnaround in cents",
            "pallets pallet_cents chilled_pallets chilled_bp window_hours free_hours hour_cents",
            cruise_provisioning_cents,
        ),
        _calc(
            "steel-coil-levelling",
            "Steel coil levelling in cents",
            "coils coil_cents width_mm standard_width_mm excess_cents",
            steel_coil_levelling_cents,
        ),
        _calc(
            "timber-kiln-drying",
            "Timber kiln drying in cents",
            "boards board_cents starting_moisture_bp target_moisture_bp point_cents",
            timber_kiln_drying_cents,
        ),
        _calc(
            "produce-precooling",
            "Produce precooling in cents",
            "crates crate_cents grams kg_cents shrink_bp",
            produce_precooling_cents,
        ),
        _calc(
            "wine-excise-stamps",
            "Wine excise and duty stamps in cents",
            "bottles duty_cents stamps_per_roll roll_cents breakage_bp",
            wine_excise_stamp_cents,
        ),
        _calc(
            "garment-carton-consolidation",
            "Garment carton consolidation in cents",
            "cartons carton_cents hanging_cartons hanging_cents peak_bp",
            garment_consolidation_cents,
        ),
        _calc(
            "machinery-crating",
            "Machinery crating in cents",
            "machines crate_cents grams tonne_cents oversize_machines oversize_bp",
            machinery_crating_cents,
        ),
        _calc(
            "coffee-export-bagging",
            "Coffee export bagging in cents",
            "grams bag_grams bag_cents defect_bp fumigation_cents",
            coffee_export_bagging_cents,
        ),
        _calc(
            "recycled-metal-assay",
            "Recycled metal payable value in cents",
            "grams tonne_cents payable_bp refining_cents",
            recycled_metal_assay_cents,
        ),
        _calc(
            "household-move-storage",
            "Household move and storage in cents",
            "rooms room_cents packing_bp storage_weeks week_cents",
            household_move_cents,
        ),
        _calc(
            "valuable-vault-custody",
            "Valuable vault custody in cents",
            "declared_cents custody_bp days day_cents escorts escort_day_cents",
            valuable_vault_custody_cents,
        ),
        _calc(
            "waste-consignment-disposal",
            "Waste consignment disposal in cents",
            "grams tonne_cents gate_cents rejected_bp rejected_tonne_cents",
            waste_disposal_cents,
        ),
        _calc(
            "parcel-cross-border-duty",
            "Cross-border parcel freight and duty in cents",
            "parcels parcel_cents average_value_cents duty_bp returns_bp",
            parcel_cross_border_cents,
        ),
    )
}
