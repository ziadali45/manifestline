"""Practice-area reconciliation checks."""

from __future__ import annotations

from manifestline.checks_common import check_registry

SPECS = (
    (
        "state",
        "reefer-alarms-escalated",
        "reefer_alarm",
        ("escalated",),
        "{severity} alarm escalated",
        ("severity",),
    ),
    (
        "state",
        "cold-chain-breaches-open",
        "cold_chain_breach",
        ("detected", "investigating"),
        "breach {reference} still {state}",
        ("reference",),
    ),
    (
        "stale",
        "export-licences-expired-granted",
        "export_licence",
        ("granted",),
        "valid_to",
        "licence {number} expired {valid_to} still granted",
        ("number",),
        0,
    ),
    (
        "stale",
        "credit-holds-past-review",
        "credit_hold",
        ("placed", "under_review", "escalated"),
        "review_on",
        "hold {reference} review due {review_on}",
        ("reference",),
        0,
    ),
    (
        "stale",
        "fx-deals-unsettled-past-value",
        "fx_deal",
        ("quoted", "booked"),
        "value_on",
        "deal {reference} value date {value_on} still {state}",
        ("reference",),
        0,
    ),
    (
        "stale",
        "onboarding-cases-stale",
        "onboarding_case",
        ("opened", "documents_pending", "under_review"),
        "opened_on",
        "case {reference} open since {opened_on}",
        ("reference",),
        30,
    ),
    (
        "stale",
        "leases-expired-active",
        "lease_agreement",
        ("active",),
        "ends_on",
        "lease {reference} ended {ends_on} still active",
        ("reference",),
        0,
    ),
    (
        "stale",
        "fumigation-overdue",
        "fumigation_order",
        ("booked", "scheduled"),
        "treatment_on",
        "order {reference} treatment {treatment_on} still {state}",
        ("reference",),
        0,
    ),
)

REGISTRY = check_registry(SPECS)
