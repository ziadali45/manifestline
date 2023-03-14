"""Reports: cross_border_parcels, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "cross-border-parcel-pipeline",
            (
                ("parcels_by_state", "count", "cross_border_parcel", "state"),
                ("declarations_by_state", "count", "parcel_customs_declaration", "state"),
                ("returns_by_state", "count", "parcel_return_shipment", "state"),
            ),
        ),
        (
            "parcel-postage-by-service",
            (
                (
                    "postage_cents_by_service",
                    "totals",
                    "cross_border_parcel",
                    "service",
                    "postage_cents",
                    ("returned",),
                ),
                ("postage", "money", "cross_border_parcel", "postage_cents"),
            ),
        ),
        (
            "parcel-duty-and-returns",
            (
                (
                    "restocked_return_totals",
                    "field_totals",
                    "parcel_return_shipment",
                    ("return_freight_cents", "weight_grams"),
                    ("restocked",),
                ),
                (
                    "duty_cents_by_state",
                    "totals",
                    "parcel_duty_payment",
                    "state",
                    "amount_cents",
                    (),
                ),
            ),
        ),
    )
)
