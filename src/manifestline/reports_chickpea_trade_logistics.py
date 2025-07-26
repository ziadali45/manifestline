"""Reports: chickpea_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "chickpea-trade-logistics-pipeline": (
            "consignments_by_state=count:chickpea_consignment.state",
            "chickpea_harvest_lot_by_supplier_name=count:chickpea_harvest_lot.supplier_name",
            "chickpea_moisture_assay_by_state=count:chickpea_moisture_assay.state",
        ),
        "chickpea-trade-logistics-by-chickpea-kind": (
            "freight_cents_by_chickpea_kind="
            "totals:chickpea_consignment.chickpea_kind:freight_cents:!cancelled",
            "freight_total_cents=money:chickpea_consignment.freight_cents:freight_known",
        ),
        "chickpea-trade-logistics-harvest-lot-costs": (
            "polished_chickpea_harvest_lot_totals="
            "field_totals:chickpea_harvest_lot(lot_cents,bag_count):polished",
            "assay_cents_by_state=totals:chickpea_moisture_assay.state:assay_cents",
        ),
    }
)
chickpea_trade_logistics_pipeline = REGISTRY["chickpea-trade-logistics-pipeline"]
chickpea_trade_logistics_by_chickpea_kind = REGISTRY["chickpea-trade-logistics-by-chickpea-kind"]
chickpea_trade_logistics_harvest_lot_costs = REGISTRY["chickpea-trade-logistics-harvest-lot-costs"]
