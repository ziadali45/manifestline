"""Reports: urea_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "urea-logistics-pipeline": (
            "consignments_by_state=count:urea_consignment.state",
            "urea_plant_lot_by_plant_name=count:urea_plant_lot.plant_name",
            "urea_nitrogen_assay_by_state=count:urea_nitrogen_assay.state",
        ),
        "urea-logistics-by-grade-kind": (
            "freight_cents_by_grade_kind="
            "totals:urea_consignment.grade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:urea_consignment.freight_cents:freight_known",
        ),
        "urea-logistics-plant-lot-costs": (
            "accepted_urea_plant_lot_totals="
            "field_totals:urea_plant_lot(lot_cents,pallet_count):accepted",
            "assay_cents_by_state=totals:urea_nitrogen_assay.state:assay_cents",
        ),
    }
)
urea_logistics_pipeline = REGISTRY["urea-logistics-pipeline"]
urea_logistics_by_grade_kind = REGISTRY["urea-logistics-by-grade-kind"]
urea_logistics_plant_lot_costs = REGISTRY["urea-logistics-plant-lot-costs"]
