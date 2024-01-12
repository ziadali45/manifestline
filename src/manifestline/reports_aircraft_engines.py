"""Reports: aircraft_engines, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "aircraft-engines-pipeline": (
            "consignments_by_state=count:aero_engine_consignment.state",
            "stands_by_type=count:aero_engine_stand_allocation.stand_type",
            "test_slots_by_state=count:aero_engine_test_cell_slot.state",
        ),
        "aircraft-engines-by-family": (
            "freight_cents_by_family=totals:aero_engine_consignment.engine_family:freight_cents:!cancelled",
            "freight_total_cents=money:aero_engine_consignment.freight_cents:freight_known",
        ),
        "aircraft-engines-stand-costs": (
            "in_use_stand_totals=field_totals:aero_engine_stand_allocation(stand_cents,caster_count):in_use",
            "test_cents_by_state=totals:aero_engine_test_cell_slot.state:test_cents",
        ),
    }
)
aircraft_engines_pipeline = REGISTRY["aircraft-engines-pipeline"]
aircraft_engines_by_family = REGISTRY["aircraft-engines-by-family"]
aircraft_engines_stand_costs = REGISTRY["aircraft-engines-stand-costs"]
