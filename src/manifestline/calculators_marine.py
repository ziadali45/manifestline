"""Marine and intermodal freight calculators.

Integer cents, basis points, grams and millimetres throughout.
Rounding is explicit per formula: billable quantities round up,
rebates and allowances round down, and every refusal is typed.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator
from manifestline.calc_common import calc as _calc
from manifestline.errors import refuse
from manifestline.validation import FULL_BP, apply_bp, ratio_bp
from manifestline.validation import positive as _positive


def _non_negative(**values: int) -> None:
    for name, value in values.items():
        if value < 0:
            raise refuse("bad_value", f"{name} cannot be negative")


def _ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def barge_tonne_km_cents(tonnes: int, kilometres: int, rate_cents: int, lock_cents: int) -> int:
    """Inland barge freight: tonne-kilometres plus per-lock dues."""
    _non_negative(tonnes=tonnes, kilometres=kilometres, rate_cents=rate_cents)
    _non_negative(lock_cents=lock_cents)
    return tonnes * kilometres * rate_cents + lock_cents


def short_sea_slot_cents(slots: int, base_cents: int, bunker_bp: int, peak_bp: int) -> int:
    """Short-sea slot charter with bunker and peak-season surcharges."""
    _positive("slots", slots)
    _non_negative(base_cents=base_cents)
    gross = slots * base_cents
    return gross + apply_bp(gross, bunker_bp) + apply_bp(gross, peak_bp)


def ro_ro_lane_metres_mm(vehicles: int, length_mm: int, gap_mm: int) -> int:
    """Lane metres consumed on a ro-ro deck, gaps between vehicles."""
    _non_negative(vehicles=vehicles, length_mm=length_mm, gap_mm=gap_mm)
    if vehicles == 0:
        return 0
    return vehicles * length_mm + (vehicles - 1) * gap_mm


def intermodal_lift_cents(lifts: int, lift_cents: int, storage_days: int, day_cents: int) -> int:
    """Terminal lifts plus per-day ground storage after free time."""
    _non_negative(lifts=lifts, lift_cents=lift_cents)
    _non_negative(storage_days=storage_days, day_cents=day_cents)
    return lifts * lift_cents + lifts * storage_days * day_cents


def agency_disbursement_cents(port_cents: int, agency_bp: int, minimum_cents: int) -> int:
    """Ship-agency fee on disbursements, floored at the minimum fee."""
    _non_negative(port_cents=port_cents, minimum_cents=minimum_cents)
    return max(apply_bp(port_cents, agency_bp), minimum_cents)


def bunker_stem_cents(tonnes: int, price_cents: int, delivery_cents: int, levy_bp: int) -> int:
    """Bunker stem: fuel value plus delivery barge and port levy."""
    _positive("tonnes", tonnes)
    _non_negative(price_cents=price_cents, delivery_cents=delivery_cents)
    fuel = tonnes * price_cents
    return fuel + delivery_cents + apply_bp(fuel, levy_bp)


def salvage_award_cents(salved_cents: int, award_bp: int, expenses_cents: int) -> int:
    """Salvage award share of salved value plus recoverable expenses."""
    _non_negative(salved_cents=salved_cents, expenses_cents=expenses_cents)
    if award_bp > FULL_BP:
        raise refuse("bad_value", "salvage award cannot exceed salved value")
    return apply_bp(salved_cents, award_bp) + expenses_cents


def offshore_day_rate_cents(days: int, day_cents: int, weather_bp: int, standby_bp: int) -> int:
    """Offshore supply charter: working days at full rate, weather
    standby days at the standby fraction of the day rate."""
    _positive("days", days)
    _non_negative(day_cents=day_cents)
    if weather_bp > FULL_BP or standby_bp > FULL_BP:
        raise refuse("bad_value", "weather and standby shares cannot exceed 100%")
    standby_days = days * weather_bp // FULL_BP
    working_days = days - standby_days
    return working_days * day_cents + apply_bp(standby_days * day_cents, standby_bp)


def towage_cents(bollard_pull_tonnes: int, hours: int, hour_cents: int, minimum_cents: int) -> int:
    """Harbour towage by tug power and hours, floored at the minimum."""
    _positive("bollard_pull_tonnes", bollard_pull_tonnes)
    _positive("hours", hours)
    _non_negative(hour_cents=hour_cents, minimum_cents=minimum_cents)
    return max(bollard_pull_tonnes * hours * hour_cents, minimum_cents)


def pilotage_cents(gross_tonnage: int, rate_cents: int, night_bp: int, boarding_cents: int) -> int:
    """Pilotage dues on gross tonnage with a night-movement uplift."""
    _positive("gross_tonnage", gross_tonnage)
    _non_negative(rate_cents=rate_cents, boarding_cents=boarding_cents)
    dues = gross_tonnage * rate_cents
    return dues + apply_bp(dues, night_bp) + boarding_cents


def empty_reposition_cents(empties: int, leg_cents: int, triangulated_bp: int) -> int:
    """Empty repositioning net of triangulated street-turn savings."""
    _non_negative(empties=empties, leg_cents=leg_cents)
    if triangulated_bp > FULL_BP:
        raise refuse("bad_value", "triangulated share cannot exceed 100%")
    gross = empties * leg_cents
    return gross - apply_bp(gross, triangulated_bp)


def pallet_pool_cents(
    pallets: int, days: int, day_cents: int, loss_bp: int, unit_cents: int
) -> int:
    """Pallet pool hire plus expected loss replacement at unit value."""
    _non_negative(pallets=pallets, days=days, day_cents=day_cents, unit_cents=unit_cents)
    lost = _ceil_div(pallets * loss_bp, FULL_BP)
    return pallets * days * day_cents + lost * unit_cents


def dg_handling_cents(packages: int, class_cents: int, segregation_bp: int, docs_cents: int) -> int:
    """Dangerous-goods handling: per-package class fee, segregation
    surcharge on the package fees, plus declaration documentation."""
    _positive("packages", packages)
    _non_negative(class_cents=class_cents, docs_cents=docs_cents)
    fees = packages * class_cents
    return fees + apply_bp(fees, segregation_bp) + docs_cents


def transit_guarantee_cents(duty_cents: int, vat_bp: int, guarantee_bp: int) -> int:
    """Customs transit guarantee covering duty plus import VAT share."""
    _non_negative(duty_cents=duty_cents)
    exposure = duty_cents + apply_bp(duty_cents, vat_bp)
    return _ceil_div(exposure * guarantee_bp, FULL_BP)


def ftz_storage_cents(pallets: int, weeks: int, week_cents: int, manipulation_cents: int) -> int:
    """Free-trade-zone storage by pallet-week plus manipulation fees."""
    _non_negative(pallets=pallets, weeks=weeks, week_cents=week_cents)
    _non_negative(manipulation_cents=manipulation_cents)
    return pallets * weeks * week_cents + manipulation_cents


def ballast_treatment_cents(volume_m3: int, rate_cents: int, sampling_cents: int) -> int:
    """Ballast water treatment by volume plus compliance sampling."""
    _positive("volume_m3", volume_m3)
    _non_negative(rate_cents=rate_cents, sampling_cents=sampling_cents)
    return volume_m3 * rate_cents + sampling_cents


def crew_change_cents(crew: int, fare_cents: int, hotel_cents: int, agency_bp: int) -> int:
    """Crew change travel and lodging grossed up by the agency fee."""
    _positive("crew", crew)
    _non_negative(fare_cents=fare_cents, hotel_cents=hotel_cents)
    subtotal = crew * (fare_cents + hotel_cents)
    return subtotal + apply_bp(subtotal, agency_bp)


def defence_escort_cents(
    vehicles: int, escort_cents: int, insurance_bp: int, cargo_cents: int
) -> int:
    """Defence freight escort vehicles plus cargo insurance share."""
    _non_negative(vehicles=vehicles, escort_cents=escort_cents, cargo_cents=cargo_cents)
    return vehicles * escort_cents + apply_bp(cargo_cents, insurance_bp)


def utilisation_bp(used: int, capacity: int) -> int | None:
    """Capacity utilisation in basis points; unknown when no capacity."""
    _non_negative(used=used, capacity=capacity)
    return ratio_bp(used, capacity)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "barge-tonne-km",
            "Barge tonne-kilometre freight in cents",
            "tonnes kilometres rate_cents lock_cents",
            barge_tonne_km_cents,
        ),
        _calc(
            "short-sea-slot",
            "Short-sea slot charter in cents",
            "slots base_cents bunker_bp peak_bp",
            short_sea_slot_cents,
        ),
        _calc(
            "ro-ro-lane-metres",
            "Ro-ro lane length in millimetres",
            "vehicles length_mm gap_mm",
            ro_ro_lane_metres_mm,
        ),
        _calc(
            "intermodal-lift",
            "Intermodal lifts and storage in cents",
            "lifts lift_cents storage_days day_cents",
            intermodal_lift_cents,
        ),
        _calc(
            "agency-disbursement",
            "Ship agency fee in cents",
            "port_cents agency_bp minimum_cents",
            agency_disbursement_cents,
        ),
        _calc(
            "bunker-stem",
            "Bunker stem total in cents",
            "tonnes price_cents delivery_cents levy_bp",
            bunker_stem_cents,
        ),
        _calc(
            "salvage-award",
            "Salvage award in cents",
            "salved_cents award_bp expenses_cents",
            salvage_award_cents,
        ),
        _calc(
            "offshore-day-rate",
            "Offshore supply charter in cents",
            "days day_cents weather_bp standby_bp",
            offshore_day_rate_cents,
        ),
        _calc(
            "towage",
            "Harbour towage in cents",
            "bollard_pull_tonnes hours hour_cents minimum_cents",
            towage_cents,
        ),
        _calc(
            "pilotage",
            "Pilotage dues in cents",
            "gross_tonnage rate_cents night_bp boarding_cents",
            pilotage_cents,
        ),
        _calc(
            "empty-reposition",
            "Empty repositioning net in cents",
            "empties leg_cents triangulated_bp",
            empty_reposition_cents,
        ),
        _calc(
            "pallet-pool",
            "Pallet pool hire and loss in cents",
            "pallets days day_cents loss_bp unit_cents",
            pallet_pool_cents,
        ),
        _calc(
            "dg-handling",
            "Dangerous-goods handling in cents",
            "packages class_cents segregation_bp docs_cents",
            dg_handling_cents,
        ),
        _calc(
            "transit-guarantee",
            "Customs transit guarantee in cents",
            "duty_cents vat_bp guarantee_bp",
            transit_guarantee_cents,
        ),
        _calc(
            "ftz-storage",
            "Free-trade-zone storage in cents",
            "pallets weeks week_cents manipulation_cents",
            ftz_storage_cents,
        ),
        _calc(
            "ballast-treatment",
            "Ballast treatment in cents",
            "volume_m3 rate_cents sampling_cents",
            ballast_treatment_cents,
        ),
        _calc(
            "crew-change",
            "Crew change travel in cents",
            "crew fare_cents hotel_cents agency_bp",
            crew_change_cents,
        ),
        _calc(
            "defence-escort",
            "Defence escort and insurance in cents",
            "vehicles escort_cents insurance_bp cargo_cents",
            defence_escort_cents,
        ),
        _calc(
            "marine-utilisation",
            "Capacity utilisation in basis points",
            "used capacity",
            utilisation_bp,
        ),
    )
}
