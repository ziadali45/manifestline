"""specialist freight calculators for the twelve new bulk-mineral areas.

Integer cents, basis points and grams throughout. Billable quantities
round up, allowances round through ``apply_bp``, and assay-derived
quantities (contained metal, nutrient and oxide content, boil-off)
floor to whole grams before any started-unit rounding.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def lithium_carbonate_equivalent_cents(
    brine_grams: int,
    assay_bp: int,
    recovery_bp: int,
    lce_tonne_cents: int,
    freight_tonne_cents: int,
) -> int:
    """LCE value at assay and recovery (5.323x lithium), less brine freight."""
    _positive("brine_grams", brine_grams)
    _non_negative(lce_tonne_cents=lce_tonne_cents, freight_tonne_cents=freight_tonne_cents)
    share_bp("assay share", assay_bp)
    share_bp("recovery share", recovery_bp)
    contained_grams = brine_grams * assay_bp // FULL_BP
    recovered_grams = contained_grams * recovery_bp // FULL_BP
    lce_grams = recovered_grams * 5323 // 1000
    value = ceil_div(lce_grams, 1_000_000) * lce_tonne_cents
    freight = ceil_div(brine_grams, 1_000_000) * freight_tonne_cents
    net = value - freight
    if net < 0:
        raise refuse("bad_value", "brine freight exceeds carbonate equivalent value")
    return net


def rare_earth_oxide_payable_cents(
    grams: int,
    treo_bp: int,
    payable_bp: int,
    oxide_tonne_cents: int,
    drum_grams: int,
    drum_cents: int,
) -> int:
    """Payable share of contained oxide by started tonne, plus started drums."""
    _positive("grams", grams)
    _positive("drum_grams", drum_grams)
    _non_negative(oxide_tonne_cents=oxide_tonne_cents, drum_cents=drum_cents)
    share_bp("oxide share", treo_bp)
    share_bp("payable share", payable_bp)
    oxide_grams = grams * treo_bp // FULL_BP
    value = ceil_div(oxide_grams, 1_000_000) * oxide_tonne_cents
    drums = ceil_div(grams, drum_grams) * drum_cents
    return apply_bp(value, payable_bp) + drums


def graphite_flake_purity_cents(
    grams: int,
    purity_bp: int,
    threshold_bp: int,
    tonne_cents: int,
    premium_bp: int,
    bag_grams: int,
    bag_cents: int,
) -> int:
    """Flake by started tonne, purity premium at threshold, plus started bags."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _non_negative(tonne_cents=tonne_cents, bag_cents=bag_cents)
    share_bp("purity share", purity_bp)
    share_bp("threshold share", threshold_bp)
    share_bp("premium share", premium_bp)
    value = ceil_div(grams, 1_000_000) * tonne_cents
    premium = apply_bp(value, premium_bp) if purity_bp >= threshold_bp else 0
    return value + premium + ceil_div(grams, bag_grams) * bag_cents


def phosphate_rock_grade_cents(
    rock_grams: int,
    p2o5_bp: int,
    reference_bp: int,
    tonne_cents: int,
    moisture_bp: int,
) -> int:
    """Rock by started tonne pro-rata P2O5 against reference, less moisture."""
    _positive("rock_grams", rock_grams)
    _positive("reference_bp", reference_bp)
    _non_negative(tonne_cents=tonne_cents)
    share_bp("p2o5 share", p2o5_bp)
    share_bp("moisture share", moisture_bp)
    base = ceil_div(rock_grams, 1_000_000) * tonne_cents
    adjusted = base * p2o5_bp // reference_bp
    return adjusted - apply_bp(adjusted, moisture_bp)


def potash_granular_nutrient_cents(
    grams: int,
    k2o_bp: int,
    nutrient_tonne_cents: int,
    granular_premium_bp: int,
    fines_bp: int,
    wagon_grams: int,
    wagon_cents: int,
) -> int:
    """K2O nutrient by started tonne with granular premium, fines and wagons."""
    _positive("grams", grams)
    _positive("wagon_grams", wagon_grams)
    _non_negative(nutrient_tonne_cents=nutrient_tonne_cents, wagon_cents=wagon_cents)
    share_bp("k2o share", k2o_bp)
    share_bp("granular premium share", granular_premium_bp)
    share_bp("fines share", fines_bp)
    nutrient_grams = grams * k2o_bp // FULL_BP
    value = ceil_div(nutrient_grams, 1_000_000) * nutrient_tonne_cents
    wagons = ceil_div(grams, wagon_grams) * wagon_cents
    return value + apply_bp(value, granular_premium_bp) - apply_bp(value, fines_bp) + wagons


