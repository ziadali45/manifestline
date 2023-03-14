"""Trade-lane freight calculators: consolidation, feeder and cross-trade maths."""

from __future__ import annotations

from manifestline.calc_common import Calculator
from manifestline.calc_common import calc as _calc
from manifestline.errors import refuse
from manifestline.validation import apply_bp, ratio_bp
from manifestline.validation import positive as _positive


def _non_negative(**values: int) -> None:
    for name, value in values.items():
        if value < 0:
            raise refuse("bad_value", f"{name} cannot be negative")


def consolidation_share_cents(total_cents: int, part_grams: int, total_grams: int) -> int:
    """Pro-rata consolidation cost share by chargeable weight, rounded up."""
    _positive("total_grams", total_grams)
    _non_negative(total_cents=total_cents, part_grams=part_grams)
    return -(-total_cents * part_grams // total_grams)


def feeder_leg_cents(base_cents: int, transhipments: int, handling_cents: int) -> int:
    _non_negative(base_cents=base_cents, transhipments=transhipments, handling_cents=handling_cents)
    return base_cents + transhipments * handling_cents


def cross_trade_margin_cents(sell_cents: int, buy_cents: int, agent_bp: int) -> int:
    _non_negative(sell_cents=sell_cents, buy_cents=buy_cents)
    return sell_cents - buy_cents - apply_bp(sell_cents, agent_bp)


def bonded_storage_cents(pallets: int, days: int, rate_cents: int, duty_bp: int) -> int:
    _non_negative(pallets=pallets, days=days, rate_cents=rate_cents)
    storage = pallets * days * rate_cents
    return storage + apply_bp(storage, duty_bp)


def tariff_duty_cents(customs_value_cents: int, duty_bp: int, excise_bp: int) -> int:
    _non_negative(customs_value_cents=customs_value_cents)
    duty = apply_bp(customs_value_cents, duty_bp)
    return duty + apply_bp(customs_value_cents + duty, excise_bp)


def origin_saving_cents(mfn_duty_cents: int, preference_bp: int) -> int:
    _non_negative(mfn_duty_cents=mfn_duty_cents)
    return mfn_duty_cents - apply_bp(mfn_duty_cents, preference_bp)


def phyto_inspection_cents(containers: int, fee_cents: int, sampled_bp: int) -> int:
    _non_negative(containers=containers, fee_cents=fee_cents)
    sampled = -(-containers * sampled_bp // 10_000)
    return sampled * fee_cents


def livestock_space_mm2(head_count: int, length_mm: int, width_mm: int) -> int:
    _non_negative(head_count=head_count, length_mm=length_mm, width_mm=width_mm)
    return head_count * length_mm * width_mm


def pharma_lane_cents(base_cents: int, qualification_cents: int, shipments: int) -> int:
    _positive("shipments", shipments)
    _non_negative(base_cents=base_cents, qualification_cents=qualification_cents)
    return base_cents + -(-qualification_cents // shipments)


def vehicle_deck_cents(units: int, rate_cents: int, damage_bp: int) -> int:
    _non_negative(units=units, rate_cents=rate_cents)
    gross = units * rate_cents
    return gross + apply_bp(gross, damage_bp)


def tank_heating_cents(days: int, steam_cents_per_day: int, cleaning_cents: int) -> int:
    _non_negative(days=days, steam_cents_per_day=steam_cents_per_day, cleaning_cents=cleaning_cents)
    return days * steam_cents_per_day + cleaning_cents


def steel_bundle_grams(coils: int, coil_grams: int, dunnage_bp: int) -> int:
    _non_negative(coils=coils, coil_grams=coil_grams)
    net = coils * coil_grams
    return net + apply_bp(net, dunnage_bp)


def timber_volume_mm3(pieces: int, length_mm: int, width_mm: int, thickness_mm: int) -> int:
    _non_negative(pieces=pieces, length_mm=length_mm, width_mm=width_mm, thickness_mm=thickness_mm)
    return pieces * length_mm * width_mm * thickness_mm


def produce_shrink_grams(packed_grams: int, shrink_bp: int) -> int:
    _non_negative(packed_grams=packed_grams)
    return packed_grams - apply_bp(packed_grams, shrink_bp)


def exhibition_stand_cents(area_mm2: int, rate_cents_per_m2: int, days: int) -> int:
    _non_negative(area_mm2=area_mm2, rate_cents_per_m2=rate_cents_per_m2, days=days)
    return -(-area_mm2 * rate_cents_per_m2 * days // 1_000_000)


def relief_kit_cents(kits: int, unit_cents: int, airlift_bp: int) -> int:
    _non_negative(kits=kits, unit_cents=unit_cents)
    goods = kits * unit_cents
    return goods + apply_bp(goods, airlift_bp)


def utilisation_bp(used: int, capacity: int) -> int | None:
    return ratio_bp(used, capacity)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "consolidation-share",
            "Consolidation cost share in cents",
            "total_cents part_grams total_grams",
            consolidation_share_cents,
        ),
        _calc(
            "feeder-leg",
            "Feeder leg with transhipment handling in cents",
            "base_cents transhipments handling_cents",
            feeder_leg_cents,
        ),
        _calc(
            "cross-trade-margin",
            "Cross-trade margin after agent fee in cents",
            "sell_cents buy_cents agent_bp",
            cross_trade_margin_cents,
        ),
        _calc(
            "bonded-storage",
            "Bonded storage with duty uplift in cents",
            "pallets days rate_cents duty_bp",
            bonded_storage_cents,
        ),
        _calc(
            "tariff-duty",
            "Duty plus excise on customs value in cents",
            "customs_value_cents duty_bp excise_bp",
            tariff_duty_cents,
        ),
        _calc(
            "origin-saving",
            "Preference saving against MFN duty in cents",
            "mfn_duty_cents preference_bp",
            origin_saving_cents,
        ),
        _calc(
            "phyto-inspection",
            "Sampled phytosanitary inspection fees in cents",
            "containers fee_cents sampled_bp",
            phyto_inspection_cents,
        ),
        _calc(
            "livestock-space",
            "Livestock pen area in square millimetres",
            "head_count length_mm width_mm",
            livestock_space_mm2,
        ),
        _calc(
            "pharma-lane",
            "Qualified pharma lane cost per shipment in cents",
            "base_cents qualification_cents shipments",
            pharma_lane_cents,
        ),
        _calc(
            "vehicle-deck",
            "Vehicle deck freight with damage provision in cents",
            "units rate_cents damage_bp",
            vehicle_deck_cents,
        ),
        _calc(
            "tank-heating",
            "Tank heating and cleaning in cents",
            "days steam_cents_per_day cleaning_cents",
            tank_heating_cents,
        ),
        _calc(
            "steel-bundle-grams",
            "Steel bundle gross grams with dunnage",
            "coils coil_grams dunnage_bp",
            steel_bundle_grams,
        ),
        _calc(
            "timber-volume",
            "Timber volume in cubic millimetres",
            "pieces length_mm width_mm thickness_mm",
            timber_volume_mm3,
        ),
        _calc(
            "produce-shrink-grams",
            "Fresh produce grams after shrink",
            "packed_grams shrink_bp",
            produce_shrink_grams,
        ),
        _calc(
            "exhibition-stand",
            "Exhibition stand freight in cents",
            "area_mm2 rate_cents_per_m2 days",
            exhibition_stand_cents,
        ),
        _calc(
            "relief-kit",
            "Relief kits with airlift uplift in cents",
            "kits unit_cents airlift_bp",
            relief_kit_cents,
        ),
    )
}
