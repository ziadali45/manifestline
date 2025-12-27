"""Commodity freight calculators: fibres, pulses and grains (part one)."""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def tea_made_outturn_cents(
    green_leaf_grams: int,
    outturn_bp: int,
    tonne_cents: int,
    moisture_bp: int,
    chest_grams: int,
    chest_cents: int,
) -> int:
    """Made tea at green-leaf outturn by started tonne, less moisture, plus chests."""
    _positive("green_leaf_grams", green_leaf_grams)
    _positive("chest_grams", chest_grams)
    _non_negative(tonne_cents=tonne_cents, chest_cents=chest_cents)
    share_bp("outturn share", outturn_bp)
    share_bp("moisture share", moisture_bp)
    made_grams = green_leaf_grams * outturn_bp // FULL_BP
    if made_grams == 0:
        raise refuse("bad_value", "outturn yields no made tea")
    value = ceil_div(made_grams, 1_000_000) * tonne_cents
    chests = ceil_div(made_grams, chest_grams) * chest_cents
    return value - apply_bp(value, moisture_bp) + chests


def sesame_moisture_shrink_cents(
    grams: int,
    moisture_bp: int,
    standard_bp: int,
    tonne_cents: int,
    foreign_bp: int,
    bag_grams: int,
    bag_cents: int,
) -> int:
    """Seed shrunk to standard moisture by started tonne, less foreign matter, plus bags."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _non_negative(tonne_cents=tonne_cents, bag_cents=bag_cents)
    share_bp("moisture share", moisture_bp)
    share_bp("standard share", standard_bp)
    share_bp("foreign matter share", foreign_bp)
    if standard_bp >= FULL_BP:
        raise refuse("bad_value", "standard moisture cannot be the whole seed")
    adjusted = grams * (FULL_BP - moisture_bp) // (FULL_BP - standard_bp)
    value = ceil_div(adjusted, 1_000_000) * tonne_cents
    return value - apply_bp(value, foreign_bp) + ceil_div(adjusted, bag_grams) * bag_cents


def flax_fibre_retting_cents(
    straw_grams: int, fibre_yield_bp: int, fibre_tonne_cents: int, retting_tonne_cents: int
) -> int:
    """Scutched fibre at straw yield by started tonne, less retting per straw tonne."""
    _positive("straw_grams", straw_grams)
    _non_negative(fibre_tonne_cents=fibre_tonne_cents, retting_tonne_cents=retting_tonne_cents)
    share_bp("fibre yield share", fibre_yield_bp)
    fibre_grams = straw_grams * fibre_yield_bp // FULL_BP
    value = ceil_div(fibre_grams, 1_000_000) * fibre_tonne_cents
    net = value - ceil_div(straw_grams, 1_000_000) * retting_tonne_cents
    if net < 0:
        raise refuse("bad_value", "retting charges exceed flax fibre value")
    return net


def hemp_bast_hurd_cents(
    stalk_grams: int,
    bast_bp: int,
    hurd_bp: int,
    bast_tonne_cents: int,
    hurd_tonne_cents: int,
    decortication_tonne_cents: int,
) -> int:
    """Bast fibre and hurd at stalk shares by started tonne, less decortication."""
    _positive("stalk_grams", stalk_grams)
    _non_negative(
        bast_tonne_cents=bast_tonne_cents,
        hurd_tonne_cents=hurd_tonne_cents,
        decortication_tonne_cents=decortication_tonne_cents,
    )
    share_bp("bast share", bast_bp)
    share_bp("hurd share", hurd_bp)
    if bast_bp + hurd_bp > FULL_BP:
        raise refuse("bad_value", "bast and hurd shares exceed the stalk")
    bast = ceil_div(stalk_grams * bast_bp // FULL_BP, 1_000_000) * bast_tonne_cents
    hurd = ceil_div(stalk_grams * hurd_bp // FULL_BP, 1_000_000) * hurd_tonne_cents
    net = bast + hurd - ceil_div(stalk_grams, 1_000_000) * decortication_tonne_cents
    if net < 0:
        raise refuse("bad_value", "decortication charges exceed hemp product value")
    return net


def sisal_leaf_fibre_cents(
    leaf_grams: int,
    fibre_bp: int,
    fibre_tonne_cents: int,
    drying_bp: int,
    bale_grams: int,
    bale_cents: int,
) -> int:
    """Decorticated fibre at leaf share by started tonne, less drying, plus bales."""
    _positive("leaf_grams", leaf_grams)
    _positive("bale_grams", bale_grams)
    _non_negative(fibre_tonne_cents=fibre_tonne_cents, bale_cents=bale_cents)
    share_bp("fibre share", fibre_bp)
    share_bp("drying share", drying_bp)
    fibre_grams = leaf_grams * fibre_bp // FULL_BP
    if fibre_grams == 0:
        raise refuse("bad_value", "leaf yields no sisal fibre")
    value = ceil_div(fibre_grams, 1_000_000) * fibre_tonne_cents
    return value - apply_bp(value, drying_bp) + ceil_div(fibre_grams, bale_grams) * bale_cents


def coir_fibre_pith_cents(
    husk_grams: int,
    fibre_bp: int,
    pith_bp: int,
    fibre_tonne_cents: int,
    block_grams: int,
    block_cents: int,
) -> int:
    """Coir fibre by started tonne plus compressed pith blocks by started block."""
    _positive("husk_grams", husk_grams)
    _positive("block_grams", block_grams)
    _non_negative(fibre_tonne_cents=fibre_tonne_cents, block_cents=block_cents)
    share_bp("fibre share", fibre_bp)
    share_bp("pith share", pith_bp)
    if fibre_bp + pith_bp > FULL_BP:
        raise refuse("bad_value", "fibre and pith shares exceed the husk")
    fibre = ceil_div(husk_grams * fibre_bp // FULL_BP, 1_000_000) * fibre_tonne_cents
    blocks = ceil_div(husk_grams * pith_bp // FULL_BP, block_grams) * block_cents
    return fibre + blocks


def ramie_degummed_cents(
    stalk_grams: int, degummed_yield_bp: int, tonne_cents: int, degumming_tonne_cents: int
) -> int:
    """Degummed fibre at stalk yield by started tonne, less degumming per stalk tonne."""
    _positive("stalk_grams", stalk_grams)
    _non_negative(tonne_cents=tonne_cents, degumming_tonne_cents=degumming_tonne_cents)
    share_bp("degummed yield share", degummed_yield_bp)
    fibre_grams = stalk_grams * degummed_yield_bp // FULL_BP
    value = ceil_div(fibre_grams, 1_000_000) * tonne_cents
    net = value - ceil_div(stalk_grams, 1_000_000) * degumming_tonne_cents
    if net < 0:
        raise refuse("bad_value", "degumming charges exceed ramie fibre value")
    return net


def quinoa_saponin_wash_cents(
    grams: int,
    moisture_bp: int,
    standard_bp: int,
    wash_loss_bp: int,
    tonne_cents: int,
    bag_grams: int,
    bag_cents: int,
) -> int:
    """Seed shrunk to standard moisture, saponin wash loss, by tonne plus bags."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _non_negative(tonne_cents=tonne_cents, bag_cents=bag_cents)
    share_bp("moisture share", moisture_bp)
    share_bp("standard share", standard_bp)
    share_bp("wash loss share", wash_loss_bp)
    if standard_bp >= FULL_BP:
        raise refuse("bad_value", "standard moisture cannot be the whole seed")
    adjusted = grams * (FULL_BP - moisture_bp) // (FULL_BP - standard_bp)
    washed = adjusted * (FULL_BP - wash_loss_bp) // FULL_BP
    value = ceil_div(washed, 1_000_000) * tonne_cents
    return value + ceil_div(washed, bag_grams) * bag_cents


