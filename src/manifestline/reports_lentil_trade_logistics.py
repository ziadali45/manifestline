"""Reports: lentil_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "lentil-trade-logistics-pipeline": (
            "consignments_by_state=count:lentil_consignment.state",
            "lentil_harvest_lot_by_supplier_name=count:lentil_harvest_lot.supplier_name",
            "lentil_moisture_assay_by_state=count:lentil_moisture_assay.state",
        ),
        "lentil-trade-logistics-by-lentil-kind": (
            "freight_cents_by_lentil_kind="
            "totals:lentil_consignment.lentil_kind:freight_cents:!cancelled",
            "freight_total_cents=money:lentil_consignment.freight_cents:freight_known",
        ),
        "lentil-trade-logistics-harvest-lot-costs": (
            "polished_lentil_harvest_lot_totals="
            "field_totals:lentil_harvest_lot(lot_cents,bag_count):polished",
            "assay_cents_by_state=totals:lentil_moisture_assay.state:assay_cents",
        ),
    }
)
lentil_trade_logistics_pipeline = REGISTRY["lentil-trade-logistics-pipeline"]
lentil_trade_logistics_by_lentil_kind = REGISTRY["lentil-trade-logistics-by-lentil-kind"]
lentil_trade_logistics_harvest_lot_costs = REGISTRY["lentil-trade-logistics-harvest-lot-costs"]
