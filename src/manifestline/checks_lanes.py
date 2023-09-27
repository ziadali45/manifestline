"""Lane checks over the practice areas: pharma, tank, vehicle and feeder."""

from __future__ import annotations

from manifestline.checks_common import check_registry

REGISTRY = check_registry(
    (
        "pharma-quarantined=state:pharma_shipment(quarantined):"
        "pharma shipment {reference} quarantined",
        "tank-tests-failed=state:tank_periodic_test(failed):tank periodic test {code} failed",
        "vehicle-damage-open=state:vehicle_damage_report(reported,assessed):"
        "vehicle damage {reference} still {state}",
        "compound-storage-overdue=state:compound_storage(overdue):compound storage {code} overdue",
        "feeder-services-suspended=state:feeder_service(suspended):feeder service {code} suspended",
        "bond-guarantees-expired=stale:bond_guarantee_record(active)@expiry_on+0:"
        "bond guarantee {reference} expired {expiry_on}",
        "exhibition-reexports-due=stale:exhibition_customs_entry(cleared)@reexport_due_on+0:"
        "exhibition entry {reference} re-export due {reexport_due_on}",
        "relief-distributions-suspended=state:relief_distribution_record(suspended):"
        "relief distribution {reference} suspended",
    )
)
