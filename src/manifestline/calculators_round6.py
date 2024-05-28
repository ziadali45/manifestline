"""Round-six freight calculators: energy, bulk and sensitive cargo.

Integer cents, basis points, grams and millimetres throughout. Billable
quantities round up, allowances round through ``apply_bp``.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def _ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def _share_bp(name: str, bp: int) -> None:
    if bp < 0 or bp > FULL_BP:
        raise refuse("bad_value", f"{name} cannot exceed 100%")


def offshore_wind_install_cents(
    turbines: int, lift_cents: int, vessel_days: int, day_cents: int, weather_bp: int
) -> int:
    """Turbine lifts plus installation-vessel days net of weather standby."""
    _positive("turbines", turbines)
    _positive("vessel_days", vessel_days)
    _non_negative(lift_cents=lift_cents, day_cents=day_cents)
    _share_bp("weather standby share", weather_bp)
    vessel = vessel_days * day_cents
    return turbines * lift_cents + vessel - apply_bp(vessel, weather_bp)


def subsea_cable_lay_cents(
    length_mm: int, km_cents: int, burial_bp: int, splices: int, splice_cents: int
) -> int:
    """Cable lay by started kilometre, burial share, and joint splices."""
    _positive("length_mm", length_mm)
    _non_negative(km_cents=km_cents, splices=splices, splice_cents=splice_cents)
    _share_bp("burial share", burial_bp)
    lay = _ceil_div(length_mm, 1_000_000) * km_cents
    return lay + apply_bp(lay, burial_bp) + splices * splice_cents


def canal_transit_toll_cents(
    tonnage_t: int, tonne_cents: int, beam_mm: int, free_beam_mm: int, excess_cents: int
) -> int:
    """Canal toll by tonnage plus beam over the free width, per 100 mm."""
    _positive("tonnage_t", tonnage_t)
    _positive("beam_mm", beam_mm)
    _non_negative(tonne_cents=tonne_cents, free_beam_mm=free_beam_mm, excess_cents=excess_cents)
    excess_units = _ceil_div(max(beam_mm - free_beam_mm, 0), 100)
    return tonnage_t * tonne_cents + excess_units * excess_cents


def polar_ice_escort_cents(
    kilometres: int, km_cents: int, ice_bp: int, escort_days: int, day_cents: int
) -> int:
    """Polar passage by kilometre with an ice-class share and icebreaker."""
    _positive("kilometres", kilometres)
    _non_negative(km_cents=km_cents, escort_days=escort_days, day_cents=day_cents)
    _share_bp("ice share", ice_bp)
    passage = kilometres * km_cents
    return passage + apply_bp(passage, ice_bp) + escort_days * day_cents


def livestock_voyage_cents(
    head: int, pen_cents: int, fodder_grams: int, tonne_cents: int, vet_cents: int
) -> int:
    """Livestock pens plus fodder by started tonne and the vet attendance."""
    _positive("head", head)
    _non_negative(
        pen_cents=pen_cents, fodder_grams=fodder_grams, tonne_cents=tonne_cents, vet_cents=vet_cents
    )
    fodder = _ceil_div(fodder_grams, 1_000_000) * tonne_cents
    return head * pen_cents + fodder + vet_cents


def fertilizer_bagging_cents(grams: int, bag_grams: int, bag_cents: int, caking_bp: int) -> int:
    """Fertilizer by started bag, net of the caked-goods allowance."""
    _positive("grams", grams)
    _positive("bag_grams", bag_grams)
    _non_negative(bag_cents=bag_cents)
    _share_bp("caking share", caking_bp)
    gross = _ceil_div(grams, bag_grams) * bag_cents
    return gross - apply_bp(gross, caking_bp)


def sugar_bulk_storage_cents(grams: int, tonne_cents: int, weeks: int, week_cents: int) -> int:
    """Raw sugar by started tonne plus weekly storage on the same tonnage."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, weeks=weeks, week_cents=week_cents)
    tonnes = _ceil_div(grams, 1_000_000)
    return tonnes * tonne_cents + tonnes * weeks * week_cents


def plastic_resin_silo_cents(
    grams: int, kg_cents: int, silo_days: int, day_cents: int, contamination_bp: int
) -> int:
    """Resin by started kilogram net of contamination, plus silo days."""
    _positive("grams", grams)
    _non_negative(kg_cents=kg_cents, silo_days=silo_days, day_cents=day_cents)
    _share_bp("contamination share", contamination_bp)
    gross = _ceil_div(grams, 1000) * kg_cents
    return gross - apply_bp(gross, contamination_bp) + silo_days * day_cents


