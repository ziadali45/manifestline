"""Reports: pallet_pooling, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "pallet-pooling-pipeline",
            (
                ("accounts_by_state", "count", "pallet_pool_account", "state"),
                ("issues_by_state", "count", "pallet_issue", "state"),
                ("returns_by_state", "count", "pallet_return", "state"),
            ),
        ),
        (
            "pallet-pooling-deposits-by-kind",
            (
                (
                    "deposit_cents_by_kind",
                    "totals",
                    "pallet_pool_account",
                    "pallet_kind",
                    "deposit_cents",
                    ("closed",),
                ),
                (
                    "deposit_total_cents",
                    "money",
                    "pallet_pool_account",
                    "deposit_cents",
                    "deposit_known",
                ),
            ),
        ),
        (
            "pallet-pooling-flows",
            (
                (
                    "credited_return_totals",
                    "field_totals",
                    "pallet_return",
                    ("credit_cents", "returned_count"),
                    ("credited",),
                ),
                (
                    "loss_claim_cents_by_state",
                    "totals",
                    "pallet_loss_claim",
                    "state",
                    "claim_cents",
                    (),
                ),
            ),
        ),
    )
)
pallet_pooling_pipeline = REGISTRY["pallet-pooling-pipeline"]
pallet_pooling_deposits_by_kind = REGISTRY["pallet-pooling-deposits-by-kind"]
pallet_pooling_flows = REGISTRY["pallet-pooling-flows"]
