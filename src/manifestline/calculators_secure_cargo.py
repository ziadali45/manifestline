"""Freight calculators: vaccine through watch and jewellery."""

from __future__ import annotations

from manifestline.calc_common import Calculator, ceil_div, share_bp
from manifestline.calc_common import calc as _calc
from manifestline.calc_common import non_negative as _non_negative
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp
from manifestline.validation import positive as _positive


def vaccine_ultracold_freight_cents(
    shipper_count: int,
    shipper_cents: int,
    dry_ice_grams: int,
    dry_ice_kg_cents: int,
    excursion_bp: int,
    threshold_bp: int,
    logger_cents: int,
) -> int:
    """Ultracold shippers plus dry ice by started kilogram and loggers."""
    _positive("shipper_count", shipper_count)
    _non_negative(
        shipper_cents=shipper_cents,
        dry_ice_grams=dry_ice_grams,
        dry_ice_kg_cents=dry_ice_kg_cents,
        logger_cents=logger_cents,
    )
    share_bp("excursion share", excursion_bp)
    share_bp("threshold share", threshold_bp)
    if excursion_bp > threshold_bp:
        raise refuse("bad_value", "temperature excursion exceeds the release threshold")
    base = shipper_count * shipper_cents
    coolant = ceil_div(dry_ice_grams, 1_000) * dry_ice_kg_cents
    return base + coolant + shipper_count * logger_cents


def blood_component_freight_cents(
    cooler_count: int,
    cooler_cents: int,
    distance_km: int,
    km_cents: int,
    urgency_bp: int,
    validation_cents: int,
) -> int:
    """Validated coolers plus distance, urgency share and validation."""
    _positive("cooler_count", cooler_count)
    _positive("distance_km", distance_km)
    _non_negative(cooler_cents=cooler_cents, km_cents=km_cents, validation_cents=validation_cents)
    share_bp("urgency share", urgency_bp)
    base = cooler_count * cooler_cents + distance_km * km_cents
    return base + apply_bp(base, urgency_bp) + validation_cents


def organ_perfusion_freight_cents(
    case_count: int,
    case_cents: int,
    perfusion_hours: int,
    hour_cents: int,
    max_hours: int,
    standby_bp: int,
) -> int:
    """Perfusion cases plus perfusion hours and a standby share."""
    _positive("case_count", case_count)
    _positive("perfusion_hours", perfusion_hours)
    _positive("max_hours", max_hours)
    _non_negative(case_cents=case_cents, hour_cents=hour_cents)
    share_bp("standby share", standby_bp)
    if perfusion_hours > max_hours:
        raise refuse("bad_value", "perfusion time exceeds the viable transport window")
    base = case_count * case_cents + case_count * perfusion_hours * hour_cents
    return base + apply_bp(base, standby_bp)


def currency_vault_freight_cents(
    cassette_count: int,
    cassette_cents: int,
    declared_cents: int,
    cover_bp: int,
    escort_cents: int,
) -> int:
    """Sealed cassettes plus declared-value cover and escort."""
    _positive("cassette_count", cassette_count)
    _positive("declared_cents", declared_cents)
    _non_negative(cassette_cents=cassette_cents, escort_cents=escort_cents)
    share_bp("cover share", cover_bp)
    return cassette_count * cassette_cents + apply_bp(declared_cents, cover_bp) + escort_cents


def bullion_insured_freight_cents(
    grams: int,
    fineness_bp: int,
    gram_cents: int,
    cover_bp: int,
    crate_count: int,
    crate_cents: int,
) -> int:
    """Cover on fine-metal value plus sealed crates."""
    _positive("grams", grams)
    _positive("crate_count", crate_count)
    _non_negative(gram_cents=gram_cents, crate_cents=crate_cents)
    share_bp("fineness share", fineness_bp)
    share_bp("cover share", cover_bp)
    fine_grams = grams * fineness_bp // FULL_BP
    if fine_grams == 0:
        raise refuse("bad_value", "fineness yields no fine metal")
    return apply_bp(fine_grams * gram_cents, cover_bp) + crate_count * crate_cents


def gemstone_parcel_freight_cents(
    parcel_count: int,
    parcel_cents: int,
    declared_cents: int,
    cover_bp: int,
    appraisal_bp: int,
) -> int:
    """Sealed parcels plus declared-value cover and appraisal share."""
    _positive("parcel_count", parcel_count)
    _positive("declared_cents", declared_cents)
    _non_negative(parcel_cents=parcel_cents)
    share_bp("cover share", cover_bp)
    share_bp("appraisal share", appraisal_bp)
    if cover_bp + appraisal_bp > FULL_BP:
        raise refuse("bad_value", "cover and appraisal shares exceed the declared value")
    charges = apply_bp(declared_cents, cover_bp) + apply_bp(declared_cents, appraisal_bp)
    return parcel_count * parcel_cents + charges


def watch_jewellery_freight_cents(
    box_count: int,
    box_cents: int,
    piece_count: int,
    piece_cents: int,
    declared_cents: int,
    cover_bp: int,
) -> int:
    """Presentation boxes and pieces plus declared-value cover."""
    _positive("box_count", box_count)
    _positive("piece_count", piece_count)
    _positive("declared_cents", declared_cents)
    _non_negative(box_cents=box_cents, piece_cents=piece_cents)
    share_bp("cover share", cover_bp)
    if piece_count < box_count:
        raise refuse("bad_value", "every presentation box must hold at least one piece")
    base = box_count * box_cents + piece_count * piece_cents
    return base + apply_bp(declared_cents, cover_bp)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "vaccine-ultracold-freight",
            "Vaccine ultracold freight in cents",
            "shipper_count shipper_cents dry_ice_grams dry_ice_kg_cents "
            "excursion_bp threshold_bp logger_cents",
            vaccine_ultracold_freight_cents,
        ),
        _calc(
            "blood-component-freight",
            "Blood component freight in cents",
            "cooler_count cooler_cents distance_km km_cents urgency_bp validation_cents",
            blood_component_freight_cents,
        ),
        _calc(
            "organ-perfusion-freight",
            "Organ perfusion freight in cents",
            "case_count case_cents perfusion_hours hour_cents max_hours standby_bp",
            organ_perfusion_freight_cents,
        ),
        _calc(
            "currency-vault-freight",
            "Currency vault freight in cents",
            "cassette_count cassette_cents declared_cents cover_bp escort_cents",
            currency_vault_freight_cents,
        ),
        _calc(
            "bullion-insured-freight",
            "Bullion insured freight in cents",
            "grams fineness_bp gram_cents cover_bp crate_count crate_cents",
            bullion_insured_freight_cents,
        ),
        _calc(
            "gemstone-parcel-freight",
            "Gemstone parcel freight in cents",
            "parcel_count parcel_cents declared_cents cover_bp appraisal_bp",
            gemstone_parcel_freight_cents,
        ),
        _calc(
            "watch-jewellery-freight",
            "Watch and jewellery freight in cents",
            "box_count box_cents piece_count piece_cents declared_cents cover_bp",
            watch_jewellery_freight_cents,
        ),
    )
}
