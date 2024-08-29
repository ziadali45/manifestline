"""Reports: clinical_trial_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "clinical-trial-logistics-pipeline": (
            "shipments_by_state=count:clinical_trial_shipment.state",
            (
                "clinical_trial_return_shipment_by_return_kind="
                "count:clinical_trial_return_shipment.return_kind"
            ),
            (
                "clinical_trial_temperature_excursion_by_state="
                "count:clinical_trial_temperature_excursion.state"
            ),
        ),
        "clinical-trial-logistics-by-material-kind": (
            (
                "freight_cents_by_material_kind="
                "totals:clinical_trial_shipment.material_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:clinical_trial_shipment.freight_cents:freight_known",
        ),
        "clinical-trial-logistics-return-costs": (
            (
                "destroyed_clinical_trial_return_shipment_totals="
                "field_totals:clinical_trial_return_shipment(return_cents,shipper_count):destroyed"
            ),
            (
                "assessment_cents_by_state="
                "totals:clinical_trial_temperature_excursion.state:assessment_cents"
            ),
        ),
    }
)
clinical_trial_logistics_pipeline = REGISTRY["clinical-trial-logistics-pipeline"]
clinical_trial_logistics_by_material_kind = REGISTRY["clinical-trial-logistics-by-material-kind"]
clinical_trial_logistics_return_costs = REGISTRY["clinical-trial-logistics-return-costs"]
