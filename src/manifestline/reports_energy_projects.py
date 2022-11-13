"""Reports: energy_projects, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "energy-project-pipeline",
            (
                ("cargo_by_state", "count", "energy_project_cargo", "state"),
                ("turbine_lifts_by_state", "count", "wind_turbine_lift", "state"),
                ("battery_deliveries_by_state", "count", "battery_storage_delivery", "state"),
            ),
        ),
        (
            "energy-freight-by-sector",
            (
                (
                    "freight_cents_by_sector",
                    "totals",
                    "energy_project_cargo",
                    "sector",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "energy_project_cargo", "freight_cents"),
            ),
        ),
        (
            "energy-lift-and-loadout-costs",
            (
                (
                    "bolted_lift_totals",
                    "field_totals",
                    "wind_turbine_lift",
                    ("lift_cents", "nacelle_grams"),
                    ("bolted",),
                ),
                (
                    "loadout_cents_by_state",
                    "totals",
                    "offshore_module_loadout",
                    "state",
                    "loadout_cents",
                    (),
                ),
            ),
        ),
    )
)
