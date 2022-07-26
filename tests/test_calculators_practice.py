"""Round-two calculators: exact outcomes and refusals."""

import pytest

from manifestline import calculators
from manifestline.errors import DomainError


def test_reefer_energy() -> None:
    assert (
        calculators.run("reefer-energy", {"kwh": 96, "rate_cents_per_kwh": 18, "days": 12}) == 20736
    )


def test_air_chargeable_uses_volumetric_when_heavier() -> None:
    values = {"actual_grams": 140000, "length_mm": 1200, "width_mm": 1000, "height_mm": 800}
    assert calculators.run("air-chargeable-grams", values) == 160000
    values["actual_grams"] = 200000
    assert calculators.run("air-chargeable-grams", values) == 200000


def test_wagon_utilisation() -> None:
    assert (
        calculators.run("wagon-utilisation-bp", {"loaded_grams": 45000, "capacity_grams": 60000})
        == 7500
    )
    assert calculators.run("wagon-utilisation-bp", {"loaded_grams": 1, "capacity_grams": 0}) is None


def test_road_cost_per_km() -> None:
    assert calculators.run("road-cost-per-km", {"total_cents": 125000, "distance_km": 480}) == 260


def test_terminal_throughput() -> None:
    assert calculators.run("terminal-throughput-bp", {"moves": 342, "planned_moves": 360}) == 9500


def test_lease_total() -> None:
    assert (
        calculators.run("lease-total", {"daily_cents": 450, "days": 90, "damage_cents": 12500})
        == 53000
    )


def test_audit_recovery() -> None:
    assert (
        calculators.run(
            "audit-recovery-bp", {"recovered_cents": 184500, "overcharged_cents": 246000}
        )
        == 7500
    )


def test_agent_commission_minimum_floor() -> None:
    values = {"profit_cents": 100000, "share_bp": 2500, "minimum_cents": 5000}
    assert calculators.run("agent-commission", values) == 25000
    values["profit_cents"] = -50000
    assert calculators.run("agent-commission", values) == 5000


def test_licence_utilisation() -> None:
    assert (
        calculators.run("licence-utilisation-bp", {"used_cents": 750000, "licensed_cents": 1000000})
        == 7500
    )


def test_packaging_cost() -> None:
    assert (
        calculators.run("packaging-cost", {"units": 40, "material_cents": 320, "labour_cents": 180})
        == 20000
    )


def test_fumigant_dose_ceiling() -> None:
    assert (
        calculators.run(
            "fumigant-dose-grams", {"volume_mm3": 33_000_000_000, "dose_grams_per_cbm": 48}
        )
        == 1584
    )
    assert calculators.run("fumigant-dose-grams", {"volume_mm3": 1, "dose_grams_per_cbm": 1}) == 1


def test_survey_fee_split_exact() -> None:
    assert calculators.run("survey-fee-split", {"fee_cents": 10001, "parties": 3}) == [
        3334,
        3334,
        3333,
    ]


def test_reposition_cost() -> None:
    assert (
        calculators.run(
            "reposition-cost", {"distance_km": 620, "rate_cents_per_km": 95, "units": 4}
        )
        == 235600
    )


def test_credit_exposure() -> None:
    values = {"outstanding_cents": 800000, "committed_cents": 300000, "limit_cents": 1000000}
    assert calculators.run("credit-exposure", values) == 100000
    values["committed_cents"] = 100000
    assert calculators.run("credit-exposure", values) == 0


def test_hedge_cover() -> None:
    assert (
        calculators.run("hedge-cover-bp", {"hedged_cents": 600000, "exposure_cents": 800000})
        == 7500
    )


def test_onboarding_risk() -> None:
    assert calculators.run("onboarding-risk-bp", {"flags": 2, "checks": 16}) == 1250


def test_negative_inputs_refused() -> None:
    with pytest.raises(DomainError) as caught:
        calculators.run("lease-total", {"daily_cents": -1, "days": 1, "damage_cents": 0})
    assert caught.value.code == "bad_value"
    with pytest.raises(DomainError):
        calculators.run("road-cost-per-km", {"total_cents": 1, "distance_km": 0})
