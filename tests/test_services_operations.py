"""Depth services: free time, landed cost, consolidation, dunning."""

from __future__ import annotations

from datetime import date

import pytest

from conftest import ACTOR, make, make_invoice, make_shipment
from manifestline import services, services_operations
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_free_time_tiers_exact() -> None:
    assert services_operations.free_time_charge(5, 7)["charge_cents"] == 0
    assert services_operations.free_time_charge(7, 7)["chargeable_days"] == 0
    # 3 chargeable days in tier 1 at 7500.
    assert services_operations.free_time_charge(10, 7)["charge_cents"] == 22_500
    # 7 tier-1 days + 7 tier-2 days + 2 tier-3 days.
    expected = 7 * 7_500 + 7 * 12_500 + 2 * 20_000
    assert services_operations.free_time_charge(23, 7)["charge_cents"] == expected
    with pytest.raises(DomainError):
        services_operations.free_time_charge(-1, 7)


def test_detention_position_counts_containers(engine: Engine) -> None:
    shipment = make_shipment(engine, eta="2027-01-01")
    make(engine, "container", shipment=shipment["id"], number="MSKU0000001")
    make(engine, "container", shipment=shipment["id"], number="MSKU0000002")
    result = services_operations.detention_position(
        engine, ACTOR, shipment["id"], today=date(2027, 1, 18), free_days=7
    )
    assert result["containers"] == 2
    assert result["days_used"] == 17
    assert result["chargeable_days"] == 10
    # Per box: 7*7500 + 3*12500 = 90000; two boxes.
    assert result["charge_cents"] == 180_000


def test_detention_unknown_eta_is_unknown_not_zero(engine: Engine) -> None:
    shipment = make_shipment(engine)
    result = services_operations.detention_position(
        engine, ACTOR, shipment["id"], today=date(2027, 1, 18)
    )
    assert result["days_used"] is None
    assert result["charge_cents"] is None


def test_landed_cost_exact_duty(engine: Engine) -> None:
    declaration = make(engine, "customs_declaration", customs_value_cents=1_000_000)
    make(
        engine,
        "declaration_line",
        customs_declaration=declaration["id"],
        tariff_code="8471",
        value_cents=600_000,
        duty_bp=500,
    )
    make(
        engine,
        "declaration_line",
        customs_declaration=declaration["id"],
        tariff_code="8517",
        value_cents=400_000,
        duty_bp=1_000,
    )
    result = services_operations.landed_cost(engine, ACTOR, declaration["id"])
    assert result["line_value_cents"] == 1_000_000
    assert result["duty_cents"] == 30_000 + 40_000
    assert result["landed_cents"] == 1_070_000
    assert result["effective_duty_bp"] == 700


def test_consolidation_utilisation(engine: Engine) -> None:
    consolidation = make(engine, "consolidation")
    member = make(
        engine,
        "consolidation_member",
        consolidation=consolidation["id"],
        gross_grams=8_000_000,
        volume_mm3=30_000_000_000,
    )
    engine.transition(ACTOR, "consolidation_member", member["id"], "loaded")
    make(
        engine,
        "consolidation_member",
        consolidation=consolidation["id"],
        gross_grams=5_000_000,
    )
    result = services_operations.consolidation_utilisation(
        engine, ACTOR, consolidation["id"], capacity_grams=10_000_000
    )
    assert result["loaded_members"] == 1
    assert result["gross_grams"] == 8_000_000
    assert result["utilisation_bp"] == 8_000
    assert result["over_capacity"] is False
    with pytest.raises(DomainError):
        services_operations.consolidation_utilisation(
            engine, ACTOR, consolidation["id"], capacity_grams=0
        )


def test_dunning_ladder_stages(engine: Engine) -> None:
    invoice = make_invoice(engine)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    result = services_operations.dunning_ladder(engine, ACTOR, today=date(2027, 3, 20))
    stages = result["stages"]
    assert isinstance(stages, dict)
    # Due 2027-02-01, 47 days overdue: final notice stage.
    assert stages["final_notice"]["invoices"] == 1
    assert stages["final_notice"]["outstanding_cents"] == 240_000
    assert stages["reminder"]["invoices"] == 0


def test_milestone_forecast(engine: Engine) -> None:
    shipment = make_shipment(engine)
    make(
        engine,
        "milestone",
        shipment=shipment["id"],
        kind="arrived",
        expected_on="2027-01-20",
    )
    make(
        engine,
        "milestone",
        shipment=shipment["id"],
        kind="departed",
        expected_on="2027-01-05",
    )
    result = services_operations.milestone_forecast(
        engine, ACTOR, today=date(2027, 1, 15), horizon_days=14
    )
    assert result["due_by_kind"] == {"arrived": 1}
    assert result["already_overdue"] == 1


def test_detention_positions_batched_exact(engine: Engine) -> None:
    first = make_shipment(engine, eta="2027-01-01")
    second = make_shipment(engine, eta="2027-01-20")
    make(engine, "container", shipment=first["id"], number="MSKU1000001")
    make(engine, "container", shipment=first["id"], number="MSKU1000002")
    positions = services_operations.detention_positions(
        engine, ACTOR, [first["id"], second["id"]], today=date(2027, 1, 21)
    )
    # First: 20 days used, 7 free, 13 chargeable at tier rates per box.
    per_box = 7 * 7_500 + 6 * 12_500
    assert positions[0]["containers"] == 2
    assert positions[0]["days_used"] == 20
    assert positions[0]["charge_cents"] == per_box * 2
    assert positions[1]["containers"] == 0
    assert positions[1]["charge_cents"] == 0
    assert services_operations.detention_positions(engine, ACTOR, [], today=date(2027, 1, 21)) == []
