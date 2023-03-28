"""Lane checks over the practice areas: pharma, tank, vehicle and feeder."""

from __future__ import annotations

from manifestline.checks_common import check_registry

REGISTRY = check_registry(
    (
        (
            "state",
            "pharma-quarantined",
            "pharma_shipment",
            ("quarantined",),
            "pharma shipment {reference} quarantined",
            ("reference",),
        ),
        (
            "state",
            "tank-tests-failed",
            "tank_periodic_test",
            ("failed",),
            "tank periodic test {code} failed",
            ("code",),
        ),
        (
            "state",
            "vehicle-damage-open",
            "vehicle_damage_report",
            ("reported", "assessed"),
            "vehicle damage {reference} still {state}",
            ("reference",),
        ),
        (
            "state",
            "compound-storage-overdue",
            "compound_storage",
            ("overdue",),
            "compound storage {code} overdue",
            ("code",),
        ),
        (
            "state",
            "feeder-services-suspended",
            "feeder_service",
            ("suspended",),
            "feeder service {code} suspended",
            ("code",),
        ),
        (
            "stale",
            "bond-guarantees-expired",
            "bond_guarantee_record",
            ("active",),
            "expiry_on",
            "bond guarantee {reference} expired {expiry_on}",
            ("reference",),
            0,
        ),
        (
            "stale",
            "exhibition-reexports-due",
            "exhibition_customs_entry",
            ("cleared",),
            "reexport_due_on",
            "exhibition entry {reference} re-export due {reexport_due_on}",
            ("reference",),
            0,
        ),
        (
            "state",
            "relief-distributions-suspended",
            "relief_distribution_record",
            ("suspended",),
            "relief distribution {reference} suspended",
            ("reference",),
        ),
    )
)
