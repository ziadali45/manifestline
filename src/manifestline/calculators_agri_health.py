"""specialist freight calculators for the sixteen new specialist areas.

Integer cents, basis points, grams and millimetres throughout. Billable
quantities round up, allowances round through ``apply_bp``, and the two
pro-rata figures (deposit interest, covered emissions, clean wool yield)
floor to whole units before any started-unit rounding.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def farm_machinery_transport_cents(
    units: int,
    unit_cents: int,
    header_width_mm: int,
    standard_width_mm: int,
    excess_cents: int,
    cleaning_bp: int,
) -> int:
    """Units plus header width over standard per started 500 mm, cleaning share."""
    _positive("units", units)
    _positive("header_width_mm", header_width_mm)
    _non_negative(
        unit_cents=unit_cents, standard_width_mm=standard_width_mm, excess_cents=excess_cents
    )
    share_bp("cleaning share", cleaning_bp)
    base = units * unit_cents
    excess_units = ceil_div(max(header_width_mm - standard_width_mm, 0), 500)
    return base + units * excess_units * excess_cents + apply_bp(base, cleaning_bp)


def clinical_trial_shipper_cents(
    kits: int,
    kits_per_shipper: int,
    shipper_cents: int,
    coolant_packs_per_shipper: int,
    coolant_pack_cents: int,
    ultra_low_bp: int,
) -> int:
    """Started validated shippers and their coolant, ultra-low uplift on coolant."""
    _positive("kits", kits)
    _positive("kits_per_shipper", kits_per_shipper)
    _non_negative(
        shipper_cents=shipper_cents,
        coolant_packs_per_shipper=coolant_packs_per_shipper,
        coolant_pack_cents=coolant_pack_cents,
    )
    share_bp("ultra-low uplift", ultra_low_bp)
    shippers = ceil_div(kits, kits_per_shipper)
    coolant = shippers * coolant_packs_per_shipper * coolant_pack_cents
    return shippers * shipper_cents + coolant + apply_bp(coolant, ultra_low_bp)


def edible_oil_heating_cents(
    grams: int, tonne_cents: int, heating_hours: int, hour_cents: int, ullage_bp: int
) -> int:
    """Parcel freight by started tonne net of ullage, plus heating hours."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, heating_hours=heating_hours, hour_cents=hour_cents)
    share_bp("ullage share", ullage_bp)
    freight = ceil_div(grams, 1_000_000) * tonne_cents
    return freight - apply_bp(freight, ullage_bp) + heating_hours * hour_cents


def flexitank_disposal_cents(
    tanks: int,
    tank_cents: int,
    loaded_grams: int,
    capacity_grams: int,
    disposal_cents: int,
    leak_bp: int,
) -> int:
    """Flexitanks and their disposal, leak allowance on the tank cost."""
    _positive("tanks", tanks)
    _positive("capacity_grams", capacity_grams)
    _non_negative(tank_cents=tank_cents, loaded_grams=loaded_grams, disposal_cents=disposal_cents)
    share_bp("leak share", leak_bp)
    if loaded_grams > tanks * capacity_grams:
        raise refuse("bad_value", "loaded grams exceed flexitank capacity")
    return tanks * (tank_cents + disposal_cents) + apply_bp(tanks * tank_cents, leak_bp)


def frozen_meat_blast_freezing_cents(
    cartons: int, carton_cents: int, freezing_hours: int, carton_hour_cents: int, affected_bp: int
) -> int:
    """Cartons and carton-hours of blast freezing, excursion allowance on cartons."""
    _positive("cartons", cartons)
    _non_negative(
        carton_cents=carton_cents,
        freezing_hours=freezing_hours,
        carton_hour_cents=carton_hour_cents,
    )
    share_bp("affected share", affected_bp)
    base = cartons * carton_cents
    freezing = cartons * freezing_hours * carton_hour_cents
    return base + freezing - apply_bp(base, affected_bp)


