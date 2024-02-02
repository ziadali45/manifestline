"""Reports: subsea_cable_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "subsea-cable-logistics-pipeline": (
            "projects_by_state=count:subsea_cable_project.state",
            "subsea_cable_drum_load_by_drum_kind=count:subsea_cable_drum_load.drum_kind",
            "subsea_cable_lay_operation_by_state=count:subsea_cable_lay_operation.state",
        ),
        "subsea-cable-logistics-by-cable-kind": (
            (
                "freight_cents_by_cable_kind=totals:"
                "subsea_cable_project.cable_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:subsea_cable_project.freight_cents:freight_known",
        ),
        "subsea-cable-logistics-drum-load-costs": (
            (
                "shipped_subsea_cable_drum_load_totals=field_totals:"
                "subsea_cable_drum_load(loading_cents,drum_count):shipped"
            ),
            "lay_cents_by_state=totals:subsea_cable_lay_operation.state:lay_cents",
        ),
    }
)
subsea_cable_logistics_pipeline = REGISTRY["subsea-cable-logistics-pipeline"]
subsea_cable_logistics_by_cable_kind = REGISTRY["subsea-cable-logistics-by-cable-kind"]
subsea_cable_logistics_drum_load_costs = REGISTRY["subsea-cable-logistics-drum-load-costs"]
