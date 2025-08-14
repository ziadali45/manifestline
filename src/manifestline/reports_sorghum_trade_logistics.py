"""Reports: sorghum_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "sorghum-trade-logistics-pipeline": (
            "consignments_by_state=count:sorghum_consignment.state",
            "sorghum_harvest_lot_by_supplier_name=count:sorghum_harvest_lot.supplier_name",
            "sorghum_tannin_assay_by_state=count:sorghum_tannin_assay.state",
        ),
        "sorghum-trade-logistics-by-sorghum-kind": (
            "freight_cents_by_sorghum_kind="
            "totals:sorghum_consignment.sorghum_kind:freight_cents:!cancelled",
            "freight_total_cents=money:sorghum_consignment.freight_cents:freight_known",
        ),
        "sorghum-trade-logistics-harvest-lot-costs": (
            "polished_sorghum_harvest_lot_totals="
            "field_totals:sorghum_harvest_lot(lot_cents,bag_count):polished",
            "assay_cents_by_state=totals:sorghum_tannin_assay.state:assay_cents",
        ),
    }
)
sorghum_trade_logistics_pipeline = REGISTRY["sorghum-trade-logistics-pipeline"]
sorghum_trade_logistics_by_sorghum_kind = REGISTRY["sorghum-trade-logistics-by-sorghum-kind"]
sorghum_trade_logistics_harvest_lot_costs = REGISTRY["sorghum-trade-logistics-harvest-lot-costs"]
