"""Reports: ethanol_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "ethanol-logistics-pipeline": (
            "consignments_by_state=count:ethanol_consignment.state",
            "ethanol_distillery_lot_by_distillery_name="
            "count:ethanol_distillery_lot.distillery_name",
            "ethanol_purity_assay_by_state=count:ethanol_purity_assay.state",
        ),
        "ethanol-logistics-by-grade-kind": (
            "freight_cents_by_grade_kind="
            "totals:ethanol_consignment.grade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:ethanol_consignment.freight_cents:freight_known",
        ),
        "ethanol-logistics-distillery-lot-costs": (
            "accepted_ethanol_distillery_lot_totals="
            "field_totals:ethanol_distillery_lot(lot_cents,tank_count):accepted",
            "assay_cents_by_state=totals:ethanol_purity_assay.state:assay_cents",
        ),
    }
)
ethanol_logistics_pipeline = REGISTRY["ethanol-logistics-pipeline"]
ethanol_logistics_by_grade_kind = REGISTRY["ethanol-logistics-by-grade-kind"]
ethanol_logistics_distillery_lot_costs = REGISTRY["ethanol-logistics-distillery-lot-costs"]
