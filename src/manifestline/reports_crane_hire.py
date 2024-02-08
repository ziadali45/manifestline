"""Reports: crane_hire, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "crane-hire-pipeline": (
            "bookings_by_state=count:crane_hire_booking.state",
            "rigging_kits_by_type=count:crane_hire_rigging_kit.sling_type",
            "operator_assignments_by_state=count:crane_hire_operator_assignment.state",
        ),
        "crane-hire-by-class": (
            "hire_cents_by_class=totals:crane_hire_booking.crane_class:hire_cents:!cancelled",
            "hire_total_cents=money:crane_hire_booking.hire_cents:hire_known",
        ),
        "crane-hire-operator-costs": (
            "on_shift_totals=field_totals:crane_hire_operator_assignment(operator_cents,shift_hours):on_shift",
            "rigging_cents_by_state=totals:crane_hire_rigging_kit.state:rigging_cents",
        ),
    }
)
crane_hire_pipeline = REGISTRY["crane-hire-pipeline"]
crane_hire_by_class = REGISTRY["crane-hire-by-class"]
crane_hire_operator_costs = REGISTRY["crane-hire-operator-costs"]
