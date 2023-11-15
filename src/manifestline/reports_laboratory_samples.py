"""Reports: laboratory_samples, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "laboratory-samples-pipeline": (
            "consignments_by_state=count:lab_sample_consignment.state",
            "lab_assay_run_by_assay_type=count:lab_assay_run.assay_type",
            "lab_accession_record_by_state=count:lab_accession_record.state",
        ),
        "laboratory-samples-by-type": (
            "freight_cents_by_sample_type=totals:lab_sample_consignment.sample_type:freight_cents:!cancelled",
            "freight_total_cents=money:lab_sample_consignment.freight_cents:freight_known",
        ),
        "laboratory-samples-assay-costs": (
            "running_lab_assay_run_totals=field_totals:lab_assay_run(assay_cents,replicate_count):running",
            "accession_cents_by_state=totals:lab_accession_record.state:accession_cents",
        ),
    }
)
laboratory_samples_pipeline = REGISTRY["laboratory-samples-pipeline"]
laboratory_samples_by_type = REGISTRY["laboratory-samples-by-type"]
laboratory_samples_assay_costs = REGISTRY["laboratory-samples-assay-costs"]
