"""Reports: rail_wagon_leasing, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "rail-wagon-leasing-pipeline": (
            "consignments_by_state=count:rail_wagon_lease.state",
            "rail_wagon_maintenance_job_by_job_kind=count:rail_wagon_maintenance_job.job_kind",
            "rail_wagon_inspection_by_state=count:rail_wagon_inspection.state",
        ),
        "rail-wagon-leasing-by-wagon-kind": (
            "freight_cents_by_wagon_kind=totals:rail_wagon_lease.wagon_kind:"
            "freight_cents:!cancelled",
            "freight_total_cents=money:rail_wagon_lease.freight_cents:freight_known",
        ),
        "rail-wagon-leasing-maintenance-costs": (
            "completed_rail_wagon_maintenance_job_totals=field_totals:"
            "rail_wagon_maintenance_job(maintenance_cents,parts_count):completed",
            "inspection_cents_by_state=totals:rail_wagon_inspection.state:inspection_cents",
        ),
    }
)
rail_wagon_leasing_pipeline = REGISTRY["rail-wagon-leasing-pipeline"]
rail_wagon_leasing_by_wagon_kind = REGISTRY["rail-wagon-leasing-by-wagon-kind"]
rail_wagon_leasing_maintenance_costs = REGISTRY["rail-wagon-leasing-maintenance-costs"]
