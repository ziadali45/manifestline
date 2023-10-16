"""Outcome tests for the intermodal catalogue area."""

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_intermodal import (
    intermodal_freight_by_mode_sequence,
    intermodal_pipeline,
    intermodal_transfer_costs,
)


def test_intermodal_journey_behaviour(behaviour) -> None:
    behaviour(
        "intermodal_journey",
        "delivered>booked",
        reference="IMJ-401",
        origin_terminal="Alexandria rail terminal",
        destination_terminal="Munich Riem",
        mode_sequence="sea rail road",
        freight_cents=3560000,
        starts_on="2027-07-05",
    )


def test_mode_transfer_event_behaviour(behaviour) -> None:
    behaviour(
        "mode_transfer_event",
        "transferred>lifting",
        code="MTE-33",
        from_mode="sea",
        to_mode="rail",
        terminal_name="Trieste intermodal terminal",
        handling_minutes=48,
        transferred_on="2027-07-09",
        lift_cents=64000,
    )


def test_rail_road_handover_behaviour(behaviour) -> None:
    behaviour(
        "rail_road_handover",
        "departed>arrived",
        code="RRH-17",
        handover_point="Verona Quadrante Europa",
        wagon_number="WGN-881204",
        truck_plate="IT-7742-K",
        handed_over_on="2027-07-11",
        fee_cents=29500,
    )


def test_intermodal_unit_check_behaviour(behaviour) -> None:
    behaviour(
        "intermodal_unit_check",
        "rectified>passed",
        code="IUC-52",
        unit_number="MSKU-481920-6",
        check_type="seal",
        defect_count=0,
        checked_on="2027-07-09",
        fee_cents=8500,
    )


def test_terminal_dwell_record_behaviour(behaviour) -> None:
    behaviour(
        "terminal_dwell_record",
        "departed>stored",
        code="TDR-24",
        terminal_name="Munich Riem",
        dwell_hours=39,
        free_hours=24,
        arrived_on="2027-07-12",
        storage_cents=22500,
    )


def test_combined_transport_document_behaviour(behaviour) -> None:
    behaviour(
        "combined_transport_document",
        "surrendered>issued",
        code="CTD-11",
        document_type="through_bill",
        issuer_name="Nile Intermodal BV",
        issued_on="2027-07-05",
        copies_count=3,
        fee_cents=19000,
    )


def test_intermodal_capacity_reservation_behaviour(behaviour) -> None:
    behaviour(
        "intermodal_capacity_reservation",
        "used>confirmed",
        code="ICR-38",
        operator_name="Alpine Rail Cargo",
        slots_reserved=40,
        slots_used=37,
        reserved_on="2027-07-01",
        reservation_cents=520000,
    )


def test_modal_delay_claim_behaviour(behaviour) -> None:
    behaviour(
        "modal_delay_claim",
        "paid>investigating",
        code="MDC-7",
        responsible_mode="rail",
        delay_hours=26,
        evidence_count=5,
        claimed_cents=187000,
        filed_on="2027-07-15",
    )


def test_intermodal_reports_exact(engine: Engine, seed) -> None:
    parent = seed(
        "intermodal_journey",
        reference="IMJ-R1",
        origin_terminal="Alexandria rail terminal",
        destination_terminal="Munich Riem",
        mode_sequence="sea rail road",
        freight_cents=3560000,
    )
    cancelled = seed(
        "intermodal_journey",
        reference="IMJ-R2",
        origin_terminal="Damietta terminal",
        destination_terminal="Vienna south",
        mode_sequence="sea rail",
        freight_cents=1290000,
    )
    engine.transition(ACTOR, "intermodal_journey", cancelled["id"], "cancelled")
    child = seed(
        "mode_transfer_event",
        intermodal_journey=parent["id"],
        code="MTE-R1",
        from_mode="sea",
        to_mode="rail",
        terminal_name="Trieste intermodal terminal",
        handling_minutes=48,
        lift_cents=64000,
    )
    engine.transition(ACTOR, "mode_transfer_event", child["id"], "lifting")
    engine.transition(ACTOR, "mode_transfer_event", child["id"], "transferred")
    seed(
        "modal_delay_claim",
        intermodal_journey=parent["id"],
        code="MDC-R1",
        responsible_mode="rail",
        claimed_cents=187000,
    )
    assert intermodal_pipeline(engine, ACTOR) == {
        "journeys_by_state": {
            "planned": 1,
            "cancelled": 1,
        },
        "transfers_by_from_mode": {
            "sea": 1,
        },
        "delay_claims_by_mode": {
            "rail": 1,
        },
    }
    assert intermodal_freight_by_mode_sequence(engine, ACTOR) == {
        "freight_cents_by_mode_sequence": {
            "sea rail road": 3560000,
        },
        "freight_total_cents": 4850000,
        "freight_known": 2,
    }
    assert intermodal_transfer_costs(engine, ACTOR) == {
        "transferred_lift_totals": {
            "lift_cents": 64000,
            "handling_minutes": 48,
        },
        "delay_claim_cents_by_state": {
            "filed": 187000,
        },
    }
