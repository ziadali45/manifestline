"""Commodity freight calculators: metals and industrial minerals (part two)."""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def zinc_concentrate_payable_cents(
    grams: int,
    moisture_bp: int,
    zinc_bp: int,
    payable_bp: int,
    zinc_tonne_cents: int,
    treatment_tonne_cents: int,
    silver_tonne_cents: int,
) -> int:
    """Payable contained zinc on dry weight plus silver credit, less treatment."""
    _positive("grams", grams)
    _non_negative(
        zinc_tonne_cents=zinc_tonne_cents,
        treatment_tonne_cents=treatment_tonne_cents,
        silver_tonne_cents=silver_tonne_cents,
    )
    share_bp("moisture share", moisture_bp)
    share_bp("zinc share", zinc_bp)
    share_bp("payable share", payable_bp)
    dry_grams = grams * (FULL_BP - moisture_bp) // FULL_BP
    contained = dry_grams * zinc_bp // FULL_BP
    value = contained * zinc_tonne_cents // 1_000_000
    dry_tonnes = ceil_div(dry_grams, 1_000_000)
    net = apply_bp(value, payable_bp) + dry_tonnes * (silver_tonne_cents - treatment_tonne_cents)
    if net < 0:
        raise refuse("bad_value", "treatment charges exceed payable zinc value")
    return net


def lead_concentrate_deduction_cents(
    grams: int,
    moisture_bp: int,
    lead_bp: int,
    deduction_bp: int,
    lead_tonne_cents: int,
    treatment_tonne_cents: int,
) -> int:
    """Contained lead after the smelter grade deduction, less treatment per dry tonne."""
    _positive("grams", grams)
    _non_negative(lead_tonne_cents=lead_tonne_cents, treatment_tonne_cents=treatment_tonne_cents)
    share_bp("moisture share", moisture_bp)
    share_bp("lead share", lead_bp)
    share_bp("deduction share", deduction_bp)
    dry_grams = grams * (FULL_BP - moisture_bp) // FULL_BP
    payable_bp = max(lead_bp - deduction_bp, 0)
    contained = dry_grams * payable_bp // FULL_BP
    value = contained * lead_tonne_cents // 1_000_000
    net = value - ceil_div(dry_grams, 1_000_000) * treatment_tonne_cents
    if net < 0:
        raise refuse("bad_value", "treatment charges exceed payable lead value")
    return net


def tin_concentrate_recovery_cents(
    grams: int, tin_bp: int, recovery_bp: int, tin_tonne_cents: int, smelting_tonne_cents: int
) -> int:
    """Recovered contained tin pro-rata, less smelting per started concentrate tonne."""
    _positive("grams", grams)
    _non_negative(tin_tonne_cents=tin_tonne_cents, smelting_tonne_cents=smelting_tonne_cents)
    share_bp("tin share", tin_bp)
    share_bp("recovery share", recovery_bp)
    contained = grams * tin_bp // FULL_BP
    recovered = contained * recovery_bp // FULL_BP
    value = recovered * tin_tonne_cents // 1_000_000
    net = value - ceil_div(grams, 1_000_000) * smelting_tonne_cents
    if net < 0:
        raise refuse("bad_value", "smelting charges exceed recovered tin value")
    return net


def cobalt_hydroxide_payable_cents(
    grams: int,
    moisture_bp: int,
    cobalt_bp: int,
    payable_bp: int,
    cobalt_tonne_cents: int,
    freight_tonne_cents: int,
) -> int:
    """Payable contained cobalt on dry weight, less freight per wet started tonne."""
    _positive("grams", grams)
    _non_negative(cobalt_tonne_cents=cobalt_tonne_cents, freight_tonne_cents=freight_tonne_cents)
    share_bp("moisture share", moisture_bp)
    share_bp("cobalt share", cobalt_bp)
    share_bp("payable share", payable_bp)
    dry_grams = grams * (FULL_BP - moisture_bp) // FULL_BP
    contained = dry_grams * cobalt_bp // FULL_BP
    value = contained * cobalt_tonne_cents // 1_000_000
    net = apply_bp(value, payable_bp) - ceil_div(grams, 1_000_000) * freight_tonne_cents
    if net < 0:
        raise refuse("bad_value", "freight exceeds payable cobalt value")
    return net


