"""Insurance, trade-finance, sustainability and pricing checks."""

from __future__ import annotations

from manifestline.checks_common import check_registry

SPECS = (
    (
        "missing_ref",
        "claims-unassessed",
        "insurance_claim",
        ("reported",),
        "claim_assessment",
        "insurance_claim",
        "reported claim has no assessment",
    ),
    (
        "stale",
        "policies-expiring",
        "insurance_policy",
        ("active",),
        "ends_on",
        "ended {ends_on} still active",
        (),
        0,
    ),
    (
        "stale",
        "letters-of-credit-expiring",
        "letter_of_credit",
        ("issued", "amended"),
        "expiry_on",
        "expired {expiry_on}",
        (),
        0,
    ),
    (
        "stale",
        "loans-overdue",
        "trade_loan",
        ("disbursed",),
        "due_on",
        "due {due_on} still disbursed",
        (),
        0,
    ),
    (
        "missing_ref",
        "shipments-without-emissions",
        "shipment",
        ("delivered",),
        "emission_record",
        "shipment",
        "delivered shipment has no emission record",
    ),
    (
        "stale",
        "surcharges-expired-active",
        "surcharge",
        ("active",),
        "valid_until",
        "valid until {valid_until}",
        (),
        0,
    ),
)

REGISTRY = check_registry(SPECS)
