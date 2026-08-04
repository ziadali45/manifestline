"""Commodity freight calculators: iron ore export through ethanol."""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def iron_ore_export_grade_freight_cents(
    ore_grams: int,
    iron_bp: int,
    reference_bp: int,
    tonne_cents: int,
    moisture_bp: int,
    wagon_grams: int,
    wagon_cents: int,
) -> int:
    """Ore scaled to reference iron grade by started tonne, less moisture, plus wagons."""
    _positive("ore_grams", ore_grams)
    _positive("reference_bp", reference_bp)
    _positive("wagon_grams", wagon_grams)
    _non_negative(tonne_cents=tonne_cents, wagon_cents=wagon_cents)
    share_bp("iron share", iron_bp)
    share_bp("reference iron share", reference_bp)
    share_bp("moisture share", moisture_bp)
    adjusted = ore_grams * iron_bp // reference_bp
    if adjusted == 0:
        raise refuse("bad_value", "iron grade yields no payable ore")
    value = ceil_div(adjusted, 1_000_000) * tonne_cents
    return value - apply_bp(value, moisture_bp) + ceil_div(ore_grams, wagon_grams) * wagon_cents


def bauxite_available_alumina_cents(
    ore_grams: int,
    alumina_bp: int,
    silica_bp: int,
    tonne_cents: int,
    washing_bp: int,
    barge_grams: int,
    barge_cents: int,
) -> int:
    """Available alumina net of reactive silica by started tonne, less washing, plus barges."""
    _positive("ore_grams", ore_grams)
    _positive("barge_grams", barge_grams)
    _non_negative(tonne_cents=tonne_cents, barge_cents=barge_cents)
    share_bp("available alumina share", alumina_bp)
    share_bp("reactive silica share", silica_bp)
    share_bp("washing share", washing_bp)
    if silica_bp >= alumina_bp:
        raise refuse("bad_value", "reactive silica consumes the available alumina")
    gross = ceil_div(ore_grams, 1_000_000) * tonne_cents
    value = apply_bp(gross, alumina_bp - silica_bp)
    return value - apply_bp(value, washing_bp) + ceil_div(ore_grams, barge_grams) * barge_cents


def alumina_calcination_freight_cents(
    hydrate_grams: int,
    yield_bp: int,
    tonne_cents: int,
    soda_bp: int,
    soda_limit_bp: int,
    bag_grams: int,
    bag_cents: int,
) -> int:
    """Calcined alumina at hydrate yield by started tonne, plus big bags."""
    _positive("hydrate_grams", hydrate_grams)
    _positive("bag_grams", bag_grams)
    _non_negative(tonne_cents=tonne_cents, bag_cents=bag_cents)
    share_bp("calcination yield share", yield_bp)
    share_bp("soda share", soda_bp)
    share_bp("soda limit share", soda_limit_bp)
    if soda_bp > soda_limit_bp:
        raise refuse("bad_value", "soda content exceeds the calcined alumina limit")
    calcined = hydrate_grams * yield_bp // FULL_BP
    if calcined == 0:
        raise refuse("bad_value", "hydrate yields no calcined alumina")
    value = ceil_div(calcined, 1_000_000) * tonne_cents
    return value + ceil_div(calcined, bag_grams) * bag_cents


def urea_granule_premium_cents(
    urea_grams: int,
    tonne_cents: int,
    premium_bp: int,
    granule_bp: int,
    threshold_bp: int,
    moisture_bp: int,
    pallet_grams: int,
    pallet_cents: int,
) -> int:
    """Granular urea by started tonne with size premium, less moisture, plus pallets."""
    _positive("urea_grams", urea_grams)
    _positive("pallet_grams", pallet_grams)
    _non_negative(tonne_cents=tonne_cents, pallet_cents=pallet_cents)
    share_bp("granule premium share", premium_bp)
    share_bp("granule share", granule_bp)
    share_bp("granule threshold share", threshold_bp)
    share_bp("moisture share", moisture_bp)
    if threshold_bp == 0:
        raise refuse("bad_value", "granule threshold cannot be zero")
    value = ceil_div(urea_grams, 1_000_000) * tonne_cents
    if granule_bp >= threshold_bp:
        value += apply_bp(value, premium_bp)
    return value - apply_bp(value, moisture_bp) + ceil_div(urea_grams, pallet_grams) * pallet_cents