def ammonia_refrigerated_storage_cents(
    grams: int,
    storage_days: int,
    tonne_day_cents: int,
    boiloff_bp_per_day: int,
    replacement_tonne_cents: int,
) -> int:
    """Refrigerated tonne-days plus boil-off replaced by started tonne."""
    _positive("grams", grams)
    _non_negative(
        storage_days=storage_days,
        tonne_day_cents=tonne_day_cents,
        replacement_tonne_cents=replacement_tonne_cents,
    )
    share_bp("boil-off share", boiloff_bp_per_day)
    if boiloff_bp_per_day * storage_days > FULL_BP:
        raise refuse("bad_value", "boil-off cannot exceed the stored cargo")
    storage = ceil_div(grams, 1_000_000) * storage_days * tonne_day_cents
    boiloff_grams = grams * boiloff_bp_per_day * storage_days // FULL_BP
    replacement = ceil_div(boiloff_grams, 1_000_000) * replacement_tonne_cents
    return storage + replacement


def methanol_bunkering_stem_cents(
    grams: int,
    minimum_grams: int,
    tonne_cents: int,
    green_premium_bp: int,
    barge_hours: int,
    hour_cents: int,
) -> int:
    """Bunker stem by started tonne with green premium and barge hours."""
    _positive("grams", grams)
    _non_negative(
        minimum_grams=minimum_grams,
        tonne_cents=tonne_cents,
        barge_hours=barge_hours,
        hour_cents=hour_cents,
    )
    share_bp("green premium share", green_premium_bp)
    if grams < minimum_grams:
        raise refuse("bad_value", "stem below barge minimum")
    fuel = ceil_div(grams, 1_000_000) * tonne_cents
    return fuel + apply_bp(fuel, green_premium_bp) + barge_hours * hour_cents


