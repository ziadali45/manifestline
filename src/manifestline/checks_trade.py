"""Insurance, trade-finance, sustainability and pricing checks."""

from __future__ import annotations

from manifestline.checks_common import check_registry

SPECS = (
    "claims-unassessed=missing_ref:insurance_claim(reported)>claim_assessment.insurance_claim:"
    "reported claim has no assessment",
    "policies-expiring=stale:insurance_policy(active)@ends_on+0:ended {ends_on} still active",
    "letters-of-credit-expiring=stale:letter_of_credit(issued,amended)@expiry_on+0:"
    "expired {expiry_on}",
    "loans-overdue=stale:trade_loan(disbursed)@due_on+0:due {due_on} still disbursed",
    "shipments-without-emissions=missing_ref:shipment(delivered)>emission_record.shipment:"
    "delivered shipment has no emission record",
    "surcharges-expired-active=stale:surcharge(active)@valid_until+0:valid until {valid_until}",
)

REGISTRY = check_registry(SPECS)
