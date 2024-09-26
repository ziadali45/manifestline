"""Reports: nickel_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "nickel-logistics-pipeline": (
            "consignments_by_state=count:nickel_consignment.state",
            "nickel_cathode_bundle_by_bundle_form=count:nickel_cathode_bundle.bundle_form",
            "nickel_assay_certificate_by_state=count:nickel_assay_certificate.state",
        ),
        "nickel-logistics-by-product-form": (
            (
                "freight_cents_by_product_form="
                "totals:nickel_consignment.product_form:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:nickel_consignment.freight_cents:freight_known",
        ),
        "nickel-logistics-bundle-costs": (
            (
                "shipped_nickel_cathode_bundle_totals="
                "field_totals:nickel_cathode_bundle(bundle_cents,plate_count):shipped"
            ),
            "assay_cents_by_state=totals:nickel_assay_certificate.state:assay_cents",
        ),
    }
)
nickel_logistics_pipeline = REGISTRY["nickel-logistics-pipeline"]
nickel_logistics_by_product_form = REGISTRY["nickel-logistics-by-product-form"]
nickel_logistics_bundle_costs = REGISTRY["nickel-logistics-bundle-costs"]
