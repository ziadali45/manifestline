"""Reports: solar_panel_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "solar-panel-logistics-pipeline": (
            "consignments_by_state=count:solar_panel_consignment.state",
            "solar_inverter_crate_by_inverter_kind=count:solar_inverter_crate.inverter_kind",
            "solar_panel_flash_test_by_state=count:solar_panel_flash_test.state",
        ),
        "solar-panel-logistics-by-module-kind": (
            (
                "freight_cents_by_module_kind="
                "totals:solar_panel_consignment.module_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:solar_panel_consignment.freight_cents:freight_known",
        ),
        "solar-panel-logistics-inverter-crate-costs": (
            (
                "delivered_solar_inverter_crate_totals="
                "field_totals:solar_inverter_crate(crating_cents,unit_count):delivered"
            ),
            "test_cents_by_state=totals:solar_panel_flash_test.state:test_cents",
        ),
    }
)
solar_panel_logistics_pipeline = REGISTRY["solar-panel-logistics-pipeline"]
solar_panel_logistics_by_module_kind = REGISTRY["solar-panel-logistics-by-module-kind"]
solar_panel_logistics_inverter_crate_costs = REGISTRY["solar-panel-logistics-inverter-crate-costs"]
