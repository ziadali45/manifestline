"""Round-six freight calculators: equipment, terminals and response.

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

#: Chassis overstay bills at the first rate for this many days, then higher.
OVERSTAY_TIER_DAYS = 7


def _ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def _share_bp(name: str, bp: int) -> None:
    if bp < 0 or bp > FULL_BP:
        raise refuse("bad_value", f"{name} cannot exceed 100%")


def beverage_case_deposit_cents(
    cases: int, case_cents: int, returned_cases: int, deposit_cents: int
) -> int:
    """Beverage cases plus the deposit kept on unreturned empties."""
    _positive("cases", cases)
    _non_negative(case_cents=case_cents, returned_cases=returned_cases, deposit_cents=deposit_cents)
    if returned_cases > cases:
        raise refuse("bad_value", "returned cases cannot exceed total cases")
    return cases * case_cents + (cases - returned_cases) * deposit_cents


def cosmetics_dg_cents(
    cartons: int,
    carton_cents: int,
    aerosol_cartons: int,
    dg_cents: int,
    value_cents: int,
    insurance_bp: int,
) -> int:
    """Cosmetics cartons, aerosol dangerous-goods fee, and value insurance."""
    _positive("cartons", cartons)
    _non_negative(
        carton_cents=carton_cents,
        aerosol_cartons=aerosol_cartons,
        dg_cents=dg_cents,
        value_cents=value_cents,
    )
    _share_bp("insurance share", insurance_bp)
    if aerosol_cartons > cartons:
        raise refuse("bad_value", "aerosol cartons cannot exceed total cartons")
    base = cartons * carton_cents + aerosol_cartons * dg_cents
    return base + apply_bp(value_cents, insurance_bp)


def footwear_carton_cents(
    pairs: int, pair_cents: int, cartons: int, carton_cents: int, peak_bp: int
) -> int:
    """Footwear pairs and cartons, peak uplift on the pair freight only."""
    _positive("pairs", pairs)
    _non_negative(pair_cents=pair_cents, cartons=cartons, carton_cents=carton_cents)
    _share_bp("peak uplift", peak_bp)
    pair_freight = pairs * pair_cents
    return pair_freight + cartons * carton_cents + apply_bp(pair_freight, peak_bp)


def rail_wagon_mileage_cents(
    wagons: int, kilometres: int, empty_km: int, km_cents: int, empty_bp: int
) -> int:
    """Wagon mileage at full rate loaded, empty kilometres at a share."""
    _positive("wagons", wagons)
    _positive("kilometres", kilometres)
    _non_negative(empty_km=empty_km, km_cents=km_cents)
    _share_bp("empty-running share", empty_bp)
    if empty_km > kilometres:
        raise refuse("bad_value", "empty kilometres cannot exceed total kilometres")
    loaded = (kilometres - empty_km) * km_cents
    return wagons * (loaded + apply_bp(empty_km * km_cents, empty_bp))


def chassis_overstay_cents(
    chassis: int, free_days: int, days: int, first_cents: int, second_cents: int
) -> int:
    """Chassis overstay past free days, escalating after the tier."""
    _positive("chassis", chassis)
    _non_negative(
        free_days=free_days, days=days, first_cents=first_cents, second_cents=second_cents
    )
    overstay = max(days - free_days, 0)
    first = min(overstay, OVERSTAY_TIER_DAYS)
    return chassis * (first * first_cents + (overstay - first) * second_cents)


def inland_depot_cents(
    containers: int, days: int, day_cents: int, lifts: int, lift_cents: int, customs_bp: int
) -> int:
    """Depot storage and lifts, customs share charged on storage only."""
    _positive("containers", containers)
    _positive("days", days)
    _non_negative(day_cents=day_cents, lifts=lifts, lift_cents=lift_cents)
    _share_bp("customs share", customs_bp)
    storage = containers * days * day_cents
    return storage + lifts * lift_cents + apply_bp(storage, customs_bp)


def dry_dock_blocking_cents(
    length_mm: int, metre_day_cents: int, days: int, blocks: int, block_cents: int
) -> int:
    """Dry dock by started metre-day plus keel and bilge blocks."""
    _positive("length_mm", length_mm)
    _positive("days", days)
    _non_negative(metre_day_cents=metre_day_cents, blocks=blocks, block_cents=block_cents)
    dock = _ceil_div(length_mm, 1000) * days * metre_day_cents
    return dock + blocks * block_cents


def vessel_charter_cents(
    days: int, day_cents: int, offhire_hours: int, hour_credit_cents: int, commission_bp: int
) -> int:
    """Time charter hire plus commission, less the off-hire credit."""
    _positive("days", days)
    _non_negative(
        day_cents=day_cents, offhire_hours=offhire_hours, hour_credit_cents=hour_credit_cents
    )
    _share_bp("commission share", commission_bp)
    gross = days * day_cents
    payable = gross + apply_bp(gross, commission_bp)
    credit = offhire_hours * hour_credit_cents
    if credit > payable:
        raise refuse("bad_value", "off-hire credit cannot exceed charter hire")
    return payable - credit


def port_state_inspection_cents(
    deficiencies: int,
    deficiency_cents: int,
    detention_days: int,
    day_cents: int,
    repeat_bp: int,
) -> int:
    """Deficiency fines with a repeat uplift, plus detention day costs."""
    _non_negative(
        deficiencies=deficiencies,
        deficiency_cents=deficiency_cents,
        detention_days=detention_days,
        day_cents=day_cents,
    )
    _share_bp("repeat uplift", repeat_bp)
    if detention_days > 0 and deficiencies == 0:
        raise refuse("bad_value", "detention requires at least one deficiency")
    fines = deficiencies * deficiency_cents
    return fines + apply_bp(fines, repeat_bp) + detention_days * day_cents


def oil_spill_response_cents(
    boom_mm: int, metre_cents: int, skimmer_days: int, day_cents: int, recovered_bp: int
) -> int:
    """Containment boom by started metre, skimmers net of recovery credit."""
    _positive("boom_mm", boom_mm)
    _positive("skimmer_days", skimmer_days)
    _non_negative(metre_cents=metre_cents, day_cents=day_cents)
    _share_bp("recovered share", recovered_bp)
    boom = _ceil_div(boom_mm, 1000) * metre_cents
    skimmers = skimmer_days * day_cents
    return boom + skimmers - apply_bp(skimmers, recovered_bp)


def shore_power_cents(
    kilowatt_hours: int, kwh_cents: int, connect_hours: int, hour_cents: int, peak_bp: int
) -> int:
    """Shore power energy with a peak share, plus connection hours."""
    _positive("kilowatt_hours", kilowatt_hours)
    _non_negative(kwh_cents=kwh_cents, connect_hours=connect_hours, hour_cents=hour_cents)
    _share_bp("peak share", peak_bp)
    energy = kilowatt_hours * kwh_cents
    return energy + apply_bp(energy, peak_bp) + connect_hours * hour_cents


def lng_terminal_cents(
    grams: int, tonne_cents: int, sendout_days: int, day_cents: int, boiloff_bp: int
) -> int:
    """LNG by started tonne net of boil-off, plus regasification send-out."""
    _positive("grams", grams)
    _non_negative(tonne_cents=tonne_cents, sendout_days=sendout_days, day_cents=day_cents)
    _share_bp("boil-off share", boiloff_bp)
    gross = _ceil_div(grams, 1_000_000) * tonne_cents
    return gross - apply_bp(gross, boiloff_bp) + sendout_days * day_cents


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "beverage-case-deposit",
            "Beverage case deposit in cents",
            "cases case_cents returned_cases deposit_cents",
            beverage_case_deposit_cents,
        ),
        _calc(
            "cosmetics-dangerous-goods",
            "Cosmetics dangerous goods in cents",
            "cartons carton_cents aerosol_cartons dg_cents value_cents insurance_bp",
            cosmetics_dg_cents,
        ),
        _calc(
            "footwear-carton-peak",
            "Footwear carton peak in cents",
            "pairs pair_cents cartons carton_cents peak_bp",
            footwear_carton_cents,
        ),
        _calc(
            "rail-wagon-mileage",
            "Rail wagon mileage in cents",
            "wagons kilometres empty_km km_cents empty_bp",
            rail_wagon_mileage_cents,
        ),
        _calc(
            "chassis-pool-overstay",
            "Chassis pool overstay in cents",
            "chassis free_days days first_cents second_cents",
            chassis_overstay_cents,
        ),
        _calc(
            "inland-depot-storage",
            "Inland depot storage in cents",
            "containers days day_cents lifts lift_cents customs_bp",
            inland_depot_cents,
        ),
        _calc(
            "dry-dock-blocking",
            "Dry dock blocking in cents",
            "length_mm metre_day_cents days blocks block_cents",
            dry_dock_blocking_cents,
        ),
        _calc(
            "vessel-charter-hire",
            "Vessel charter hire in cents",
            "days day_cents offhire_hours hour_credit_cents commission_bp",
            vessel_charter_cents,
        ),
        _calc(
            "port-state-inspection",
            "Port state inspection in cents",
            "deficiencies deficiency_cents detention_days day_cents repeat_bp",
            port_state_inspection_cents,
        ),
        _calc(
            "oil-spill-response",
            "Oil spill response in cents",
            "boom_mm metre_cents skimmer_days day_cents recovered_bp",
            oil_spill_response_cents,
        ),
        _calc(
            "shore-power-connection",
            "Shore power connection in cents",
            "kilowatt_hours kwh_cents connect_hours hour_cents peak_bp",
            shore_power_cents,
        ),
        _calc(
            "lng-terminal-regas",
            "LNG terminal regasification in cents",
            "grams tonne_cents sendout_days day_cents boiloff_bp",
            lng_terminal_cents,
        ),
    )
}