def soda_ash_bagging_cents(
    grams: int,
    bag_grams: int,
    bag_cents: int,
    bags_per_pallet: int,
    pallet_cents: int,
    breakage_bp: int,
) -> int:
    """Started bags and pallets, plus whole replacement bags for breakage."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _positive("bags_per_pallet", bags_per_pallet)
    _non_negative(bag_cents=bag_cents, pallet_cents=pallet_cents)
    share_bp("breakage share", breakage_bp)
    bags = ceil_div(grams, bag_grams)
    replacements = ceil_div(bags * breakage_bp, FULL_BP)
    pallets = ceil_div(bags, bags_per_pallet)
    return (bags + replacements) * bag_cents + pallets * pallet_cents


def salt_iodisation_cents(
    grams: int,
    tonne_cents: int,
    iodate_grams_per_tonne: int,
    iodate_kg_cents: int,
    moisture_bp: int,
) -> int:
    """Salt by started tonne less moisture, iodate dosed per tonne by kg."""
    _positive("grams", grams)
    _non_negative(
        tonne_cents=tonne_cents,
        iodate_grams_per_tonne=iodate_grams_per_tonne,
        iodate_kg_cents=iodate_kg_cents,
    )
    share_bp("moisture share", moisture_bp)
    tonnes = ceil_div(grams, 1_000_000)
    value = tonnes * tonne_cents
    iodate = ceil_div(tonnes * iodate_grams_per_tonne, 1000) * iodate_kg_cents
    return value - apply_bp(value, moisture_bp) + iodate


def gypsum_calcining_cents(
    raw_grams: int,
    yield_bp: int,
    stucco_tonne_cents: int,
    fuel_hours: int,
    hour_cents: int,
) -> int:
    """Stucco value at calcining yield by started tonne, less kiln fuel."""
    _positive("raw_grams", raw_grams)
    _non_negative(
        stucco_tonne_cents=stucco_tonne_cents, fuel_hours=fuel_hours, hour_cents=hour_cents
    )
    share_bp("yield share", yield_bp)
    stucco_grams = raw_grams * yield_bp // FULL_BP
    value = ceil_div(stucco_grams, 1_000_000) * stucco_tonne_cents
    net = value - fuel_hours * hour_cents
    if net < 0:
        raise refuse("bad_value", "calcining fuel exceeds stucco value")
    return net


def copper_concentrate_payable_cents(
    grams: int,
    moisture_bp: int,
    copper_bp: int,
    payable_bp: int,
    copper_tonne_cents: int,
    treatment_tonne_cents: int,
) -> int:
    """Payable contained copper on dry weight, less treatment per dry tonne."""
    _positive("grams", grams)
    _non_negative(
        copper_tonne_cents=copper_tonne_cents, treatment_tonne_cents=treatment_tonne_cents
    )
    share_bp("moisture share", moisture_bp)
    share_bp("copper share", copper_bp)
    share_bp("payable share", payable_bp)
    dry_grams = grams * (FULL_BP - moisture_bp) // FULL_BP
    contained_grams = dry_grams * copper_bp // FULL_BP
    value = contained_grams * copper_tonne_cents // 1_000_000
    treatment = ceil_div(dry_grams, 1_000_000) * treatment_tonne_cents
    net = apply_bp(value, payable_bp) - treatment
    if net < 0:
        raise refuse("bad_value", "treatment charges exceed payable copper value")
    return net


def manganese_ore_premium_cents(
    grams: int,
    mn_bp: int,
    base_bp: int,
    tonne_cents: int,
    premium_cents_per_bp: int,
    silica_bp: int,
) -> int:
    """Ore by started tonne, grade premium per bp over base, less silica."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, premium_cents_per_bp=premium_cents_per_bp)
    share_bp("manganese share", mn_bp)
    share_bp("base share", base_bp)
    share_bp("silica share", silica_bp)
    premium_per_tonne = max(mn_bp - base_bp, 0) * premium_cents_per_bp
    value = ceil_div(grams, 1_000_000) * (tonne_cents + premium_per_tonne)
    return value - apply_bp(value, silica_bp)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "lithium-carbonate-equivalent",
            "Lithium carbonate equivalent value in cents",
            "brine_grams assay_bp recovery_bp lce_tonne_cents freight_tonne_cents",
            lithium_carbonate_equivalent_cents,
        ),
        _calc(
            "rare-earth-oxide-payable",
            "Rare earth oxide payable value in cents",
            "grams treo_bp payable_bp oxide_tonne_cents drum_grams drum_cents",
            rare_earth_oxide_payable_cents,
        ),
        _calc(
            "graphite-flake-purity",
            "Graphite flake purity premium in cents",
            "grams purity_bp threshold_bp tonne_cents premium_bp bag_grams bag_cents",
            graphite_flake_purity_cents,
        ),
        _calc(
            "phosphate-rock-grade",
            "Phosphate rock grade value in cents",
            "rock_grams p2o5_bp reference_bp tonne_cents moisture_bp",
            phosphate_rock_grade_cents,
        ),
        _calc(
            "potash-granular-nutrient",
            "Potash granular nutrient value in cents",
            "grams k2o_bp nutrient_tonne_cents granular_premium_bp fines_bp "
            "wagon_grams wagon_cents",
            potash_granular_nutrient_cents,
        ),
        _calc(
            "ammonia-refrigerated-storage",
            "Ammonia refrigerated storage and boil-off in cents",
            "grams storage_days tonne_day_cents boiloff_bp_per_day replacement_tonne_cents",
            ammonia_refrigerated_storage_cents,
        ),
        _calc(
            "methanol-bunkering-stem",
            "Methanol bunkering stem in cents",
            "grams minimum_grams tonne_cents green_premium_bp barge_hours hour_cents",
            methanol_bunkering_stem_cents,
        ),
        _calc(
            "soda-ash-bagging",
            "Soda ash bagging and pallets in cents",
            "grams bag_grams bag_cents bags_per_pallet pallet_cents breakage_bp",
            soda_ash_bagging_cents,
        ),
        _calc(
            "salt-iodisation",
            "Salt iodisation in cents",
            "grams tonne_cents iodate_grams_per_tonne iodate_kg_cents moisture_bp",
            salt_iodisation_cents,
        ),
        _calc(
            "gypsum-calcining",
            "Gypsum calcining to stucco in cents",
            "raw_grams yield_bp stucco_tonne_cents fuel_hours hour_cents",
            gypsum_calcining_cents,
        ),
        _calc(
            "copper-concentrate-payable",
            "Copper concentrate payable value in cents",
            "grams moisture_bp copper_bp payable_bp copper_tonne_cents treatment_tonne_cents",
            copper_concentrate_payable_cents,
        ),
        _calc(
            "manganese-ore-premium",
            "Manganese ore grade premium in cents",
            "grams mn_bp base_bp tonne_cents premium_cents_per_bp silica_bp",
            manganese_ore_premium_cents,
        ),
    )
}