def tyre_stack_cents(
    tyres: int, tyre_cents: int, oversize: int, oversize_cents: int, disposal_bp: int
) -> int:
    """Tyres and oversize units carrying the end-of-life disposal levy."""
    _positive("tyres", tyres)
    _non_negative(tyre_cents=tyre_cents, oversize=oversize, oversize_cents=oversize_cents)
    _share_bp("disposal levy", disposal_bp)
    if oversize > tyres:
        raise refuse("bad_value", "oversize tyres cannot exceed total tyres")
    base = tyres * tyre_cents + oversize * oversize_cents
    return base + apply_bp(base, disposal_bp)


def equine_air_stall_cents(
    horses: int,
    stall_cents: int,
    grooms: int,
    days: int,
    groom_day_cents: int,
    quarantine_bp: int,
) -> int:
    """Air stalls and groom days, quarantine share on the stall freight."""
    _positive("horses", horses)
    _positive("days", days)
    _non_negative(stall_cents=stall_cents, grooms=grooms, groom_day_cents=groom_day_cents)
    _share_bp("quarantine share", quarantine_bp)
    stalls = horses * stall_cents
    return stalls + grooms * days * groom_day_cents + apply_bp(stalls, quarantine_bp)


def floriculture_cold_chain_cents(
    stems: int, stem_cents: int, precool_hours: int, hour_cents: int, shrink_bp: int
) -> int:
    """Cut stems net of shrink, plus pre-cooling by the hour."""
    _positive("stems", stems)
    _non_negative(stem_cents=stem_cents, precool_hours=precool_hours, hour_cents=hour_cents)
    _share_bp("shrink share", shrink_bp)
    gross = stems * stem_cents
    return gross - apply_bp(gross, shrink_bp) + precool_hours * hour_cents


def seafood_reefer_cents(
    cartons: int, carton_cents: int, frozen_cartons: int, frozen_bp: int, ice_cents: int
) -> int:
    """Seafood cartons, frozen share uplift, and flake-ice replenishment."""
    _positive("cartons", cartons)
    _non_negative(carton_cents=carton_cents, frozen_cartons=frozen_cartons, ice_cents=ice_cents)
    _share_bp("frozen uplift", frozen_bp)
    if frozen_cartons > cartons:
        raise refuse("bad_value", "frozen cartons cannot exceed total cartons")
    frozen = frozen_cartons * carton_cents
    return cartons * carton_cents + apply_bp(frozen, frozen_bp) + ice_cents


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "offshore-wind-install",
            "Offshore wind installation in cents",
            "turbines lift_cents vessel_days day_cents weather_bp",
            offshore_wind_install_cents,
        ),
        _calc(
            "subsea-cable-lay",
            "Subsea cable lay in cents",
            "length_mm km_cents burial_bp splices splice_cents",
            subsea_cable_lay_cents,
        ),
        _calc(
            "canal-transit-toll",
            "Canal transit toll in cents",
            "tonnage_t tonne_cents beam_mm free_beam_mm excess_cents",
            canal_transit_toll_cents,
        ),
        _calc(
            "polar-ice-escort",
            "Polar ice escort in cents",
            "kilometres km_cents ice_bp escort_days day_cents",
            polar_ice_escort_cents,
        ),
        _calc(
            "livestock-voyage-feed",
            "Livestock voyage and feed in cents",
            "head pen_cents fodder_grams tonne_cents vet_cents",
            livestock_voyage_cents,
        ),
        _calc(
            "fertilizer-bagging",
            "Fertilizer bagging in cents",
            "grams bag_grams bag_cents caking_bp",
            fertilizer_bagging_cents,
        ),
        _calc(
            "sugar-bulk-storage",
            "Sugar bulk storage in cents",
            "grams tonne_cents weeks week_cents",
            sugar_bulk_storage_cents,
        ),
        _calc(
            "plastic-resin-silo",
            "Plastic resin silo in cents",
            "grams kg_cents silo_days day_cents contamination_bp",
            plastic_resin_silo_cents,
        ),
        _calc(
            "tyre-stack-disposal",
            "Tyre stack and disposal in cents",
            "tyres tyre_cents oversize oversize_cents disposal_bp",
            tyre_stack_cents,
        ),
        _calc(
            "equine-air-stall",
            "Equine air stall in cents",
            "horses stall_cents grooms days groom_day_cents quarantine_bp",
            equine_air_stall_cents,
        ),
        _calc(
            "floriculture-cold-chain",
            "Floriculture cold chain in cents",
            "stems stem_cents precool_hours hour_cents shrink_bp",
            floriculture_cold_chain_cents,
        ),
        _calc(
            "seafood-reefer-cartons",
            "Seafood reefer cartons in cents",
            "cartons carton_cents frozen_cartons frozen_bp ice_cents",
            seafood_reefer_cents,
        ),
    )
}