def lentil_split_yield_cents(
    grams: int,
    split_yield_bp: int,
    split_tonne_cents: int,
    hull_bp: int,
    hull_tonne_cents: int,
    milling_tonne_cents: int,
) -> int:
    """Split lentils and hull credit by started tonne, less milling per input tonne."""
    _positive("grams", grams)
    _non_negative(
        split_tonne_cents=split_tonne_cents,
        hull_tonne_cents=hull_tonne_cents,
        milling_tonne_cents=milling_tonne_cents,
    )
    share_bp("split yield share", split_yield_bp)
    share_bp("hull share", hull_bp)
    if split_yield_bp + hull_bp > FULL_BP:
        raise refuse("bad_value", "split and hull shares exceed the lentils")
    split = ceil_div(grams * split_yield_bp // FULL_BP, 1_000_000) * split_tonne_cents
    hull = ceil_div(grams * hull_bp // FULL_BP, 1_000_000) * hull_tonne_cents
    net = split + hull - ceil_div(grams, 1_000_000) * milling_tonne_cents
    if net < 0:
        raise refuse("bad_value", "milling charges exceed split lentil value")
    return net


def chickpea_calibre_premium_cents(
    grams: int,
    tonne_cents: int,
    premium_bp: int,
    count_per_100g: int,
    threshold: int,
    moisture_bp: int,
    bag_grams: int,
    bag_cents: int,
) -> int:
    """Kabuli by started tonne, calibre premium at seed count, less moisture, plus bags."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _positive("count_per_100g", count_per_100g)
    _positive("threshold", threshold)
    _non_negative(tonne_cents=tonne_cents, bag_cents=bag_cents)
    share_bp("premium share", premium_bp)
    share_bp("moisture share", moisture_bp)
    value = ceil_div(grams, 1_000_000) * tonne_cents
    premium = apply_bp(value, premium_bp) if count_per_100g <= threshold else 0
    return value + premium - apply_bp(value, moisture_bp) + ceil_div(grams, bag_grams) * bag_cents


def soybean_crush_cents(
    grams: int,
    oil_bp: int,
    meal_bp: int,
    oil_tonne_cents: int,
    meal_tonne_cents: int,
    crush_tonne_cents: int,
) -> int:
    """Crushed oil and meal at bean shares by started tonne, less crush per bean tonne."""
    _positive("grams", grams)
    _non_negative(
        oil_tonne_cents=oil_tonne_cents,
        meal_tonne_cents=meal_tonne_cents,
        crush_tonne_cents=crush_tonne_cents,
    )
    share_bp("oil share", oil_bp)
    share_bp("meal share", meal_bp)
    if oil_bp + meal_bp > FULL_BP:
        raise refuse("bad_value", "oil and meal shares exceed the beans")
    oil = ceil_div(grams * oil_bp // FULL_BP, 1_000_000) * oil_tonne_cents
    meal = ceil_div(grams * meal_bp // FULL_BP, 1_000_000) * meal_tonne_cents
    net = oil + meal - ceil_div(grams, 1_000_000) * crush_tonne_cents
    if net < 0:
        raise refuse("bad_value", "crush charges exceed soybean product value")
    return net


def maize_drying_shrink_cents(
    grams: int,
    moisture_bp: int,
    standard_bp: int,
    tonne_cents: int,
    drying_cents_per_tonne_point: int,
) -> int:
    """Grain shrunk to standard moisture by started tonne, less drying per point over."""
    _positive("grams", grams)
    _non_negative(
        tonne_cents=tonne_cents,
        drying_cents_per_tonne_point=drying_cents_per_tonne_point,
    )
    share_bp("moisture share", moisture_bp)
    share_bp("standard share", standard_bp)
    if standard_bp >= FULL_BP:
        raise refuse("bad_value", "standard moisture cannot be the whole grain")
    adjusted = grams * (FULL_BP - moisture_bp) // (FULL_BP - standard_bp)
    value = ceil_div(adjusted, 1_000_000) * tonne_cents
    points = ceil_div(max(moisture_bp - standard_bp, 0), 100)
    drying = ceil_div(grams, 1_000_000) * points * drying_cents_per_tonne_point
    net = value - drying
    if net < 0:
        raise refuse("bad_value", "drying charges exceed maize value")
    return net


def sorghum_tannin_discount_cents(
    grams: int,
    tonne_cents: int,
    tannin_bp: int,
    threshold_bp: int,
    discount_bp: int,
    foreign_bp: int,
    wagon_grams: int,
    wagon_cents: int,
) -> int:
    """Grain by started tonne, tannin discount over threshold, foreign matter, wagons."""
    _positive("grams", grams)
    _positive("wagon_grams", wagon_grams)
    _non_negative(tonne_cents=tonne_cents, wagon_cents=wagon_cents)
    share_bp("tannin share", tannin_bp)
    share_bp("threshold share", threshold_bp)
    share_bp("discount share", discount_bp)
    share_bp("foreign matter share", foreign_bp)
    if discount_bp + foreign_bp > FULL_BP:
        raise refuse("bad_value", "discounts cannot exceed the sorghum value")
    value = ceil_div(grams, 1_000_000) * tonne_cents
    discount = apply_bp(value, discount_bp) if tannin_bp > threshold_bp else 0
    wagons = ceil_div(grams, wagon_grams) * wagon_cents
    return value - discount - apply_bp(value, foreign_bp) + wagons


def millet_dehull_cents(
    grams: int,
    hulled_yield_bp: int,
    hulled_tonne_cents: int,
    bran_bp: int,
    bran_tonne_cents: int,
    milling_tonne_cents: int,
) -> int:
    """Hulled millet and bran credit by started tonne, less milling per input tonne."""
    _positive("grams", grams)
    _non_negative(
        hulled_tonne_cents=hulled_tonne_cents,
        bran_tonne_cents=bran_tonne_cents,
        milling_tonne_cents=milling_tonne_cents,
    )
    share_bp("hulled yield share", hulled_yield_bp)
    share_bp("bran share", bran_bp)
    if hulled_yield_bp + bran_bp > FULL_BP:
        raise refuse("bad_value", "hulled and bran shares exceed the millet")
    hulled = ceil_div(grams * hulled_yield_bp // FULL_BP, 1_000_000) * hulled_tonne_cents
    bran = ceil_div(grams * bran_bp // FULL_BP, 1_000_000) * bran_tonne_cents
    net = hulled + bran - ceil_div(grams, 1_000_000) * milling_tonne_cents
    if net < 0:
        raise refuse("bad_value", "milling charges exceed hulled millet value")
    return net


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "tea-made-outturn",
            "Tea made-tea outturn value in cents",
            "green_leaf_grams outturn_bp tonne_cents moisture_bp chest_grams chest_cents",
            tea_made_outturn_cents,
        ),
        _calc(
            "sesame-moisture-shrink",
            "Sesame moisture shrink value in cents",
            "grams moisture_bp standard_bp tonne_cents foreign_bp bag_grams bag_cents",
            sesame_moisture_shrink_cents,
        ),
        _calc(
            "flax-fibre-retting",
            "Flax fibre retting value in cents",
            "straw_grams fibre_yield_bp fibre_tonne_cents retting_tonne_cents",
            flax_fibre_retting_cents,
        ),
        _calc(
            "hemp-bast-hurd",
            "Hemp bast and hurd value in cents",
            "stalk_grams bast_bp hurd_bp bast_tonne_cents hurd_tonne_cents "
            "decortication_tonne_cents",
            hemp_bast_hurd_cents,
        ),
        _calc(
            "sisal-leaf-fibre",
            "Sisal leaf fibre value in cents",
            "leaf_grams fibre_bp fibre_tonne_cents drying_bp bale_grams bale_cents",
            sisal_leaf_fibre_cents,
        ),
        _calc(
            "coir-fibre-pith",
            "Coir fibre and pith block value in cents",
            "husk_grams fibre_bp pith_bp fibre_tonne_cents block_grams block_cents",
            coir_fibre_pith_cents,
        ),
        _calc(
            "ramie-degummed",
            "Ramie degummed fibre value in cents",
            "stalk_grams degummed_yield_bp tonne_cents degumming_tonne_cents",
            ramie_degummed_cents,
        ),
        _calc(
            "quinoa-saponin-wash",
            "Quinoa saponin wash value in cents",
            "grams moisture_bp standard_bp wash_loss_bp tonne_cents bag_grams bag_cents",
            quinoa_saponin_wash_cents,
        ),
        _calc(
            "lentil-split-yield",
            "Lentil split yield value in cents",
            "grams split_yield_bp split_tonne_cents hull_bp hull_tonne_cents milling_tonne_cents",
            lentil_split_yield_cents,
        ),
        _calc(
            "chickpea-calibre-premium",
            "Chickpea calibre premium in cents",
            "grams tonne_cents premium_bp count_per_100g threshold moisture_bp bag_grams bag_cents",
            chickpea_calibre_premium_cents,
        ),
        _calc(
            "soybean-crush",
            "Soybean crush value in cents",
            "grams oil_bp meal_bp oil_tonne_cents meal_tonne_cents crush_tonne_cents",
            soybean_crush_cents,
        ),
        _calc(
            "maize-drying-shrink",
            "Maize drying shrink value in cents",
            "grams moisture_bp standard_bp tonne_cents drying_cents_per_tonne_point",
            maize_drying_shrink_cents,
        ),
        _calc(
            "sorghum-tannin-discount",
            "Sorghum tannin discount in cents",
            "grams tonne_cents tannin_bp threshold_bp discount_bp foreign_bp "
            "wagon_grams wagon_cents",
            sorghum_tannin_discount_cents,
        ),
        _calc(
            "millet-dehull",
            "Millet dehulling value in cents",
            "grams hulled_yield_bp hulled_tonne_cents bran_bp bran_tonne_cents milling_tonne_cents",
            millet_dehull_cents,
        ),
    )
}
