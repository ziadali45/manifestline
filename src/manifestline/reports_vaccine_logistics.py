"""Reports: vaccine_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "vaccine-logistics-pipeline": (
            "consignments_by_state=count:vaccine_consignment.state",
            "vaccine_batch_lot_by_facility_name=count:vaccine_batch_lot.facility_name",
            "vaccine_potency_assay_by_state=count:vaccine_potency_assay.state",
        ),
        "vaccine-logistics-by-vaccine-kind": (
            "freight_cents_by_vaccine_kind=totals:vaccine_consignment."
            "vaccine_kind:freight_cents:!cancelled",
            "freight_total_cents=money:vaccine_consignment.freight_cents:freight_known",
        ),
        "vaccine-logistics-batch-lot-costs": (
            "released_vaccine_batch_lot_totals="
            "field_totals:vaccine_batch_lot(batch_cents,shipper_count):released",
            "assay_cents_by_state=totals:vaccine_potency_assay.state:assay_cents",
        ),
    }
)
vaccine_logistics_pipeline = REGISTRY["vaccine-logistics-pipeline"]
vaccine_logistics_by_vaccine_kind = REGISTRY["vaccine-logistics-by-vaccine-kind"]
vaccine_logistics_batch_lot_costs = REGISTRY["vaccine-logistics-batch-lot-costs"]
