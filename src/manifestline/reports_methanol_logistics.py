"""Reports: methanol_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "methanol-logistics-pipeline": (
            "consignments_by_state=count:methanol_consignment.state",
            "shore_tank_lot_by_terminal_name=count:methanol_shore_tank_lot.terminal_name",
            "purity_assays_by_state=count:methanol_purity_assay.state",
        ),
        "methanol-logistics-by-grade-kind": (
            "freight_cents_by_grade_kind=totals:methanol_consignment.grade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:methanol_consignment.freight_cents:freight_known",
        ),
        "methanol-logistics-shore-tank-lot-costs": (
            "loaded_shore_tank_lot_totals=field_totals:methanol_shore_tank_lot(lot_cents,tank_count):loaded",
            "assay_cents_by_state=totals:methanol_purity_assay.state:assay_cents",
        ),
    }
)
methanol_logistics_pipeline = REGISTRY["methanol-logistics-pipeline"]
methanol_logistics_by_grade_kind = REGISTRY["methanol-logistics-by-grade-kind"]
methanol_logistics_shore_tank_lot_costs = REGISTRY["methanol-logistics-shore-tank-lot-costs"]
