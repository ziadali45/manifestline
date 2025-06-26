"""Reports: coking_coal_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "coking-coal-logistics-pipeline": (
            "shipments_by_state=count:coking_coal_shipment.state",
            "lots_by_plant_name=count:coking_coal_wash_lot.plant_name",
            "assays_by_state=count:coking_coal_quality_certificate.state",
        ),
        "coking-coal-logistics-by-coal-kind": (
            "by_coal_kind=totals:coking_coal_shipment.coal_kind:freight_cents:!cancelled",
            "freight_total_cents=money:coking_coal_shipment.freight_cents:freight_known",
        ),
        "coking-coal-logistics-lot-costs": (
            "lot_totals=field_totals:coking_coal_wash_lot(washing_cents,wagon_count):stockpiled",
            "assay_cents_by_state=totals:coking_coal_quality_certificate.state:test_cents",
        ),
    }
)
coking_coal_logistics_pipeline = REGISTRY["coking-coal-logistics-pipeline"]
coking_coal_logistics_by_coal_kind = REGISTRY["coking-coal-logistics-by-coal-kind"]
coking_coal_logistics_lot_costs = REGISTRY["coking-coal-logistics-lot-costs"]