def tungsten_apt_conversion_cents(
    grams: int, wo3_bp: int, recovery_bp: int, apt_tonne_cents: int, conversion_tonne_cents: int
) -> int:
    """Recovered WO3 converted to APT (1.13x) by started tonne, less conversion."""
    _positive("grams", grams)
    _non_negative(apt_tonne_cents=apt_tonne_cents, conversion_tonne_cents=conversion_tonne_cents)
    share_bp("wo3 share", wo3_bp)
    share_bp("recovery share", recovery_bp)
    contained = grams * wo3_bp // FULL_BP
    recovered = contained * recovery_bp // FULL_BP
    apt_grams = recovered * 1130 // 1000
    value = ceil_div(apt_grams, 1_000_000) * apt_tonne_cents
    net = value - ceil_div(grams, 1_000_000) * conversion_tonne_cents
    if net < 0:
        raise refuse("bad_value", "conversion charges exceed APT value")
    return net


def molybdenum_oxide_roasting_cents(
    grams: int,
    molybdenum_bp: int,
    recovery_bp: int,
    oxide_tonne_cents: int,
    roasting_tonne_cents: int,
) -> int:
    """Recovered molybdenum as oxide (1.5x) by started tonne, less roasting."""
    _positive("grams", grams)
    _non_negative(oxide_tonne_cents=oxide_tonne_cents, roasting_tonne_cents=roasting_tonne_cents)
    share_bp("molybdenum share", molybdenum_bp)
    share_bp("recovery share", recovery_bp)
    contained = grams * molybdenum_bp // FULL_BP
    recovered = contained * recovery_bp // FULL_BP
    oxide_grams = recovered * 1500 // 1000
    value = ceil_div(oxide_grams, 1_000_000) * oxide_tonne_cents
    net = value - ceil_div(grams, 1_000_000) * roasting_tonne_cents
    if net < 0:
        raise refuse("bad_value", "roasting charges exceed molybdenum oxide value")
    return net


def vanadium_slag_leach_cents(
    grams: int, v2o5_bp: int, recovery_bp: int, v2o5_tonne_cents: int, leach_tonne_cents: int
) -> int:
    """Recovered V2O5 from slag by started tonne, less leaching per slag tonne."""
    _positive("grams", grams)
    _non_negative(v2o5_tonne_cents=v2o5_tonne_cents, leach_tonne_cents=leach_tonne_cents)
    share_bp("v2o5 share", v2o5_bp)
    share_bp("recovery share", recovery_bp)
    contained = grams * v2o5_bp // FULL_BP
    recovered = contained * recovery_bp // FULL_BP
    value = ceil_div(recovered, 1_000_000) * v2o5_tonne_cents
    net = value - ceil_div(grams, 1_000_000) * leach_tonne_cents
    if net < 0:
        raise refuse("bad_value", "leaching charges exceed recovered V2O5 value")
    return net


def slate_slab_yield_cents(
    block_grams: int, slab_yield_bp: int, slab_tonne_cents: int, waste_tonne_cents: int
) -> int:
    """Split roofing slate at block yield by started tonne, less waste disposal."""
    _positive("block_grams", block_grams)
    _non_negative(slab_tonne_cents=slab_tonne_cents, waste_tonne_cents=waste_tonne_cents)
    share_bp("slab yield share", slab_yield_bp)
    slab_grams = block_grams * slab_yield_bp // FULL_BP
    waste_grams = block_grams - slab_grams
    value = ceil_div(slab_grams, 1_000_000) * slab_tonne_cents
    net = value - ceil_div(waste_grams, 1_000_000) * waste_tonne_cents
    if net < 0:
        raise refuse("bad_value", "waste disposal exceeds slate slab value")
    return net


def limestone_cao_yield_cents(
    grams: int, caco3_bp: int, cao_tonne_cents: int, quarrying_tonne_cents: int
) -> int:
    """Calcined CaO at 56% of contained CaCO3 by started tonne, less quarrying."""
    _positive("grams", grams)
    _non_negative(cao_tonne_cents=cao_tonne_cents, quarrying_tonne_cents=quarrying_tonne_cents)
    share_bp("caco3 share", caco3_bp)
    contained = grams * caco3_bp // FULL_BP
    cao_grams = contained * 560 // 1000
    value = ceil_div(cao_grams, 1_000_000) * cao_tonne_cents
    net = value - ceil_div(grams, 1_000_000) * quarrying_tonne_cents
    if net < 0:
        raise refuse("bad_value", "quarrying charges exceed limestone CaO value")
    return net


