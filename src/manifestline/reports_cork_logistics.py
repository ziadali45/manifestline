"""Reports: cork_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cork-logistics-pipeline": (
            "consignments_by_state=count:cork_consignment.state",
            "cork_bark_harvest_lot_by_forest_name=count:cork_bark_harvest_lot.forest_name",
            "cork_tca_screening_certificate_by_state=count:cork_tca_screening_certificate.state",
        ),
        "cork-logistics-by-cork-kind": (
            "freight_cents_by_cork_kind=totals:cork_consignment.cork_kind:freight_cents:!cancelled",
            "freight_total_cents=money:cork_consignment.freight_cents:freight_known",
        ),
        "cork-logistics-bark-harvest-lot-costs": (
            "graded_cork_bark_harvest_lot_totals="
            "field_totals:cork_bark_harvest_lot(lot_cents,plank_count):graded",
            "screening_cents_by_state=totals:cork_tca_screening_certificate.state:screening_cents",
        ),
    }
)
cork_logistics_pipeline = REGISTRY["cork-logistics-pipeline"]
cork_logistics_by_cork_kind = REGISTRY["cork-logistics-by-cork-kind"]
cork_logistics_bark_harvest_lot_costs = REGISTRY["cork-logistics-bark-harvest-lot-costs"]
