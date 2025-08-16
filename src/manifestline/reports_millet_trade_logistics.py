"""Reports: millet_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "millet-trade-logistics-pipeline": (
            "consignments_by_state=count:millet_consignment.state",
            "millet_harvest_lot_by_supplier_name=count:millet_harvest_lot.supplier_name",
            "millet_moisture_assay_by_state=count:millet_moisture_assay.state",
        ),
        "millet-trade-logistics-by-millet-kind": (
            "freight_cents_by_millet_kind="
            "totals:millet_consignment.millet_kind:freight_cents:!cancelled",
            "freight_total_cents=money:millet_consignment.freight_cents:freight_known",
        ),
        "millet-trade-logistics-harvest-lot-costs": (
            "polished_millet_harvest_lot_totals="
            "field_totals:millet_harvest_lot(lot_cents,bag_count):polished",
            "assay_cents_by_state=totals:millet_moisture_assay.state:assay_cents",
        ),
    }
)
millet_trade_logistics_pipeline = REGISTRY["millet-trade-logistics-pipeline"]
millet_trade_logistics_by_millet_kind = REGISTRY["millet-trade-logistics-by-millet-kind"]
millet_trade_logistics_harvest_lot_costs = REGISTRY["millet-trade-logistics-harvest-lot-costs"]