def general_average_contribution_cents(
    contributory_cents: int,
    contribution_bp: int,
    deposit_cents: int,
    interest_bp: int,
    deposit_days: int,
) -> int:
    """Contribution on contributory value plus deposit interest pro-rata by day."""
    _positive("contributory_cents", contributory_cents)
    _non_negative(deposit_cents=deposit_cents, deposit_days=deposit_days)
    share_bp("contribution share", contribution_bp)
    share_bp("interest share", interest_bp)
    if deposit_cents > contributory_cents:
        raise refuse("bad_value", "cash deposit cannot exceed contributory value")
    interest = apply_bp(deposit_cents, interest_bp) * deposit_days // 365
    return apply_bp(contributory_cents, contribution_bp) + interest


def stone_slab_area_cents(
    slabs: int,
    length_mm: int,
    width_mm: int,
    square_metre_cents: int,
    crate_cents: int,
    slabs_per_crate: int,
) -> int:
    """Slab face area by started square metre, plus started crates."""
    _positive("slabs", slabs)
    _positive("length_mm", length_mm)
    _positive("width_mm", width_mm)
    _positive("slabs_per_crate", slabs_per_crate)
    _non_negative(square_metre_cents=square_metre_cents, crate_cents=crate_cents)
    area = ceil_div(slabs * length_mm * width_mm, 1_000_000) * square_metre_cents
    return area + ceil_div(slabs, slabs_per_crate) * crate_cents


def leather_hide_curing_cents(
    hides: int,
    hide_cents: int,
    salt_grams_per_hide: int,
    salt_tonne_cents: int,
    pallets: int,
    cure_days: int,
    pallet_day_cents: int,
) -> int:
    """Hides, curing salt by started tonne, and pallet-days of cure storage."""
    _positive("hides", hides)
    _non_negative(
        hide_cents=hide_cents,
        salt_grams_per_hide=salt_grams_per_hide,
        salt_tonne_cents=salt_tonne_cents,
        pallets=pallets,
        cure_days=cure_days,
        pallet_day_cents=pallet_day_cents,
    )
    salt = ceil_div(hides * salt_grams_per_hide, 1_000_000) * salt_tonne_cents
    return hides * hide_cents + salt + pallets * cure_days * pallet_day_cents


def natural_rubber_bale_cents(
    grams: int,
    bale_grams: int,
    bale_cents: int,
    dirt_bp: int,
    smoke_hours: int,
    hour_cents: int,
) -> int:
    """Rubber by started bale net of dirt content, plus smokehouse hours."""
    _positive("grams", grams)
    _positive("bale_grams", bale_grams)
    _non_negative(bale_cents=bale_cents, smoke_hours=smoke_hours, hour_cents=hour_cents)
    share_bp("dirt share", dirt_bp)
    gross = ceil_div(grams, bale_grams) * bale_cents
    return gross - apply_bp(gross, dirt_bp) + smoke_hours * hour_cents


def nickel_escort_cents(
    grams: int,
    tonne_cents: int,
    payable_bp: int,
    guards: int,
    route_km: int,
    guard_km_cents: int,
) -> int:
    """Payable nickel by started tonne plus guard-kilometres of escort."""
    _positive("grams", grams)
    _non_negative(
        tonne_cents=tonne_cents, guards=guards, route_km=route_km, guard_km_cents=guard_km_cents
    )
    share_bp("payable share", payable_bp)
    payable = apply_bp(ceil_div(grams, 1_000_000) * tonne_cents, payable_bp)
    return payable + guards * route_km * guard_km_cents


def ship_recycling_recovery_cents(
    lightweight_grams: int,
    steel_tonne_cents: int,
    recovery_bp: int,
    waste_grams: int,
    waste_tonne_cents: int,
    resale_cents: int,
) -> int:
    """Recovered steel and equipment resale, less hazardous waste disposal."""
    _positive("lightweight_grams", lightweight_grams)
    _non_negative(
        steel_tonne_cents=steel_tonne_cents,
        waste_grams=waste_grams,
        waste_tonne_cents=waste_tonne_cents,
        resale_cents=resale_cents,
    )
    share_bp("recovery share", recovery_bp)
    recovered_grams = lightweight_grams * recovery_bp // FULL_BP
    steel = ceil_div(recovered_grams, 1_000_000) * steel_tonne_cents
    waste = ceil_div(waste_grams, 1_000_000) * waste_tonne_cents
    net = steel + resale_cents - waste
    if net < 0:
        raise refuse("bad_value", "recycling costs exceed recovered value")
    return net


