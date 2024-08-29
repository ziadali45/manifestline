"""Reports: edible_oil_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "edible-oil-logistics-pipeline": (
            "shipments_by_state=count:edible_oil_shipment.state",
            (
                "edible_oil_heating_order_by_heating_medium="
                "count:edible_oil_heating_order.heating_medium"
            ),
            "edible_oil_quality_certificate_by_state=count:edible_oil_quality_certificate.state",
        ),
        "edible-oil-logistics-by-oil-kind": (
            (
                "freight_cents_by_oil_kind="
                "totals:edible_oil_shipment.oil_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:edible_oil_shipment.freight_cents:freight_known",
        ),
        "edible-oil-logistics-heating-costs": (
            (
                "completed_edible_oil_heating_order_totals="
                "field_totals:edible_oil_heating_order(heating_cents,heating_hours):completed"
            ),
            (
                "certificate_cents_by_state="
                "totals:edible_oil_quality_certificate.state:certificate_cents"
            ),
        ),
    }
)
edible_oil_logistics_pipeline = REGISTRY["edible-oil-logistics-pipeline"]
edible_oil_logistics_by_oil_kind = REGISTRY["edible-oil-logistics-by-oil-kind"]
edible_oil_logistics_heating_costs = REGISTRY["edible-oil-logistics-heating-costs"]