def silica_sand_purity_cents(
    grams: int,
    sio2_bp: int,
    threshold_bp: int,
    tonne_cents: int,
    premium_bp: int,
    iron_bp: int,
    iron_max_bp: int,
    penalty_bp: int,
    wash_tonne_cents: int,
) -> int:
    """Sand by started tonne, silica premium, iron penalty over limit, less washing."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, wash_tonne_cents=wash_tonne_cents)
    share_bp("sio2 share", sio2_bp)
    share_bp("threshold share", threshold_bp)
    share_bp("premium share", premium_bp)
    share_bp("iron share", iron_bp)
    share_bp("iron limit share", iron_max_bp)
    share_bp("penalty share", penalty_bp)
    value = ceil_div(grams, 1_000_000) * tonne_cents
    premium = apply_bp(value, premium_bp) if sio2_bp >= threshold_bp else 0
    penalty = apply_bp(value, penalty_bp) if iron_bp > iron_max_bp else 0
    net = value + premium - penalty - ceil_div(grams, 1_000_000) * wash_tonne_cents
    if net < 0:
        raise refuse("bad_value", "washing charges exceed silica sand value")
    return net


def feldspar_alkali_premium_cents(
    grams: int,
    k2o_bp: int,
    na2o_bp: int,
    base_bp: int,
    tonne_cents: int,
    premium_cents_per_bp: int,
    iron_bp: int,
) -> int:
    """Spar by started tonne, alkali premium per bp over base, less iron allowance."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, premium_cents_per_bp=premium_cents_per_bp)
    share_bp("k2o share", k2o_bp)
    share_bp("na2o share", na2o_bp)
    share_bp("base share", base_bp)
    share_bp("iron share", iron_bp)
    alkali_bp = k2o_bp + na2o_bp
    if alkali_bp > FULL_BP:
        raise refuse("bad_value", "alkali shares exceed the feldspar")
    premium_per_tonne = max(alkali_bp - base_bp, 0) * premium_cents_per_bp
    value = ceil_div(grams, 1_000_000) * (tonne_cents + premium_per_tonne)
    return value - apply_bp(value, iron_bp)


def kaolin_washed_brightness_cents(
    crude_grams: int,
    yield_bp: int,
    brightness_bp: int,
    threshold_bp: int,
    tonne_cents: int,
    premium_bp: int,
    bag_grams: int,
    bag_cents: int,
) -> int:
    """Washed kaolin at crude yield by tonne, brightness premium, plus started bags."""
    _positive("crude_grams", crude_grams)
    _positive("bag_grams", bag_grams)
    _non_negative(tonne_cents=tonne_cents, bag_cents=bag_cents)
    share_bp("yield share", yield_bp)
    share_bp("brightness share", brightness_bp)
    share_bp("threshold share", threshold_bp)
    share_bp("premium share", premium_bp)
    washed_grams = crude_grams * yield_bp // FULL_BP
    if washed_grams == 0:
        raise refuse("bad_value", "crude yields no washed kaolin")
    value = ceil_div(washed_grams, 1_000_000) * tonne_cents
    premium = apply_bp(value, premium_bp) if brightness_bp >= threshold_bp else 0
    return value + premium + ceil_div(washed_grams, bag_grams) * bag_cents


def bentonite_activation_cents(
    grams: int,
    montmorillonite_bp: int,
    minimum_bp: int,
    tonne_cents: int,
    moisture_bp: int,
    soda_grams_per_tonne: int,
    soda_kg_cents: int,
) -> int:
    """Clay by started tonne less moisture, soda ash dosed per tonne by started kg."""
    _positive("grams", grams)
    _non_negative(
        tonne_cents=tonne_cents,
        soda_grams_per_tonne=soda_grams_per_tonne,
        soda_kg_cents=soda_kg_cents,
    )
    share_bp("montmorillonite share", montmorillonite_bp)
    share_bp("minimum share", minimum_bp)
    share_bp("moisture share", moisture_bp)
    if montmorillonite_bp < minimum_bp:
        raise refuse("bad_value", "below swelling clay minimum")
    tonnes = ceil_div(grams, 1_000_000)
    value = tonnes * tonne_cents
    soda = ceil_div(tonnes * soda_grams_per_tonne, 1000) * soda_kg_cents
    return value - apply_bp(value, moisture_bp) + soda


