"""Reports: aluminium_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "aluminium-logistics-pipeline": (
            "consignments_by_state=count:aluminium_consignment.state",
            "aluminium_ingot_bundle_by_temper=count:aluminium_ingot_bundle.temper",
            "aluminium_coil_inspection_by_state=count:aluminium_coil_inspection.state",
        ),
        "aluminium-logistics-by-product-form": (
            (
                "freight_cents_by_product_form="
                "totals:aluminium_consignment.product_form:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:aluminium_consignment.freight_cents:freight_known",
        ),
        "aluminium-logistics-bundle-costs": (
            (
                "shipped_aluminium_ingot_bundle_totals="
                "field_totals:aluminium_ingot_bundle(bundle_cents,ingot_count):shipped"
            ),
            "inspection_cents_by_state=totals:aluminium_coil_inspection.state:inspection_cents",
        ),
    }
)
aluminium_logistics_pipeline = REGISTRY["aluminium-logistics-pipeline"]
aluminium_logistics_by_product_form = REGISTRY["aluminium-logistics-by-product-form"]
aluminium_logistics_bundle_costs = REGISTRY["aluminium-logistics-bundle-costs"]
