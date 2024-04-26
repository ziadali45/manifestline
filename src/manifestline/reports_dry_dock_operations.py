"""Reports: dry_dock_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "dry-dock-operations-pipeline": (
            "bookings_by_state=count:drydock_booking.state",
            "drydock_coating_run_by_coating_kind=count:drydock_coating_run.coating_kind",
            "drydock_hull_survey_by_state=count:drydock_hull_survey.state",
        ),
        "dry-dock-operations-by-vessel-kind": (
            (
                "freight_cents_by_vessel_kind=totals:drydock_booking.vessel_kind:freight_cents"
                ":!cancelled"
            ),
            "freight_total_cents=money:drydock_booking.freight_cents:freight_known",
        ),
        "dry-dock-operations-coating-costs": (
            (
                "cured_drydock_coating_run_totals=field_totals"
                ":drydock_coating_run(coating_cents,panel_count):cured"
            ),
            "survey_cents_by_state=totals:drydock_hull_survey.state:survey_cents",
        ),
    }
)
dry_dock_operations_pipeline = REGISTRY["dry-dock-operations-pipeline"]
dry_dock_operations_by_vessel_kind = REGISTRY["dry-dock-operations-by-vessel-kind"]
dry_dock_operations_coating_costs = REGISTRY["dry-dock-operations-coating-costs"]
