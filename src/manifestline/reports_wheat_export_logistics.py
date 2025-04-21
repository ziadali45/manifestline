"""Reports: wheat_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "wheat-export-logistics-pipeline": (
            "shipments_by_state=count:wheat_export_shipment.state",
            "lots_by_elevator_name=count:wheat_elevator_lot.elevator_name",
            "assays_by_state=count:wheat_quality_certificate.state",
        ),
        "wheat-export-logistics-by-wheat-kind": (
            "by_wheat_kind=totals:wheat_export_shipment.wheat_kind:freight_cents:!cancelled",
            "freight_total_cents=money:wheat_export_shipment.freight_cents:freight_known",
        ),
        "wheat-export-logistics-lot-costs": (
            "lot_totals=field_totals:wheat_elevator_lot(handling_cents,wagon_count):shipped",
            "assay_cents_by_state=totals:wheat_quality_certificate.state:test_cents",
        ),
    }
)
wheat_export_logistics_pipeline = REGISTRY["wheat-export-logistics-pipeline"]
wheat_export_logistics_by_wheat_kind = REGISTRY["wheat-export-logistics-by-wheat-kind"]
wheat_export_logistics_lot_costs = REGISTRY["wheat-export-logistics-lot-costs"]
