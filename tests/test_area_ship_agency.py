"""Outcome tests for the ship_agency catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_ship_agency import (
    ship_agency_disbursement_costs,
    ship_agency_fees_by_port,
    ship_agency_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "agency_port_call",
        "sailed>pre_arrival",
        {
            "reference": "APC-501",
            "vessel_name": "MV Nile Harvest",
            "port_name": "Alexandria",
            "principal_name": "Harvest Shipping SA",
            "crew_count": 21,
            "agency_fee_cents": 485000,
            "eta_on": "2027-08-14",
        },
    ),
    (
        "disbursement_account",
        "approved>submitted",
        {
            "code": "DA-88",
            "currency_code": "USD",
            "voucher_count": 26,
            "estimated_cents": 1840000,
            "final_cents": 1792500,
            "submitted_on": "2027-08-20",
        },
    ),
    (
        "crew_change_order",
        "completed>arranged",
        {
            "code": "CCO-13",
            "agent_name": "Portside Crew Services",
            "joining_count": 4,
            "leaving_count": 4,
            "change_on": "2027-08-15",
            "service_cents": 96000,
        },
    ),
    (
        "husbandry_service",
        "closed>delivered",
        {
            "code": "HS-41",
            "service_type": "provisions",
            "supplier_name": "Med Supply Co",
            "quantity_count": 18,
            "ordered_on": "2027-08-14",
            "cost_cents": 132000,
        },
    ),
    (
        "port_clearance_filing",
        "cleared>filed",
        {
            "code": "PCF-29",
            "authority_name": "Alexandria Port Authority",
            "filing_type": "arrival",
            "document_count": 11,
            "filed_on": "2027-08-13",
            "fee_cents": 54000,
        },
    ),
    (
        "advance_funding_request",
        "reconciled>approved",
        {
            "code": "AFR-6",
            "bank_reference": "TT-884120",
            "tranche_count": 2,
            "requested_cents": 1900000,
            "received_cents": 1900000,
            "requested_on": "2027-08-10",
        },
    ),
    (
        "statement_of_facts",
        "signed>shared",
        {
            "code": "SOF-35",
            "prepared_by": "R. Aziz",
            "events_count": 42,
            "delay_minutes": 95,
            "signed_on": "2027-08-18",
            "fee_cents": 27500,
        },
    ),
    (
        "agency_appointment",
        "active>accepted",
        {
            "code": "AAP-2",
            "principal_name": "Harvest Shipping SA",
            "scope": "full",
            "appointed_on": "2027-08-01",
            "expires_on": "2028-07-31",
            "retainer_cents": 720000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_ship_agency_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_ship_agency_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "agency_port_call",
        {
            "reference": "APC-R1",
            "vessel_name": "MV Nile Harvest",
            "port_name": "Alexandria",
            "principal_name": "Harvest Shipping SA",
            "agency_fee_cents": 485000,
        },
        {
            "reference": "APC-R2",
            "vessel_name": "MV Delta Grain",
            "port_name": "Damietta",
            "principal_name": "Delta Bulk Ltd",
            "agency_fee_cents": 210000,
        },
    )
    child = seed(
        "disbursement_account",
        agency_port_call=pid,
        code="DA-R1",
        currency_code="USD",
        voucher_count=26,
        final_cents=1792500,
    )
    engine.transition(ACTOR, "disbursement_account", child["id"], "submitted")
    engine.transition(ACTOR, "disbursement_account", child["id"], "approved")
    engine.transition(ACTOR, "disbursement_account", child["id"], "settled")
    seed(
        "husbandry_service",
        agency_port_call=pid,
        code="HS-R1",
        service_type="provisions",
        supplier_name="Med Supply Co",
        cost_cents=132000,
    )
    assert ship_agency_pipeline(engine, ACTOR) == {
        "port_calls_by_state": {
            "nominated": 1,
            "cancelled": 1,
        },
        "husbandry_by_type": {
            "provisions": 1,
        },
        "clearance_filings_by_type": {},
    }
    assert ship_agency_fees_by_port(engine, ACTOR) == {
        "agency_fee_cents_by_port": {
            "Alexandria": 485000,
        },
        "agency_fee_total_cents": 695000,
        "agency_fee_known": 2,
    }
    assert ship_agency_disbursement_costs(engine, ACTOR) == {
        "settled_disbursement_totals": {
            "final_cents": 1792500,
            "voucher_count": 26,
        },
        "husbandry_cost_cents_by_state": {
            "ordered": 132000,
        },
    }
