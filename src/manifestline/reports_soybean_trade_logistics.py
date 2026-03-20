"""Reports: soybean_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "soybean-trade-logistics-pipeline": (
            "consignments_by_state=count:soybean_consignment.state",
            "soybean_harvest_lot_by_supplier_name=count:soybean_harvest_lot.supplier_name",
            "soybean_protein_assay_by_state=count:soybean_protein_assay.state",
        ),
        "soybean-trade-logistics-by-soybean-kind": (
            "freight_cents_by_soybean_kind="
            "totals:soybean_consignment.soybean_kind:freight_cents:!cancelled",
            "freight_total_cents=money:soybean_consignment.freight_cents:freight_known",
        ),
        "soybean-trade-logistics-harvest-lot-costs": (
            "graded_soybean_harvest_lot_totals="
            "field_totals:soybean_harvest_lot(lot_cents,bag_count):graded",
            "assay_cents_by_state=totals:soybean_protein_assay.state:assay_cents",
        ),
    }
)
soybean_trade_logistics_pipeline = REGISTRY["soybean-trade-logistics-pipeline"]
soybean_trade_logistics_by_soybean_kind = REGISTRY["soybean-trade-logistics-by-soybean-kind"]
soybean_trade_logistics_harvest_lot_costs = REGISTRY["soybean-trade-logistics-harvest-lot-costs"]
