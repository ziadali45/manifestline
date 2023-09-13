"""Practice-area reconciliation checks."""

from __future__ import annotations

from manifestline.checks_common import check_registry

SPECS = (
    "reefer-alarms-escalated=state:reefer_alarm(escalated):{severity} alarm escalated",
    "cold-chain-breaches-open=state:cold_chain_breach(detected,investigating):"
    "breach {reference} still {state}",
    "export-licences-expired-granted=stale:export_licence(granted)@valid_to+0:"
    "licence {number} expired {valid_to} still granted",
    "credit-holds-past-review=stale:credit_hold(placed,under_review,escalated)@review_on+0:"
    "hold {reference} review due {review_on}",
    "fx-deals-unsettled-past-value=stale:fx_deal(quoted,booked)@value_on+0:"
    "deal {reference} value date {value_on} still {state}",
    "onboarding-cases-stale=stale:onboarding_case(opened,documents_pending,under_review)@opened_on+30:"
    "case {reference} open since {opened_on}",
    "leases-expired-active=stale:lease_agreement(active)@ends_on+0:"
    "lease {reference} ended {ends_on} still active",
    "fumigation-overdue=stale:fumigation_order(booked,scheduled)@treatment_on+0:"
    "order {reference} treatment {treatment_on} still {state}",
)

REGISTRY = check_registry(SPECS)
