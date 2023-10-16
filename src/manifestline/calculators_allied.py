"""Allied freight calculators: marine-adjacent and terminal charges.

Integer cents and basis points throughout. Rounding is explicit per
formula: billable quantities round up, allowances round through
``apply_bp``, and every refusal is typed.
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


def offshore_supply_day_cents(days: int, day_cents: int, fuel_cents: int, weather_bp: int) -> int:
    """Supply-vessel days net of the weather allowance, plus fuel."""
    _positive("days", days)
    _non_negative(day_cents=day_cents, fuel_cents=fuel_cents)
    _share_bp("weather share", weather_bp)
    gross = days * day_cents
    return gross - apply_bp(gross, weather_bp) + fuel_cents


def towage_bollard_pull_cents(pull_tonnes: int, hours: int, rate_cents: int, night_bp: int) -> int:
    """Towage by bollard-pull tonne-hours with a night uplift."""
    _positive("pull_tonnes", pull_tonnes)
    _positive("hours", hours)
    _non_negative(rate_cents=rate_cents)
    _share_bp("night uplift", night_bp)
    base = pull_tonnes * hours * rate_cents
    return base + apply_bp(base, night_bp)


def pilotage_draught_cents(
    draught_mm: int, free_draught_mm: int, rate_cents: int, boarding_cents: int
) -> int:
    """Draught surcharge per started 100 mm above the free draught."""
    _positive("draught_mm", draught_mm)
    _non_negative(free_draught_mm=free_draught_mm, rate_cents=rate_cents)
    _non_negative(boarding_cents=boarding_cents)
    excess_units = _ceil_div(max(draught_mm - free_draught_mm, 0), 100)
    return excess_units * rate_cents + boarding_cents


def empty_repositioning_leg_cents(
    empties: int, kilometres: int, rate_cents: int, rebate_bp: int
) -> int:
    """Empty leg by container-kilometre net of the volume rebate."""
    _non_negative(empties=empties, kilometres=kilometres, rate_cents=rate_cents)
    _share_bp("rebate share", rebate_bp)
    gross = empties * kilometres * rate_cents
    return gross - apply_bp(gross, rebate_bp)


def pallet_pool_balance_cents(issued: int, returned: int, days: int, day_cents: int) -> int:
    """Hire on the net pallet balance still out with the customer."""
    _non_negative(issued=issued, returned=returned, days=days, day_cents=day_cents)
    if returned > issued:
        raise refuse("bad_value", "returned pallets cannot exceed issued pallets")
    return (issued - returned) * days * day_cents


def hazmat_surcharge_cents(
    freight_cents: int, class_bp: int, packages: int, package_cents: int
) -> int:
    """Hazard-class surcharge on freight plus per-package handling."""
    _non_negative(freight_cents=freight_cents, package_cents=package_cents)
    _positive("packages", packages)
    _share_bp("hazard class share", class_bp)
    return apply_bp(freight_cents, class_bp) + packages * package_cents


def transit_guarantee_premium_cents(
    ceiling_cents: int, premium_bp: int, minimum_cents: int, admin_cents: int
) -> int:
    """Guarantee premium on the ceiling, floored, plus administration."""
    _non_negative(ceiling_cents=ceiling_cents, minimum_cents=minimum_cents)
    _non_negative(admin_cents=admin_cents)
    _share_bp("premium share", premium_bp)
    return max(apply_bp(ceiling_cents, premium_bp), minimum_cents) + admin_cents


def ftz_duty_deferral_cents(
    duty_cents: int, months: int, annual_bp: int, handling_cents: int
) -> int:
    """Value of deferring duty in a free zone, plus handling fees."""
    _non_negative(duty_cents=duty_cents, handling_cents=handling_cents)
    _positive("months", months)
    _share_bp("annual deferral share", annual_bp)
    return apply_bp(duty_cents, annual_bp) * months // 12 + handling_cents


def ballast_treatment_energy_cents(
    volume_cbm: int, rate_cents: int, energy_cents: int, efficiency_bp: int
) -> int:
    """Treatment by volume and energy, net of the efficiency saving."""
    _positive("volume_cbm", volume_cbm)
    _non_negative(rate_cents=rate_cents, energy_cents=energy_cents)
    _share_bp("efficiency share", efficiency_bp)
    treatment = volume_cbm * rate_cents
    return treatment - apply_bp(treatment, efficiency_bp) + energy_cents


def crew_change_lodging_cents(crew: int, nights: int, night_cents: int, meals_cents: int) -> int:
    """Crew lodging and meals per person-night ashore."""
    _positive("crew", crew)
    _non_negative(nights=nights, night_cents=night_cents, meals_cents=meals_cents)
    return crew * nights * (night_cents + meals_cents)


def defence_escort_personnel_cents(
    personnel: int, days: int, day_cents: int, hazard_bp: int
) -> int:
    """Escort personnel-days with a hazard uplift on the day rate."""
    _positive("personnel", personnel)
    _positive("days", days)
    _non_negative(day_cents=day_cents)
    _share_bp("hazard uplift", hazard_bp)
    base = personnel * days * day_cents
    return base + apply_bp(base, hazard_bp)


def reefer_plug_days_cents(plugs: int, days: int, day_cents: int, power_bp: int) -> int:
    """Reefer plug hire by plug-day plus the power surcharge share."""
    _non_negative(plugs=plugs, days=days, day_cents=day_cents)
    _share_bp("power share", power_bp)
    base = plugs * days * day_cents
    return base + apply_bp(base, power_bp)


def demurrage_tier_charge_cents(
    days: int, tier_days: int, first_cents: int, second_cents: int
) -> int:
    """Demurrage at the first-tier rate, then the higher second tier."""
    _non_negative(days=days, first_cents=first_cents, second_cents=second_cents)
    _positive("tier_days", tier_days)
    first = min(days, tier_days)
    return first * first_cents + (days - first) * second_cents


def chassis_pool_hire_cents(
    chassis: int, used_days: int, idle_days: int, day_cents: int, idle_bp: int
) -> int:
    """Chassis hire: used days full rate, idle days at the idle share."""
    _non_negative(chassis=chassis, used_days=used_days, idle_days=idle_days)
    _non_negative(day_cents=day_cents)
    _share_bp("idle share", idle_bp)
    per_chassis = used_days * day_cents + apply_bp(idle_days * day_cents, idle_bp)
    return chassis * per_chassis


def cross_dock_handling_cents(
    pallets: int, pallet_cents: int, cartons: int, carton_cents: int, sort_bp: int
) -> int:
    """Cross-dock pallet and carton handling plus the sort surcharge."""
    _non_negative(pallets=pallets, pallet_cents=pallet_cents)
    _non_negative(cartons=cartons, carton_cents=carton_cents)
    _share_bp("sort share", sort_bp)
    subtotal = pallets * pallet_cents + cartons * carton_cents
    return subtotal + apply_bp(subtotal, sort_bp)


def bonded_storage_duty_cents(
    value_cents: int, duty_bp: int, pallets: int, weeks: int, week_cents: int
) -> int:
    """Duty held on bonded goods plus pallet-week storage."""
    _non_negative(value_cents=value_cents, pallets=pallets, weeks=weeks)
    _non_negative(week_cents=week_cents)
    _share_bp("duty share", duty_bp)
    return apply_bp(value_cents, duty_bp) + pallets * weeks * week_cents


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        _calc(
            "offshore-supply-day",
            "Offshore supply days in cents",
            "days day_cents fuel_cents weather_bp",
            offshore_supply_day_cents,
        ),
        _calc(
            "towage-bollard-pull",
            "Towage by bollard pull in cents",
            "pull_tonnes hours rate_cents night_bp",
            towage_bollard_pull_cents,
        ),
        _calc(
            "pilotage-draught",
            "Pilotage draught surcharge in cents",
            "draught_mm free_draught_mm rate_cents boarding_cents",
            pilotage_draught_cents,
        ),
        _calc(
            "empty-repositioning-leg",
            "Empty repositioning leg in cents",
            "empties kilometres rate_cents rebate_bp",
            empty_repositioning_leg_cents,
        ),
        _calc(
            "pallet-pool-balance",
            "Pallet pool balance hire in cents",
            "issued returned days day_cents",
            pallet_pool_balance_cents,
        ),
        _calc(
            "hazmat-surcharge",
            "Hazmat surcharge in cents",
            "freight_cents class_bp packages package_cents",
            hazmat_surcharge_cents,
        ),
        _calc(
            "transit-guarantee-premium",
            "Transit guarantee premium in cents",
            "ceiling_cents premium_bp minimum_cents admin_cents",
            transit_guarantee_premium_cents,
        ),
        _calc(
            "ftz-duty-deferral",
            "Free-zone duty deferral in cents",
            "duty_cents months annual_bp handling_cents",
            ftz_duty_deferral_cents,
        ),
        _calc(
            "ballast-treatment-energy",
            "Ballast treatment and energy in cents",
            "volume_cbm rate_cents energy_cents efficiency_bp",
            ballast_treatment_energy_cents,
        ),
        _calc(
            "crew-change-lodging",
            "Crew change lodging in cents",
            "crew nights night_cents meals_cents",
            crew_change_lodging_cents,
        ),
        _calc(
            "defence-escort-personnel",
            "Defence escort personnel in cents",
            "personnel days day_cents hazard_bp",
            defence_escort_personnel_cents,
        ),
        _calc(
            "reefer-plug-days",
            "Reefer plug days in cents",
            "plugs days day_cents power_bp",
            reefer_plug_days_cents,
        ),
        _calc(
            "demurrage-tier-charge",
            "Tiered demurrage charge in cents",
            "days tier_days first_cents second_cents",
            demurrage_tier_charge_cents,
        ),
        _calc(
            "chassis-pool-hire",
            "Chassis pool hire in cents",
            "chassis used_days idle_days day_cents idle_bp",
            chassis_pool_hire_cents,
        ),
        _calc(
            "cross-dock-handling",
            "Cross-dock handling in cents",
            "pallets pallet_cents cartons carton_cents sort_bp",
            cross_dock_handling_cents,
        ),
        _calc(
            "bonded-storage-duty",
            "Bonded storage and duty in cents",
            "value_cents duty_bp pallets weeks week_cents",
            bonded_storage_duty_cents,
        ),
    )
}
