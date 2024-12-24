"""Reports: wool_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "wool-trade-logistics-pipeline": (
            "consignments_by_state=count:wool_consignment.state",
            "wool_bale_lot_by_brand_name=count:wool_bale_lot.brand_name",
            "wool_core_test_certificate_by_state=count:wool_core_test_certificate.state",
        ),
        "wool-trade-logistics-by-wool-kind": (
            "freight_cents_by_wool_kind=totals:wool_consignment.wool_kind:freight_cents:!cancelled",
            "freight_total_cents=money:wool_consignment.freight_cents:freight_known",
        ),
        "wool-trade-logistics-bale-lot-costs": (
            "shipped_wool_bale_lot_totals=field_totals:wool_bale_lot(lot_cents,bale_count):shipped",
            "test_cents_by_state=totals:wool_core_test_certificate.state:test_cents",
        ),
    }
)
wool_trade_logistics_pipeline = REGISTRY["wool-trade-logistics-pipeline"]
wool_trade_logistics_by_wool_kind = REGISTRY["wool-trade-logistics-by-wool-kind"]
wool_trade_logistics_bale_lot_costs = REGISTRY["wool-trade-logistics-bale-lot-costs"]
