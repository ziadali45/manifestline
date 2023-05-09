"""Reports: offshore_supply, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "offshore-pipeline",
            (
                ("runs_by_state", "count", "offshore_supply_run", "state"),
                (
                    "crew_transfers_by_kind",
                    "count",
                    "offshore_crew_transfer",
                    "transfer_kind",
                ),
                ("backloads_by_state", "count", "offshore_waste_backload", "state"),
            ),
        ),
        (
            "offshore-charter-by-platform",
            (
                (
                    "charter_cents_by_platform",
                    "totals",
                    "offshore_supply_run",
                    "platform_name",
                    "charter_cents",
                    ("cancelled",),
                ),
                (
                    "charter_total_cents",
                    "money",
                    "offshore_supply_run",
                    "charter_cents",
                    "charter_known",
                ),
            ),
        ),
        (
            "offshore-costs",
            (
                (
                    "invoiced_fuel_totals",
                    "field_totals",
                    "rig_fuel_delivery",
                    ("amount_cents", "litres_count"),
                    ("invoiced",),
                ),
                (
                    "standby_cents_by_state",
                    "totals",
                    "platform_standby_charge",
                    "state",
                    "amount_cents",
                    (),
                ),
            ),
        ),
    )
)
offshore_pipeline = REGISTRY["offshore-pipeline"]
offshore_charter_by_platform = REGISTRY["offshore-charter-by-platform"]
offshore_costs = REGISTRY["offshore-costs"]