def sulphur_degassing_freight_cents(
    sulphur_grams: int,
    purity_bp: int,
    tonne_cents: int,
    degassing_tonne_cents: int,
    hopper_grams: int,
    hopper_cents: int,
) -> int:
    """Formed sulphur at purity by started tonne, less degassing, plus hoppers."""
    _positive("sulphur_grams", sulphur_grams)
    _positive("hopper_grams", hopper_grams)
    _non_negative(
        tonne_cents=tonne_cents,
        degassing_tonne_cents=degassing_tonne_cents,
        hopper_cents=hopper_cents,
    )
    share_bp("sulphur purity share", purity_bp)
    tonnes = ceil_div(sulphur_grams, 1_000_000)
    value = apply_bp(tonnes * tonne_cents, purity_bp)
    net = value - tonnes * degassing_tonne_cents
    if net < 0:
        raise refuse("bad_value", "degassing charges exceed sulphur value")
    return net + ceil_div(sulphur_grams, hopper_grams) * hopper_cents


def bitumen_heated_drum_cents(
    bitumen_grams: int,
    tonne_cents: int,
    heating_bp: int,
    polymer_bp: int,
    polymer_tonne_cents: int,
    drum_grams: int,
    drum_cents: int,
) -> int:
    """Heated bitumen by started tonne with polymer premium, plus drums."""
    _positive("bitumen_grams", bitumen_grams)
    _positive("drum_grams", drum_grams)
    _non_negative(
        tonne_cents=tonne_cents,
        polymer_tonne_cents=polymer_tonne_cents,
        drum_cents=drum_cents,
    )
    share_bp("heating surcharge share", heating_bp)
    share_bp("polymer share", polymer_bp)
    if heating_bp + polymer_bp > FULL_BP:
        raise refuse("bad_value", "heating and polymer shares exceed the bitumen")
    tonnes = ceil_div(bitumen_grams, 1_000_000)
    value = tonnes * tonne_cents
    polymer = apply_bp(tonnes * polymer_tonne_cents, polymer_bp)
    return (
        value
        + apply_bp(value, heating_bp)
        + polymer
        + ceil_div(bitumen_grams, drum_grams) * drum_cents
    )


def ethanol_denatured_freight_cents(
    ethanol_grams: int,
    purity_bp: int,
    water_bp: int,
    tonne_cents: int,
    denaturant_bp: int,
    tank_grams: int,
    tank_cents: int,
) -> int:
    """Denatured ethanol at purity by started tonne, less water, plus tanks."""
    _positive("ethanol_grams", ethanol_grams)
    _positive("tank_grams", tank_grams)
    _non_negative(tonne_cents=tonne_cents, tank_cents=tank_cents)
    share_bp("ethanol purity share", purity_bp)
    share_bp("water share", water_bp)
    share_bp("denaturant share", denaturant_bp)
    if purity_bp + water_bp > FULL_BP:
        raise refuse("bad_value", "purity and water shares exceed the ethanol")
    denatured = ethanol_grams * (FULL_BP + denaturant_bp) // FULL_BP
    value = apply_bp(ceil_div(denatured, 1_000_000) * tonne_cents, purity_bp)
    return value - apply_bp(value, water_bp) + ceil_div(denatured, tank_grams) * tank_cents


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "iron-ore-export-grade-freight",
            "Iron ore export grade freight in cents",
            "ore_grams iron_bp reference_bp tonne_cents moisture_bp wagon_grams wagon_cents",
            iron_ore_export_grade_freight_cents,
        ),
        _calc(
            "bauxite-available-alumina",
            "Bauxite available alumina value in cents",
            "ore_grams alumina_bp silica_bp tonne_cents washing_bp barge_grams barge_cents",
            bauxite_available_alumina_cents,
        ),
        _calc(
            "alumina-calcination-freight",
            "Alumina calcination freight in cents",
            "hydrate_grams yield_bp tonne_cents soda_bp soda_limit_bp bag_grams bag_cents",
            alumina_calcination_freight_cents,
        ),
        _calc(
            "urea-granule-premium",
            "Urea granule premium value in cents",
            "urea_grams tonne_cents premium_bp granule_bp threshold_bp moisture_bp "
            "pallet_grams pallet_cents",
            urea_granule_premium_cents,
        ),
        _calc(
            "sulphur-degassing-freight",
            "Sulphur degassing freight in cents",
            "sulphur_grams purity_bp tonne_cents degassing_tonne_cents hopper_grams hopper_cents",
            sulphur_degassing_freight_cents,
        ),
        _calc(
            "bitumen-heated-drum",
            "Bitumen heated drum value in cents",
            "bitumen_grams tonne_cents heating_bp polymer_bp polymer_tonne_cents "
            "drum_grams drum_cents",
            bitumen_heated_drum_cents,
        ),
        _calc(
            "ethanol-denatured-freight",
            "Ethanol denatured freight in cents",
            "ethanol_grams purity_bp water_bp tonne_cents denaturant_bp tank_grams tank_cents",
            ethanol_denatured_freight_cents,
        ),
    )
}