def perlite_expansion_cents(
    crude_grams: int,
    yield_bp: int,
    grams_per_m3: int,
    cubic_metre_cents: int,
    furnace_hours: int,
    hour_cents: int,
) -> int:
    """Expanded perlite by started cubic metre at bulk density, less furnace hours."""
    _positive("crude_grams", crude_grams)
    _positive("grams_per_m3", grams_per_m3)
    _non_negative(
        cubic_metre_cents=cubic_metre_cents,
        furnace_hours=furnace_hours,
        hour_cents=hour_cents,
    )
    share_bp("yield share", yield_bp)
    expanded_grams = crude_grams * yield_bp // FULL_BP
    net = ceil_div(expanded_grams, grams_per_m3) * cubic_metre_cents - furnace_hours * hour_cents
    if net < 0:
        raise refuse("bad_value", "furnace charges exceed expanded perlite value")
    return net


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "zinc-concentrate-payable",
            "Zinc concentrate payable value in cents",
            "grams moisture_bp zinc_bp payable_bp zinc_tonne_cents "
            "treatment_tonne_cents silver_tonne_cents",
            zinc_concentrate_payable_cents,
        ),
        _calc(
            "lead-concentrate-deduction",
            "Lead concentrate deduction value in cents",
            "grams moisture_bp lead_bp deduction_bp lead_tonne_cents treatment_tonne_cents",
            lead_concentrate_deduction_cents,
        ),
        _calc(
            "tin-concentrate-recovery",
            "Tin concentrate recovery value in cents",
            "grams tin_bp recovery_bp tin_tonne_cents smelting_tonne_cents",
            tin_concentrate_recovery_cents,
        ),
        _calc(
            "cobalt-hydroxide-payable",
            "Cobalt hydroxide payable value in cents",
            "grams moisture_bp cobalt_bp payable_bp cobalt_tonne_cents freight_tonne_cents",
            cobalt_hydroxide_payable_cents,
        ),
        _calc(
            "tungsten-apt-conversion",
            "Tungsten APT conversion value in cents",
            "grams wo3_bp recovery_bp apt_tonne_cents conversion_tonne_cents",
            tungsten_apt_conversion_cents,
        ),
        _calc(
            "molybdenum-oxide-roasting",
            "Molybdenum oxide roasting value in cents",
            "grams molybdenum_bp recovery_bp oxide_tonne_cents roasting_tonne_cents",
            molybdenum_oxide_roasting_cents,
        ),
        _calc(
            "vanadium-slag-leach",
            "Vanadium slag leach value in cents",
            "grams v2o5_bp recovery_bp v2o5_tonne_cents leach_tonne_cents",
            vanadium_slag_leach_cents,
        ),
        _calc(
            "slate-slab-yield",
            "Slate slab yield value in cents",
            "block_grams slab_yield_bp slab_tonne_cents waste_tonne_cents",
            slate_slab_yield_cents,
        ),
        _calc(
            "limestone-cao-yield",
            "Limestone CaO yield value in cents",
            "grams caco3_bp cao_tonne_cents quarrying_tonne_cents",
            limestone_cao_yield_cents,
        ),
        _calc(
            "silica-sand-purity",
            "Silica sand purity value in cents",
            "grams sio2_bp threshold_bp tonne_cents premium_bp iron_bp "
            "iron_max_bp penalty_bp wash_tonne_cents",
            silica_sand_purity_cents,
        ),
        _calc(
            "feldspar-alkali-premium",
            "Feldspar alkali premium in cents",
            "grams k2o_bp na2o_bp base_bp tonne_cents premium_cents_per_bp iron_bp",
            feldspar_alkali_premium_cents,
        ),
        _calc(
            "kaolin-washed-brightness",
            "Kaolin washed brightness value in cents",
            "crude_grams yield_bp brightness_bp threshold_bp tonne_cents premium_bp "
            "bag_grams bag_cents",
            kaolin_washed_brightness_cents,
        ),
        _calc(
            "bentonite-activation",
            "Bentonite activation value in cents",
            "grams montmorillonite_bp minimum_bp tonne_cents moisture_bp "
            "soda_grams_per_tonne soda_kg_cents",
            bentonite_activation_cents,
        ),
        _calc(
            "perlite-expansion",
            "Perlite expansion value in cents",
            "crude_grams yield_bp grams_per_m3 cubic_metre_cents furnace_hours hour_cents",
            perlite_expansion_cents,
        ),
    )
}
