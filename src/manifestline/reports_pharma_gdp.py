"""Reports: pharma_gdp, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "pharma-gdp-pipeline",
            (
                ("shipments_by_state", "count", "pharma_shipment", "state"),
                ("excursions_by_state", "count", "excursion_assessment", "state"),
                ("batch_releases_by_state", "count", "batch_release", "state"),
            ),
        ),
        (
            "pharma-freight-by-storage-class",
            (
                (
                    "freight_cents_by_storage_class",
                    "totals",
                    "pharma_shipment",
                    "storage_class",
                    "freight_cents",
                    ("rejected",),
                ),
                ("freight", "money", "pharma_shipment", "freight_cents"),
            ),
        ),
        (
            "pharma-excursion-costs",
            (
                (
                    "closed_excursion_totals",
                    "field_totals",
                    "excursion_assessment",
                    ("cargo_value_cents", "excursion_minutes"),
                    ("closed",),
                ),
                (
                    "released_batch_value_cents_by_state",
                    "totals",
                    "batch_release",
                    "state",
                    "value_cents",
                    (),
                ),
            ),
        ),
    )
)
