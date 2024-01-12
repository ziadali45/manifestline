"""Reports: battery_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "battery-logistics-pipeline": (
            "consignments_by_state=count:traction_battery_consignment.state",
            "traction_battery_second_life_by_grade=count:traction_battery_second_life.grade",
            "traction_battery_thermal_case_by_state=count:traction_battery_thermal_case.state",
        ),
        "battery-logistics-by-chemistry": (
            "freight_cents_by_chemistry=totals:traction_battery_consignment.chemistry:freight_cents:!cancelled",
            "freight_total_cents=money:traction_battery_consignment.freight_cents:freight_known",
        ),
        "battery-logistics-second-life-costs": (
            "graded_traction_battery_second_life_totals=field_totals:traction_battery_second_life(assessment_cents,module_count):graded",
            "case_cents_by_state=totals:traction_battery_thermal_case.state:case_cents",
        ),
    }
)
battery_logistics_pipeline = REGISTRY["battery-logistics-pipeline"]
battery_logistics_by_chemistry = REGISTRY["battery-logistics-by-chemistry"]
battery_logistics_second_life_costs = REGISTRY["battery-logistics-second-life-costs"]
