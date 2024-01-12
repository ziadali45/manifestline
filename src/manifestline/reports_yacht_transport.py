"""Reports: yacht_transport, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "yacht-transport-pipeline": (
            "shipments_by_state=count:yacht_shipment.state",
            "cradle_plans_by_type=count:yacht_cradle_plan.cradle_type",
            "berth_bookings_by_state=count:yacht_berth_booking.state",
        ),
        "yacht-transport-by-vessel-type": (
            "freight_cents_by_vessel_type=totals:yacht_shipment.vessel_type:freight_cents:!cancelled",
            "freight_total_cents=money:yacht_shipment.freight_cents:freight_known",
        ),
        "yacht-transport-cradle-costs": (
            "fitted_cradle_totals=field_totals:yacht_cradle_plan(cradle_cents,support_count):fitted",
            "berth_cents_by_state=totals:yacht_berth_booking.state:berth_cents",
        ),
    }
)
yacht_transport_pipeline = REGISTRY["yacht-transport-pipeline"]
yacht_transport_by_vessel_type = REGISTRY["yacht-transport-by-vessel-type"]
yacht_transport_cradle_costs = REGISTRY["yacht-transport-cradle-costs"]
