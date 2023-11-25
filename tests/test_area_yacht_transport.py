"""Outcome tests for the yacht_transport catalogue area."""

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_yacht_transport import (
    yacht_transport_by_vessel_type,
    yacht_transport_cradle_costs,
    yacht_transport_pipeline,
)


def test_yacht_shipment_behaviour(behaviour) -> None:
    behaviour(
        "yacht_shipment",
        "delivered>prepared",
        reference="YT-410",
        vessel_type="motor_yacht",
        hull_material="grp",
        length_mm=18400,
        beam_mm=5200,
        displacement_grams=28500000,
        freight_cents=3850000,
        sail_on="2027-10-04",
    )


def test_yacht_cradle_plan_behaviour(behaviour) -> None:
    behaviour(
        "yacht_cradle_plan",
        "removed>designed",
        code="YCP-18",
        cradle_type="steel_frame",
        support_count=8,
        pad_count=24,
        cradle_cents=640000,
        fitted_on="2027-10-01",
    )


def test_yacht_rigging_plan_behaviour(behaviour) -> None:
    behaviour(
        "yacht_rigging_plan",
        "reassembled>dismantled",
        code="YRP-07",
        rig_scope="full_rig",
        mast_length_mm=24300,
        spar_count=6,
        rigging_cents=485000,
        dismantled_on="2027-09-29",
    )


def test_yacht_marine_survey_behaviour(behaviour) -> None:
    behaviour(
        "yacht_marine_survey",
        "accepted>inspected",
        code="YMS-33",
        survey_scope="full_condition",
        defect_count=3,
        moisture_bp=1240,
        survey_cents=195000,
        surveyed_on="2027-09-25",
    )


def test_yacht_customs_entry_behaviour(behaviour) -> None:
    behaviour(
        "yacht_customs_entry",
        "released>lodged",
        code="YCE-52",
        regime="temporary_admission",
        declared_value_cents=92000000,
        duty_bp=0,
        entry_cents=88000,
        lodged_on="2027-10-02",
    )


def test_yacht_berth_booking_behaviour(behaviour) -> None:
    behaviour(
        "yacht_berth_booking",
        "vacated>reserved",
        code="YBB-21",
        marina_name="Port Adriano",
        berth_length_mm=20000,
        shore_power_amps=63,
        berth_cents=142500,
        arrives_on="2027-10-18",
    )


def test_yacht_crew_delivery_behaviour(behaviour) -> None:
    behaviour(
        "yacht_crew_delivery",
        "arrived>crewed",
        code="YCD-09",
        skipper_name="M. Alvarez",
        crew_count=3,
        passage_days=6,
        delivery_cents=720000,
        departs_on="2027-10-12",
    )


def test_yacht_handover_inspection_behaviour(behaviour) -> None:
    behaviour(
        "yacht_handover_inspection",
        "signed_off>walked_through",
        code="YHI-44",
        condition="minor_wear",
        snag_count=5,
        fuel_bp=7800,
        handover_cents=36000,
        inspected_on="2027-10-19",
    )


def test_yacht_transport_reports_exact(engine: Engine, seed) -> None:
    parent = seed(
        "yacht_shipment",
        reference="YT-R1",
        vessel_type="motor_yacht",
        hull_material="grp",
        freight_cents=3850000,
    )
    cancelled = seed(
        "yacht_shipment",
        reference="YT-R2",
        vessel_type="sailing_yacht",
        hull_material="aluminium",
        freight_cents=2100000,
    )
    engine.transition(ACTOR, "yacht_shipment", cancelled["id"], "cancelled")
    child = seed(
        "yacht_cradle_plan",
        yacht_shipment=parent["id"],
        code="YCP-R1",
        cradle_type="steel_frame",
        support_count=8,
        cradle_cents=640000,
    )
    engine.transition(ACTOR, "yacht_cradle_plan", child["id"], "designed")
    engine.transition(ACTOR, "yacht_cradle_plan", child["id"], "fabricated")
    engine.transition(ACTOR, "yacht_cradle_plan", child["id"], "fitted")
    seed(
        "yacht_berth_booking",
        yacht_shipment=parent["id"],
        code="YBB-R1",
        marina_name="Port Adriano",
        berth_cents=142500,
    )
    assert yacht_transport_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "cradle_plans_by_type": {"steel_frame": 1},
        "berth_bookings_by_state": {"requested": 1},
    }
    assert yacht_transport_by_vessel_type(engine, ACTOR) == {
        "freight_cents_by_vessel_type": {"motor_yacht": 3850000},
        "freight_total_cents": 5950000,
        "freight_known": 2,
    }
    assert yacht_transport_cradle_costs(engine, ACTOR) == {
        "fitted_cradle_totals": {"cradle_cents": 640000, "support_count": 8},
        "berth_cents_by_state": {"requested": 142500},
    }
