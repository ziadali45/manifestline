"""Reports: shore_power_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "shore-power-operations-pipeline": (
            "connections_by_state=count:shore_power_connection.state",
            "shore_power_meter_reading_by_state=count:shore_power_meter_reading.state",
            "shore_power_fault_report_by_fault_kind=count:shore_power_fault_report.fault_kind",
        ),
        "shore-power-operations-by-supply-kind": (
            (
                "freight_cents_by_supply_kind="
                "totals:shore_power_connection.supply_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:shore_power_connection.freight_cents:freight_known",
        ),
        "shore-power-operations-metering-costs": (
            (
                "invoiced_shore_power_meter_reading_totals="
                "field_totals:shore_power_meter_reading(reading_cents,energy_units_count):invoiced"
            ),
            "repair_cents_by_state=totals:shore_power_fault_report.state:repair_cents",
        ),
    }
)
shore_power_operations_pipeline = REGISTRY["shore-power-operations-pipeline"]
shore_power_operations_by_supply_kind = REGISTRY["shore-power-operations-by-supply-kind"]
shore_power_operations_metering_costs = REGISTRY["shore-power-operations-metering-costs"]
