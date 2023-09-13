"""Marine2 checks: offshore, towage, pilotage and allied exceptions."""

from __future__ import annotations

from manifestline.checks_common import check_registry

REGISTRY = check_registry(
    (
        "offshore-standby-disputed=state:platform_standby_charge(disputed):"
        "offshore standby charge {reference} disputed",
        "tow-wires-failed=state:tow_wire_inspection(failed):tow wire inspection {code} failed",
        "towage-invoices-overdue=stale:towage_invoice_line(issued,disputed)@due_on+0:"
        "towage invoice {reference} overdue since {due_on}",
        "pilot-incidents-escalated=state:pilot_incident_report(escalated):"
        "pilot incident {reference} escalated",
        "empty-lease-returns-rejected=state:empty_lease_return(rejected):"
        "empty lease return {code} rejected",
        "pallet-accounts-suspended=state:pallet_pool_account(suspended):"
        "pallet pool account {reference} suspended",
        "pallet-losses-open=state:pallet_loss_claim(raised,investigating):"
        "pallet loss claim {reference} still {state}",
        "hazmat-package-checks-failed=state:hazmat_package_check(failed):"
        "hazmat package check {code} failed",
        "dg-emergencies-open=state:dg_emergency_response(raised,responding):"
        "dangerous goods emergency {code} still {state}",
        "transit-seals-broken=state:transit_seal_check(broken):transit seal check {code} broken",
        "transit-debts-open=state:transit_debt_notice(raised,notified):"
        "transit debt notice {code} still {state}",
        "ftz-licences-expired=stale:ftz_operator_licence(granted,renewed)@expires_on+0:"
        "ftz operator licence {code} expired {expires_on}",
        "ftz-inventory-discrepancies=state:ftz_inventory_count(discrepancy):"
        "ftz inventory count {code} has a discrepancy",
        "ballast-samples-non-compliant=state:ballast_sampling_record(non_compliant):"
        "ballast sample {code} non-compliant",
        "crew-medicals-expired=stale:crew_medical_certificate(fit)@expires_on+0:"
        "crew medical {code} expired {expires_on}",
        "defence-routes-blocked=state:defence_route_clearance(blocked):"
        "defence route clearance {code} blocked",
    )
)
