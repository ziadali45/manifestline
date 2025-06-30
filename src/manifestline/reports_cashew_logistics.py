"""Reports: cashew_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cashew-logistics-pipeline": (
            "consignments_by_state=count:cashew_consignment.state",
            "cashew_raw_nut_lot_by_supplier_name=count:cashew_raw_nut_lot.supplier_name",
            "cashew_kernel_grading_by_state=count:cashew_kernel_grading.state",
        ),
        "cashew-logistics-by-kernel-grade": (
            "freight_cents_by_kernel_grade="
            "totals:cashew_consignment.kernel_grade:freight_cents:!cancelled",
            "freight_total_cents=money:cashew_consignment.freight_cents:freight_known",
        ),
        "cashew-logistics-raw-nut-lot-costs": (
            "peeled_cashew_raw_nut_lot_totals="
            "field_totals:cashew_raw_nut_lot(lot_cents,bag_count):peeled",
            "grading_cents_by_state=totals:cashew_kernel_grading.state:grading_cents",
        ),
    }
)
cashew_logistics_pipeline = REGISTRY["cashew-logistics-pipeline"]
cashew_logistics_by_kernel_grade = REGISTRY["cashew-logistics-by-kernel-grade"]
cashew_logistics_raw_nut_lot_costs = REGISTRY["cashew-logistics-raw-nut-lot-costs"]