def emissions_allowance_cents(
    co2_grams: int,
    coverage_bp: int,
    allowance_grams: int,
    allowance_cents: int,
    verifier_days: int,
    day_cents: int,
) -> int:
    """Allowances for the covered share of emissions, plus verifier days."""
    _positive("co2_grams", co2_grams)
    _positive("allowance_grams", allowance_grams)
    _non_negative(allowance_cents=allowance_cents, verifier_days=verifier_days, day_cents=day_cents)
    share_bp("coverage share", coverage_bp)
    covered_grams = co2_grams * coverage_bp // FULL_BP
    allowances = ceil_div(covered_grams, allowance_grams)
    return allowances * allowance_cents + verifier_days * day_cents


def solar_module_replacement_cents(
    modules: int,
    module_cents: int,
    modules_per_pallet: int,
    pallet_cents: int,
    cracked_bp: int,
) -> int:
    """Modules and started pallets, plus whole replacement modules for cracks."""
    _positive("modules", modules)
    _positive("modules_per_pallet", modules_per_pallet)
    _non_negative(module_cents=module_cents, pallet_cents=pallet_cents)
    share_bp("cracked share", cracked_bp)
    replacements = ceil_div(modules * cracked_bp, FULL_BP)
    pallets = ceil_div(modules, modules_per_pallet)
    return (modules + replacements) * module_cents + pallets * pallet_cents


def spice_sterilisation_cents(
    bags: int,
    bag_cents: int,
    grinding_bp: int,
    residue_bp: int,
    batch_grams: int,
    sterilisation_tonne_cents: int,
) -> int:
    """Bags with grinding uplift and residue allowance, sterilisation by tonne."""
    _positive("bags", bags)
    _non_negative(
        bag_cents=bag_cents,
        batch_grams=batch_grams,
        sterilisation_tonne_cents=sterilisation_tonne_cents,
    )
    share_bp("grinding share", grinding_bp)
    share_bp("residue share", residue_bp)
    base = bags * bag_cents
    sterilisation = ceil_div(batch_grams, 1_000_000) * sterilisation_tonne_cents
    return base + apply_bp(base, grinding_bp) - apply_bp(base, residue_bp) + sterilisation


def tobacco_excise_cents(
    cases: int,
    packing_cents: int,
    case_value_cents: int,
    duty_bp: int,
    fumigation_hours: int,
    hour_cents: int,
) -> int:
    """Case packing, excise duty on aggregate case value, fumigation hours."""
    _positive("cases", cases)
    _non_negative(
        packing_cents=packing_cents,
        case_value_cents=case_value_cents,
        fumigation_hours=fumigation_hours,
        hour_cents=hour_cents,
    )
    share_bp("duty share", duty_bp)
    duty = apply_bp(cases * case_value_cents, duty_bp)
    return cases * packing_cents + duty + fumigation_hours * hour_cents


