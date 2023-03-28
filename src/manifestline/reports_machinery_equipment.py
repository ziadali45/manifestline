"""Reports: machinery_equipment, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "machinery-equipment-pipeline",
            (
                ("shipments_by_state", "count", "machinery_shipment", "state"),
                ("acceptance_tests_by_state", "count", "machinery_acceptance_test", "state"),
                ("warranty_claims_by_state", "count", "machinery_warranty_claim", "state"),
            ),
        ),
        (
            "machinery-freight-by-machine-type",
            (
                (
                    "freight_cents_by_machine_type",
                    "totals",
                    "machinery_shipment",
                    "machine_type",
                    "freight_cents",
                    ("returned",),
                ),
                ("freight", "money", "machinery_shipment", "freight_cents"),
            ),
        ),
        (
            "machinery-test-and-warranty",
            (
                (
                    "passed_test_totals",
                    "field_totals",
                    "machinery_acceptance_test",
                    ("run_count", "fee_cents"),
                    ("passed",),
                ),
                (
                    "claim_cents_by_state",
                    "totals",
                    "machinery_warranty_claim",
                    "state",
                    "claim_cents",
                    (),
                ),
            ),
        ),
    )
)
