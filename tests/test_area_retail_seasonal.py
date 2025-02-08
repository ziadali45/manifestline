"""Outcome tests for the retail_seasonal catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_retail_seasonal import (
    retail_seasonal_by_season,
    retail_seasonal_display_costs,
    retail_seasonal_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "seasonal_retail_consignment",
        "cleared>produced",
        {
            "reference": "SR-540",
            "season": "christmas",
            "channel": "stores",
            "carton_count": 3200,
            "freight_cents": 1730000,
            "launch_on": "2027-11-15",
        },
    ),
    (
        "seasonal_store_allocation",
        "received>allocated",
        {
            "code": "SSA-14",
            "region_name": "northern region",
            "allocated_cartons": 840,
            "allocation_cents": 296000,
            "allocated_on": "2027-10-20",
        },
    ),
    (
        "seasonal_display_unit",
        "stored>approved",
        {
            "code": "SDU-38",
            "display_type": "gondola_end",
            "store_count": 126,
            "display_cents": 441000,
            "installed_on": "2027-11-10",
        },
    ),
    (
        "seasonal_markdown_plan",
        "ended>approved",
        {
            "code": "SMP-47",
            "trigger": "end_of_season",
            "markdown_bp": 4000,
            "markdown_cents": 918000,
            "starts_on": "2027-12-27",
        },
    ),
    (
        "seasonal_pop_up_site",
        "closed>leased",
        {
            "code": "SPS-22",
            "site_name": "harbour market hall",
            "trading_days": 38,
            "rent_cents": 1250000,
            "opens_on": "2027-11-20",
        },
    ),
    (
        "seasonal_returns_batch",
        "restocked>received",
        {
            "code": "SRB-71",
            "return_reason": "unsold",
            "returned_units": 1950,
            "handling_cents": 183400,
            "returned_on": "2028-01-12",
        },
    ),
    (
        "seasonal_staffing_rota",
        "completed>published",
        {
            "code": "SSR-85",
            "store_name": "city centre flagship",
            "seasonal_hires": 34,
            "training_hours": 272,
            "rota_cents": 764000,
            "starts_on": "2027-11-01",
        },
    ),
    (
        "seasonal_packaging_run",
        "delivered>proofed",
        {
            "code": "SPR-60",
            "pack_format": "gift_set",
            "pack_count": 48000,
            "packaging_cents": 529600,
            "packed_on": "2027-10-28",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_retail_seasonal_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_retail_seasonal_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "seasonal_retail_consignment",
        {
            "reference": "SR-R1",
            "season": "christmas",
            "channel": "stores",
            "freight_cents": 1730000,
        },
        {"reference": "SR-R2", "season": "halloween", "channel": "online", "freight_cents": 611000},
    )
    child = seed(
        "seasonal_display_unit",
        seasonal_retail_consignment=pid,
        code="SDU-R1",
        display_type="gondola_end",
        store_count=126,
        display_cents=441000,
    )
    engine.transition(ACTOR, "seasonal_display_unit", child["id"], "approved")
    engine.transition(ACTOR, "seasonal_display_unit", child["id"], "installed")
    seed(
        "seasonal_store_allocation",
        seasonal_retail_consignment=pid,
        code="SSA-R1",
        region_name="northern region",
        allocation_cents=296000,
    )
    assert retail_seasonal_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"planned": 1, "cancelled": 1},
        "seasonal_display_unit_by_display_type": {"gondola_end": 1},
        "seasonal_store_allocation_by_state": {"drafted": 1},
    }
    assert retail_seasonal_by_season(engine, ACTOR) == {
        "freight_cents_by_season": {"christmas": 1730000},
        "freight_total_cents": 2341000,
        "freight_known": 2,
    }
    assert retail_seasonal_display_costs(engine, ACTOR) == {
        "installed_seasonal_display_unit_totals": {"display_cents": 441000, "store_count": 126},
        "allocation_cents_by_state": {"drafted": 296000},
    }
