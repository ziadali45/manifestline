"""Reports: road_freight, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "haulage-pipeline",
            (
                ("orders_by_state", "count", "haulage_order", "state"),
                ("appointments_by_state", "count", "road_delivery_appointment", "state"),
                ("inspections_by_state", "count", "vehicle_inspection", "state"),
            ),
        ),
        (
            "haulage-revenue-by-pickup",
            (
                (
                    "haulage_cents_by_pickup",
                    "totals",
                    "haulage_order",
                    "pickup_place",
                    "haulage_cents",
                    ("cancelled",),
                ),
                ("haulage_total_cents", "money", "haulage_order", "haulage_cents", "haulage_known"),
            ),
        ),
        (
            "road-costs",
            (
                ("toll_cents_by_country", "totals", "road_toll", "country", "amount_cents", ()),
                (
                    "detention_totals",
                    "field_totals",
                    "road_delivery_appointment",
                    ("detention_cents", "waiting_minutes"),
                    (),
                ),
            ),
        ),
    )
)
haulage_pipeline = REGISTRY["haulage-pipeline"]
haulage_revenue_by_pickup = REGISTRY["haulage-revenue-by-pickup"]
road_costs = REGISTRY["road-costs"]
