"""Reports: sulphur_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "sulphur-logistics-pipeline": (
            "consignments_by_state=count:sulphur_consignment.state",
            "sulphur_recovery_lot_by_recovery_unit_name="
            "count:sulphur_recovery_lot.recovery_unit_name",
            "sulphur_purity_assay_by_state=count:sulphur_purity_assay.state",
        ),
        "sulphur-logistics-by-form-kind": (
            "freight_cents_by_form_kind="
            "totals:sulphur_consignment.form_kind:freight_cents:!cancelled",
            "freight_total_cents=money:sulphur_consignment.freight_cents:freight_known",
        ),
        "sulphur-logistics-recovery-lot-costs": (
            "accepted_sulphur_recovery_lot_totals="
            "field_totals:sulphur_recovery_lot(lot_cents,hopper_count):accepted",
            "assay_cents_by_state=totals:sulphur_purity_assay.state:assay_cents",
        ),
    }
)
sulphur_logistics_pipeline = REGISTRY["sulphur-logistics-pipeline"]
sulphur_logistics_by_form_kind = REGISTRY["sulphur-logistics-by-form-kind"]
sulphur_logistics_recovery_lot_costs = REGISTRY["sulphur-logistics-recovery-lot-costs"]
