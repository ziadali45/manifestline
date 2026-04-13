"""Reports: berry_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "berry-export-logistics-pipeline": (
            "consignments_by_state=count:berry_consignment.state",
            "berry_field_lot_by_field_name=count:berry_field_lot.field_name",
            "berry_firmness_assay_by_state=count:berry_firmness_assay.state",
        ),
        "berry-export-logistics-by-berry-kind": (
            "freight_cents_by_berry_kind="
            "totals:berry_consignment.berry_kind:freight_cents:!cancelled",
            "freight_total_cents=money:berry_consignment.freight_cents:freight_known",
        ),
        "berry-export-logistics-field-lot-costs": (
            "accepted_berry_field_lot_totals="
            "field_totals:berry_field_lot(fruit_cents,punnet_count):accepted",
            "testing_cents_by_state=totals:berry_firmness_assay.state:testing_cents",
        ),
    }
)
berry_export_logistics_pipeline = REGISTRY["berry-export-logistics-pipeline"]
berry_export_logistics_by_berry_kind = REGISTRY["berry-export-logistics-by-berry-kind"]
berry_export_logistics_field_lot_costs = REGISTRY["berry-export-logistics-field-lot-costs"]
