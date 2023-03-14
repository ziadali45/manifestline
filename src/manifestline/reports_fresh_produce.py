"""Reports: fresh_produce, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "fresh-produce-pipeline",
            (
                ("shipments_by_state", "count", "produce_shipment", "state"),
                ("claims_by_defect", "count", "produce_quality_claim", "defect"),
                ("lots_by_state", "count", "produce_harvest_lot", "state"),
            ),
        ),
        (
            "fresh-produce-freight-by-commodity",
            (
                (
                    "freight_cents_by_commodity",
                    "totals",
                    "produce_shipment",
                    "commodity",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("shipments_by_commodity", "count", "produce_shipment", "commodity"),
                ("freight_total", "money", "produce_shipment", "freight_cents"),
            ),
        ),
        (
            "fresh-produce-quality-costs",
            (
                (
                    "settled_claim_totals",
                    "field_totals",
                    "produce_quality_claim",
                    ("claim_cents", "affected_crates"),
                    ("settled",),
                ),
                (
                    "grading_fee_cents_by_state",
                    "totals",
                    "packhouse_grading_record",
                    "state",
                    "fee_cents",
                    ("disputed",),
                ),
            ),
        ),
    )
)
