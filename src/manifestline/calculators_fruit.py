"""Fruit freight calculators: banana through berry."""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def banana_cluster_packout_cents(
    bunch_grams: int,
    packout_bp: int,
    tonne_cents: int,
    reject_bp: int,
    carton_grams: int,
    carton_cents: int,
) -> int:
    """Packed clusters at bunch packout by started tonne, less rejects, plus cartons."""
    _positive("bunch_grams", bunch_grams)
    _positive("carton_grams", carton_grams)
    _non_negative(tonne_cents=tonne_cents, carton_cents=carton_cents)
    share_bp("packout share", packout_bp)
    share_bp("reject share", reject_bp)
    packed_grams = bunch_grams * packout_bp // FULL_BP
    if packed_grams == 0:
        raise refuse("bad_value", "packout yields no packed banana clusters")
    value = ceil_div(packed_grams, 1_000_000) * tonne_cents
    cartons = ceil_div(packed_grams, carton_grams) * carton_cents
    return value - apply_bp(value, reject_bp) + cartons


def citrus_juice_yield_cents(
    fruit_grams: int,
    juice_bp: int,
    juice_tonne_cents: int,
    peel_bp: int,
    peel_tonne_cents: int,
    waxing_tonne_cents: int,
) -> int:
    """Juice and peel at fruit shares by started tonne, less waxing per fruit tonne."""
    _positive("fruit_grams", fruit_grams)
    _non_negative(
        juice_tonne_cents=juice_tonne_cents,
        peel_tonne_cents=peel_tonne_cents,
        waxing_tonne_cents=waxing_tonne_cents,
    )
    share_bp("juice share", juice_bp)
    share_bp("peel share", peel_bp)
    if juice_bp + peel_bp > FULL_BP:
        raise refuse("bad_value", "juice and peel shares exceed the citrus fruit")
    juice = ceil_div(fruit_grams * juice_bp // FULL_BP, 1_000_000) * juice_tonne_cents
    peel = ceil_div(fruit_grams * peel_bp // FULL_BP, 1_000_000) * peel_tonne_cents
    net = juice + peel - ceil_div(fruit_grams, 1_000_000) * waxing_tonne_cents
    if net < 0:
        raise refuse("bad_value", "waxing charges exceed citrus product value")
    return net


def avocado_dry_matter_premium_cents(
    grams: int,
    tonne_cents: int,
    dry_matter_bp: int,
    threshold_bp: int,
    premium_bp: int,
    tray_grams: int,
    tray_cents: int,
) -> int:
    """Fruit by started tonne plus dry-matter premium over threshold, plus trays."""
    _positive("grams", grams)
    _positive("tray_grams", tray_grams)
    _non_negative(tonne_cents=tonne_cents, tray_cents=tray_cents)
    share_bp("dry matter share", dry_matter_bp)
    share_bp("dry matter threshold", threshold_bp)
    share_bp("premium share", premium_bp)
    if dry_matter_bp < threshold_bp:
        raise refuse("bad_value", "dry matter is below the avocado export minimum")
    value = ceil_div(grams, 1_000_000) * tonne_cents
    trays = ceil_div(grams, tray_grams) * tray_cents
    return value + apply_bp(value, premium_bp) + trays


def mango_hot_water_cents(
    grams: int,
    shrink_bp: int,
    tonne_cents: int,
    treatment_tonne_cents: int,
    carton_grams: int,
    carton_cents: int,
) -> int:
    """Treated fruit after shrink by started tonne, less treatment, plus cartons."""
    _positive("grams", grams)
    _positive("carton_grams", carton_grams)
    _non_negative(
        tonne_cents=tonne_cents,
        treatment_tonne_cents=treatment_tonne_cents,
        carton_cents=carton_cents,
    )
    share_bp("shrink share", shrink_bp)
    treated_grams = grams * (FULL_BP - shrink_bp) // FULL_BP
    if treated_grams == 0:
        raise refuse("bad_value", "hot water shrink leaves no mango fruit")
    value = ceil_div(treated_grams, 1_000_000) * tonne_cents
    net = value - ceil_div(grams, 1_000_000) * treatment_tonne_cents
    if net < 0:
        raise refuse("bad_value", "treatment charges exceed mango fruit value")
    return net + ceil_div(treated_grams, carton_grams) * carton_cents


def pineapple_crown_trim_cents(
    fruit_grams: int, crown_bp: int, tonne_cents: int, trimming_tonne_cents: int
) -> int:
    """Crownless fruit at crown share by started tonne, less trimming per fruit tonne."""
    _positive("fruit_grams", fruit_grams)
    _non_negative(tonne_cents=tonne_cents, trimming_tonne_cents=trimming_tonne_cents)
    share_bp("crown share", crown_bp)
    trimmed_grams = fruit_grams * (FULL_BP - crown_bp) // FULL_BP
    if trimmed_grams == 0:
        raise refuse("bad_value", "crown share leaves no pineapple fruit")
    value = ceil_div(trimmed_grams, 1_000_000) * tonne_cents
    net = value - ceil_div(fruit_grams, 1_000_000) * trimming_tonne_cents
    if net < 0:
        raise refuse("bad_value", "trimming charges exceed pineapple fruit value")
    return net


def grape_bunch_packout_cents(
    bunch_grams: int,
    packout_bp: int,
    tonne_cents: int,
    shatter_bp: int,
    carton_grams: int,
    carton_cents: int,
) -> int:
    """Packed bunches at packout by started tonne, less shatter, plus cartons."""
    _positive("bunch_grams", bunch_grams)
    _positive("carton_grams", carton_grams)
    _non_negative(tonne_cents=tonne_cents, carton_cents=carton_cents)
    share_bp("packout share", packout_bp)
    share_bp("shatter share", shatter_bp)
    packed_grams = bunch_grams * packout_bp // FULL_BP
    if packed_grams == 0:
        raise refuse("bad_value", "packout yields no packed grape bunches")
    value = ceil_div(packed_grams, 1_000_000) * tonne_cents
    cartons = ceil_div(packed_grams, carton_grams) * carton_cents
    return value - apply_bp(value, shatter_bp) + cartons


def berry_precool_cents(
    grams: int,
    mould_bp: int,
    tonne_cents: int,
    precooling_tonne_cents: int,
    punnet_grams: int,
    punnet_cents: int,
) -> int:
    """Sound berries after mould by started tonne, less precooling, plus punnets."""
    _positive("grams", grams)
    _positive("punnet_grams", punnet_grams)
    _non_negative(
        tonne_cents=tonne_cents,
        precooling_tonne_cents=precooling_tonne_cents,
        punnet_cents=punnet_cents,
    )
    share_bp("mould share", mould_bp)
    sound_grams = grams * (FULL_BP - mould_bp) // FULL_BP
    if sound_grams == 0:
        raise refuse("bad_value", "mould share leaves no sound berries")
    value = ceil_div(sound_grams, 1_000_000) * tonne_cents
    net = value - ceil_div(grams, 1_000_000) * precooling_tonne_cents
    if net < 0:
        raise refuse("bad_value", "precooling charges exceed berry fruit value")
    return net + ceil_div(sound_grams, punnet_grams) * punnet_cents


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "banana-cluster-packout",
            "Banana cluster packout value in cents",
            "bunch_grams packout_bp tonne_cents reject_bp carton_grams carton_cents",
            banana_cluster_packout_cents,
        ),
        _calc(
            "citrus-juice-yield",
            "Citrus juice and peel yield value in cents",
            "fruit_grams juice_bp juice_tonne_cents peel_bp peel_tonne_cents waxing_tonne_cents",
            citrus_juice_yield_cents,
        ),
        _calc(
            "avocado-dry-matter-premium",
            "Avocado dry matter premium value in cents",
            "grams tonne_cents dry_matter_bp threshold_bp premium_bp tray_grams tray_cents",
            avocado_dry_matter_premium_cents,
        ),
        _calc(
            "mango-hot-water",
            "Mango hot water treatment value in cents",
            "grams shrink_bp tonne_cents treatment_tonne_cents carton_grams carton_cents",
            mango_hot_water_cents,
        ),
        _calc(
            "pineapple-crown-trim",
            "Pineapple crown trimming value in cents",
            "fruit_grams crown_bp tonne_cents trimming_tonne_cents",
            pineapple_crown_trim_cents,
        ),
        _calc(
            "grape-bunch-packout",
            "Grape bunch packout value in cents",
            "bunch_grams packout_bp tonne_cents shatter_bp carton_grams carton_cents",
            grape_bunch_packout_cents,
        ),
        _calc(
            "berry-precool",
            "Berry precooling value in cents",
            "grams mould_bp tonne_cents precooling_tonne_cents punnet_grams punnet_cents",
            berry_precool_cents,
        ),
    )
}
