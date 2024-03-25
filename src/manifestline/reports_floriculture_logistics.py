"""Reports: floriculture_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "floriculture-logistics-pipeline": (
            "consignments_by_state=count:floriculture_consignment.state",
            "floriculture_quality_grade_by_grade=count:floriculture_quality_grade.grade",
            "floriculture_phytosanitary_certificate_by_state=count:"
            "floriculture_phytosanitary_certificate.state",
        ),
        "floriculture-logistics-by-flower-kind": (
            "freight_cents_by_flower_kind=totals:"
            "floriculture_consignment.flower_kind:freight_cents:!cancelled",
            "freight_total_cents=money:floriculture_consignment.freight_cents:freight_known",
        ),
        "floriculture-logistics-grading-costs": (
            "passed_floriculture_quality_grade_totals=field_totals:"
            "floriculture_quality_grade(grading_cents,bunch_count):passed",
            "certificate_cents_by_state=totals:"
            "floriculture_phytosanitary_certificate.state:certificate_cents",
        ),
    }
)
floriculture_logistics_pipeline = REGISTRY["floriculture-logistics-pipeline"]
floriculture_logistics_by_flower_kind = REGISTRY["floriculture-logistics-by-flower-kind"]
floriculture_logistics_grading_costs = REGISTRY["floriculture-logistics-grading-costs"]
