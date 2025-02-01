"""Outcome tests for the frozen_meat_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_frozen_meat_logistics import (
    frozen_meat_logistics_by_meat_kind,
    frozen_meat_logistics_lot_costs,
    frozen_meat_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "frozen_meat_consignment",
        "delivered>loaded",
        {
            "reference": "FRM-482",
            "meat_kind": "beef",
            "cut_form": "boxed_cuts",
            "carton_count": 1840,
            "freight_cents": 2960000,
            "ship_on": "2027-12-03",
        },
    ),
    (
        "frozen_meat_carton_lot",
        "shipped>frozen",
        {
            "code": "FCL-21",
            "lot_form": "vacuum_pack",
            "carton_count": 460,
            "lot_weight_grams": 920000000,
            "lot_cents": 388000,
            "packed_on": "2027-11-30",
        },
    ),
    (
        "frozen_meat_veterinary_certificate",
        "issued>inspected",
        {
            "code": "FVC-34",
            "abattoir_name": "Prairie export abattoir",
            "establishment_count": 2,
            "certificate_cents": 91000,
            "inspected_on": "2027-12-01",
        },
    ),
    (
        "frozen_meat_blast_freezing_run",
        "failed>freezing",
        {
            "code": "FBF-42",
            "tunnel_name": "Blast tunnel three",
            "carton_count": 460,
            "run_hours": 22,
            "freezing_cents": 132000,
            "run_on": "2027-11-29",
        },
    ),
    (
        "frozen_meat_cold_store_receipt",
        "thaw_damaged>received",
        {
            "code": "FCS-53",
            "cold_store_name": "Harbour cold store nine",
            "pallet_count": 84,
            "stored_weight_grams": 1680000000,
            "storage_cents": 204000,
            "received_on": "2027-12-04",
        },
    ),
    (
        "frozen_meat_temperature_excursion",
        "condemned>assessed",
        {
            "code": "FTE-60",
            "peak_temp_c": 9,
            "excursion_hours": 5,
            "affected_cartons": 38,
            "assessment_cents": 58000,
            "detected_on": "2027-12-05",
        },
    ),
    (
        "frozen_meat_halal_certification",
        "rejected>audited",
        {
            "code": "FHC-68",
            "certifier_name": "National halal authority",
            "slaughter_day_count": 4,
            "certification_cents": 76000,
            "audited_on": "2027-11-28",
        },
    ),
    (
        "frozen_meat_quota_licence",
        "expired>allocated",
        {
            "code": "FQL-77",
            "quota_kind": "tariff_rate",
            "quota_grams": 2500000000,
            "in_quota_duty_bp": 2000,
            "licence_cents": 43000,
            "issued_on": "2027-11-27",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_frozen_meat_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_frozen_meat_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "frozen_meat_consignment",
        {
            "reference": "FRM-482-R1",
            "meat_kind": "beef",
            "cut_form": "boxed_cuts",
            "freight_cents": 2960000,
        },
        {
            "reference": "FRM-482-R2",
            "meat_kind": "pork",
            "cut_form": "boxed_cuts",
            "freight_cents": 1740000,
        },
    )
    child = seed(
        "frozen_meat_carton_lot",
        frozen_meat_consignment=pid,
        code="FCL-21-R1",
        lot_form="vacuum_pack",
        carton_count=460,
        lot_cents=388000,
    )
    engine.transition(ACTOR, "frozen_meat_carton_lot", child["id"], "frozen")
    engine.transition(ACTOR, "frozen_meat_carton_lot", child["id"], "palletised")
    engine.transition(ACTOR, "frozen_meat_carton_lot", child["id"], "shipped")
    seed(
        "frozen_meat_veterinary_certificate",
        frozen_meat_consignment=pid,
        code="FVC-34-R1",
        certificate_cents=91000,
    )
    assert frozen_meat_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "frozen_meat_carton_lot_by_lot_form": {"vacuum_pack": 1},
        "frozen_meat_veterinary_certificate_by_state": {"applied": 1},
    }
    assert frozen_meat_logistics_by_meat_kind(engine, ACTOR) == {
        "freight_cents_by_meat_kind": {"beef": 2960000},
        "freight_total_cents": 4700000,
        "freight_known": 2,
    }
    assert frozen_meat_logistics_lot_costs(engine, ACTOR) == {
        "shipped_frozen_meat_carton_lot_totals": {
            "lot_cents": 388000,
            "carton_count": 460,
        },
        "certificate_cents_by_state": {"applied": 91000},
    }