def wool_scouring_cents(
    greasy_grams: int,
    yield_bp: int,
    clean_tonne_cents: int,
    vegetable_matter_bp: int,
    scouring_tonne_cents: int,
) -> int:
    """Clean wool value at yield, less vegetable matter and scouring by tonne."""
    _positive("greasy_grams", greasy_grams)
    _non_negative(clean_tonne_cents=clean_tonne_cents, scouring_tonne_cents=scouring_tonne_cents)
    share_bp("yield share", yield_bp)
    share_bp("vegetable matter share", vegetable_matter_bp)
    clean_grams = greasy_grams * yield_bp // FULL_BP
    value = ceil_div(clean_grams, 1_000_000) * clean_tonne_cents
    scouring = ceil_div(greasy_grams, 1_000_000) * scouring_tonne_cents
    net = value - apply_bp(value, vegetable_matter_bp) - scouring
    if net < 0:
        raise refuse("bad_value", "scouring costs exceed clean wool value")
    return net


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "farm-machinery-transport",
            "Farm machinery transport in cents",
            "units unit_cents header_width_mm standard_width_mm excess_cents cleaning_bp",
            farm_machinery_transport_cents,
        ),
        _calc(
            "clinical-trial-shipper",
            "Clinical trial validated shipper in cents",
            "kits kits_per_shipper shipper_cents coolant_packs_per_shipper "
            "coolant_pack_cents ultra_low_bp",
            clinical_trial_shipper_cents,
        ),
        _calc(
            "edible-oil-heating",
            "Edible oil freight and heating in cents",
            "grams tonne_cents heating_hours hour_cents ullage_bp",
            edible_oil_heating_cents,
        ),
        _calc(
            "flexitank-disposal",
            "Flexitank supply and disposal in cents",
            "tanks tank_cents loaded_grams capacity_grams disposal_cents leak_bp",
            flexitank_disposal_cents,
        ),
        _calc(
            "frozen-meat-blast-freezing",
            "Frozen meat blast freezing in cents",
            "cartons carton_cents freezing_hours carton_hour_cents affected_bp",
            frozen_meat_blast_freezing_cents,
        ),
        _calc(
            "general-average-contribution",
            "General average contribution in cents",
            "contributory_cents contribution_bp deposit_cents interest_bp deposit_days",
            general_average_contribution_cents,
        ),
        _calc(
            "stone-slab-area",
            "Stone slab area and crating in cents",
            "slabs length_mm width_mm square_metre_cents crate_cents slabs_per_crate",
            stone_slab_area_cents,
        ),
        _calc(
            "leather-hide-curing",
            "Leather hide salt curing in cents",
            "hides hide_cents salt_grams_per_hide salt_tonne_cents pallets cure_days "
            "pallet_day_cents",
            leather_hide_curing_cents,
        ),
        _calc(
            "natural-rubber-bale",
            "Natural rubber bales in cents",
            "grams bale_grams bale_cents dirt_bp smoke_hours hour_cents",
            natural_rubber_bale_cents,
        ),
        _calc(
            "nickel-escort",
            "Nickel payable value and escort in cents",
            "grams tonne_cents payable_bp guards route_km guard_km_cents",
            nickel_escort_cents,
        ),
        _calc(
            "ship-recycling-recovery",
            "Ship recycling recovered value in cents",
            "lightweight_grams steel_tonne_cents recovery_bp waste_grams "
            "waste_tonne_cents resale_cents",
            ship_recycling_recovery_cents,
        ),
        _calc(
            "emissions-allowance",
            "Shipping emissions allowances in cents",
            "co2_grams coverage_bp allowance_grams allowance_cents verifier_days day_cents",
            emissions_allowance_cents,
        ),
        _calc(
            "solar-module-replacement",
            "Solar modules, pallets and replacements in cents",
            "modules module_cents modules_per_pallet pallet_cents cracked_bp",
            solar_module_replacement_cents,
        ),
        _calc(
            "spice-sterilisation",
            "Spice grinding and sterilisation in cents",
            "bags bag_cents grinding_bp residue_bp batch_grams sterilisation_tonne_cents",
            spice_sterilisation_cents,
        ),
        _calc(
            "tobacco-excise",
            "Tobacco case packing and excise in cents",
            "cases packing_cents case_value_cents duty_bp fumigation_hours hour_cents",
            tobacco_excise_cents,
        ),
        _calc(
            "wool-scouring",
            "Scoured wool value in cents",
            "greasy_grams yield_bp clean_tonne_cents vegetable_matter_bp scouring_tonne_cents",
            wool_scouring_cents,
        ),
    )
}
