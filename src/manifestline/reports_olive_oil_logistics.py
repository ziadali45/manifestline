"""Reports: olive_oil_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "olive-oil-logistics-pipeline": (
            "consignments_by_state=count:olive_oil_consignment.state",
            "olive_pressing_batch_by_mill_name=count:olive_pressing_batch.mill_name",
            "olive_oil_acidity_assay_by_state=count:olive_oil_acidity_assay.state",
        ),
        "olive-oil-logistics-by-oil-grade": (
            "freight_cents_by_oil_grade="
            "totals:olive_oil_consignment.oil_grade:freight_cents:!cancelled",
            "freight_total_cents=money:olive_oil_consignment.freight_cents:freight_known",
        ),
        "olive-oil-logistics-pressing-batch-costs": (
            "settled_olive_pressing_batch_totals="
            "field_totals:olive_pressing_batch(pressing_cents,oil_grams):settled",
            "assay_cents_by_state=totals:olive_oil_acidity_assay.state:assay_cents",
        ),
    }
)
olive_oil_logistics_pipeline = REGISTRY["olive-oil-logistics-pipeline"]
olive_oil_logistics_by_oil_grade = REGISTRY["olive-oil-logistics-by-oil-grade"]
olive_oil_logistics_pressing_batch_costs = REGISTRY["olive-oil-logistics-pressing-batch-costs"]
