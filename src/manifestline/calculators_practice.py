"""Practice-area freight calculators: modal, audit, agent and treasury maths.

Every helper is wired into the CLI calculator registry; money is
integer cents, rates basis points, mass grams, length millimetres.
"""

from __future__ import annotations

from manifestline.calc_common import Calculator, calc
from manifestline.errors import refuse
from manifestline.validation import apply_bp, ratio_bp
from manifestline.validation import positive as _positive


def _non_negative(name: str, value: int) -> int:
    if value < 0:
        raise refuse("bad_value", f"{name} must not be negative")
    return value


def reefer_energy_cents(kwh: int, rate_cents_per_kwh: int, days: int) -> int:
    """Genset/reefer energy cost over a voyage leg."""
    _non_negative("kwh", kwh)
    _non_negative("rate_cents_per_kwh", rate_cents_per_kwh)
    _positive("days", days)
    return kwh * rate_cents_per_kwh * days


def air_chargeable_grams(actual_grams: int, length_mm: int, width_mm: int, height_mm: int) -> int:
    """Air chargeable mass at the IATA 6000 divisor, ceiling grams."""
    _positive("actual_grams", actual_grams)
    volumetric = -(-(length_mm * width_mm * height_mm) // 6000)
    return max(actual_grams, volumetric)


def wagon_utilisation_bp(loaded_grams: int, capacity_grams: int) -> int | None:
    _non_negative("loaded_grams", loaded_grams)
    return ratio_bp(loaded_grams, capacity_grams)


def road_cost_per_km_cents(total_cents: int, distance_km: int) -> int:
    _non_negative("total_cents", total_cents)
    _positive("distance_km", distance_km)
    return total_cents // distance_km


def terminal_throughput_bp(moves: int, planned_moves: int) -> int | None:
    _non_negative("moves", moves)
    return ratio_bp(moves, planned_moves)


def lease_total_cents(daily_cents: int, days: int, damage_cents: int) -> int:
    _non_negative("daily_cents", daily_cents)
    _positive("days", days)
    _non_negative("damage_cents", damage_cents)
    return daily_cents * days + damage_cents


def audit_recovery_bp(recovered_cents: int, overcharged_cents: int) -> int | None:
    _non_negative("recovered_cents", recovered_cents)
    return ratio_bp(recovered_cents, overcharged_cents)


def agent_commission_cents(profit_cents: int, share_bp: int, minimum_cents: int) -> int:
    _non_negative("minimum_cents", minimum_cents)
    return max(apply_bp(max(profit_cents, 0), share_bp), minimum_cents)


def licence_utilisation_bp(used_cents: int, licensed_cents: int) -> int | None:
    _non_negative("used_cents", used_cents)
    return ratio_bp(used_cents, licensed_cents)


def packaging_cost_cents(units: int, material_cents: int, labour_cents: int) -> int:
    _positive("units", units)
    _non_negative("material_cents", material_cents)
    _non_negative("labour_cents", labour_cents)
    return units * (material_cents + labour_cents)


def fumigant_dose_grams(volume_mm3: int, dose_grams_per_cbm: int) -> int:
    """Fumigant dose for an enclosure volume, ceiling grams."""
    _positive("volume_mm3", volume_mm3)
    _positive("dose_grams_per_cbm", dose_grams_per_cbm)
    return -(-(volume_mm3 * dose_grams_per_cbm) // 1_000_000_000)


def survey_fee_split_cents(fee_cents: int, parties: int) -> list[int]:
    _non_negative("fee_cents", fee_cents)
    _positive("parties", parties)
    base, remainder = divmod(fee_cents, parties)
    return [base + (1 if index < remainder else 0) for index in range(parties)]


def reposition_cost_cents(distance_km: int, rate_cents_per_km: int, units: int) -> int:
    _non_negative("distance_km", distance_km)
    _non_negative("rate_cents_per_km", rate_cents_per_km)
    _positive("units", units)
    return distance_km * rate_cents_per_km * units


def credit_exposure_cents(outstanding_cents: int, committed_cents: int, limit_cents: int) -> int:
    """Exposure beyond the credit limit; zero when inside the limit."""
    _non_negative("outstanding_cents", outstanding_cents)
    _non_negative("committed_cents", committed_cents)
    _non_negative("limit_cents", limit_cents)
    return max(outstanding_cents + committed_cents - limit_cents, 0)


def hedge_cover_bp(hedged_cents: int, exposure_cents: int) -> int | None:
    _non_negative("hedged_cents", hedged_cents)
    return ratio_bp(hedged_cents, exposure_cents)


def onboarding_risk_bp(flags: int, checks: int) -> int | None:
    _non_negative("flags", flags)
    return ratio_bp(flags, checks)


REGISTRY: dict[str, Calculator] = {
    item.name: item
    for item in (
        calc(
            "reefer-energy",
            "Reefer energy cost in cents",
            "kwh rate_cents_per_kwh days",
            reefer_energy_cents,
        ),
        calc(
            "air-chargeable-grams",
            "Air chargeable mass in grams",
            "actual_grams length_mm width_mm height_mm",
            air_chargeable_grams,
        ),
        calc(
            "wagon-utilisation-bp",
            "Wagon payload utilisation in bp",
            "loaded_grams capacity_grams",
            wagon_utilisation_bp,
        ),
        calc(
            "road-cost-per-km",
            "Road haulage cost per km in cents",
            "total_cents distance_km",
            road_cost_per_km_cents,
        ),
        calc(
            "terminal-throughput-bp",
            "Terminal moves against plan in bp",
            "moves planned_moves",
            terminal_throughput_bp,
        ),
        calc(
            "lease-total",
            "Container lease total in cents",
            "daily_cents days damage_cents",
            lease_total_cents,
        ),
        calc(
            "audit-recovery-bp",
            "Freight audit recovery rate in bp",
            "recovered_cents overcharged_cents",
            audit_recovery_bp,
        ),
        calc(
            "agent-commission",
            "Overseas agent commission in cents",
            "profit_cents share_bp minimum_cents",
            agent_commission_cents,
        ),
        calc(
            "licence-utilisation-bp",
            "Export licence utilisation in bp",
            "used_cents licensed_cents",
            licence_utilisation_bp,
        ),
        calc(
            "packaging-cost",
            "Packaging cost in cents",
            "units material_cents labour_cents",
            packaging_cost_cents,
        ),
        calc(
            "fumigant-dose-grams",
            "Fumigant dose in grams",
            "volume_mm3 dose_grams_per_cbm",
            fumigant_dose_grams,
        ),
        calc(
            "survey-fee-split",
            "Survey fee split exactly in cents",
            "fee_cents parties",
            survey_fee_split_cents,
        ),
        calc(
            "reposition-cost",
            "Empty repositioning cost in cents",
            "distance_km rate_cents_per_km units",
            reposition_cost_cents,
        ),
        calc(
            "credit-exposure",
            "Credit exposure beyond limit in cents",
            "outstanding_cents committed_cents limit_cents",
            credit_exposure_cents,
        ),
        calc(
            "hedge-cover-bp",
            "FX hedge cover in bp",
            "hedged_cents exposure_cents",
            hedge_cover_bp,
        ),
        calc(
            "onboarding-risk-bp",
            "Onboarding flag rate in bp",
            "flags checks",
            onboarding_risk_bp,
        ),
    )
}
