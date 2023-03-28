"""Reports: recycling_metals, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "recycling-metals-pipeline",
            (
                ("shipments_by_state", "count", "recycled_metal_shipment", "state"),
                ("assay_certificates_by_state", "count", "metal_assay_certificate", "state"),
                ("contamination_claims_by_state", "count", "metal_contamination_claim", "state"),
            ),
        ),
        (
            "recycled-metal-freight-by-metal",
            (
                (
                    "freight_cents_by_metal",
                    "totals",
                    "recycled_metal_shipment",
                    "metal",
                    "freight_cents",
                    ("rejected",),
                ),
                ("freight", "money", "recycled_metal_shipment", "freight_cents"),
            ),
        ),
        (
            "metal-assay-and-claims",
            (
                (
                    "certified_assay_totals",
                    "field_totals",
                    "metal_assay_certificate",
                    ("purity_bp", "fee_cents"),
                    ("certified",),
                ),
                (
                    "claim_cents_by_state",
                    "totals",
                    "metal_contamination_claim",
                    "state",
                    "claim_cents",
                    (),
                ),
            ),
        ),
    )
)
