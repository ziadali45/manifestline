"""Reports: automotive_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "automotive-pipeline",
            (
                ("shipments_by_state", "count", "vehicle_shipment", "state"),
                ("units_by_state", "count", "vehicle_unit", "state"),
                ("damage_by_severity", "count", "vehicle_damage_report", "severity"),
            ),
        ),
        (
            "automotive-freight-by-manufacturer",
            (
                (
                    "freight_cents_by_manufacturer",
                    "totals",
                    "vehicle_shipment",
                    "manufacturer",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "vehicle_shipment", "freight_cents"),
            ),
        ),
        (
            "automotive-damage-costs",
            (
                (
                    "closed_damage_totals",
                    "field_totals",
                    "vehicle_damage_report",
                    ("repair_cents", "labour_minutes"),
                    ("closed",),
                ),
                (
                    "parts_freight_cents_by_supplier",
                    "totals",
                    "parts_shipment",
                    "supplier_name",
                    "freight_cents",
                    ("returned",),
                ),
            ),
        ),
    )
)
