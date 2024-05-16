"""Reports: cotton_trade, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cotton-trade-pipeline": (
            "contracts_by_state=count:cotton_contract.state",
            "cotton_bale_lot_by_grade=count:cotton_bale_lot.grade",
            "cotton_fibre_test_by_state=count:cotton_fibre_test.state",
        ),
        "cotton-trade-by-staple-class": (
            (
                "freight_cents_by_staple_class="
                "totals:cotton_contract.staple_class:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:cotton_contract.freight_cents:freight_known",
        ),
        "cotton-trade-lot-costs": (
            (
                "shipped_cotton_bale_lot_totals="
                "field_totals:cotton_bale_lot(lot_cents,bale_count):shipped"
            ),
            "test_cents_by_state=totals:cotton_fibre_test.state:test_cents",
        ),
    }
)
cotton_trade_pipeline = REGISTRY["cotton-trade-pipeline"]
cotton_trade_by_staple_class = REGISTRY["cotton-trade-by-staple-class"]
cotton_trade_lot_costs = REGISTRY["cotton-trade-lot-costs"]
