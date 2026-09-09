"""Reports: blood_product_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "blood-product-logistics-pipeline": (
            "consignments_by_state=count:blood_product_consignment.state",
            "blood_product_donation_lot_by_centre_name="
            "count:blood_product_donation_lot.centre_name",
            "blood_product_compatibility_assay_by_state="
            "count:blood_product_compatibility_assay.state",
        ),
        "blood-product-logistics-by-component-kind": (
            "freight_cents_by_component_kind=totals:blood_product_consignment."
            "component_kind:freight_cents:!cancelled",
            "freight_total_cents=money:blood_product_consignment.freight_cents:freight_known",
        ),
        "blood-product-logistics-donation-lot-costs": (
            "cleared_blood_product_donation_lot_totals="
            "field_totals:blood_product_donation_lot(collection_cents,cooler_count):cleared",
            "assay_cents_by_state=totals:blood_product_compatibility_assay.state:assay_cents",
        ),
    }
)
blood_product_logistics_pipeline = REGISTRY["blood-product-logistics-pipeline"]
blood_product_logistics_by_component_kind = REGISTRY["blood-product-logistics-by-component-kind"]
blood_product_logistics_donation_lot_costs = REGISTRY["blood-product-logistics-donation-lot-costs"]
