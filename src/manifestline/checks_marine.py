"""Marine checks over the inland, coastal, ferry and salvage areas."""

from __future__ import annotations

from manifestline.checks_common import check_registry

REGISTRY = check_registry(
    (
        "barge-hold-surveys-failed=state:barge_hold_survey(failed):barge hold survey {code} failed",
        "lock-transits-overdue=stale:lock_transit(booked,queued)@scheduled_on+0:"
        "lock transit {code} still {state} since {scheduled_on}",
        "short-sea-manifests-rejected=state:short_sea_manifest(rejected):"
        "short sea manifest {code} rejected",
        "cabotage-permits-expired=stale:cabotage_permit(granted)@valid_to+0:"
        "cabotage permit {code} expired {valid_to}",
        "ferry-deck-no-shows=state:vehicle_deck_booking(no_show):"
        "vehicle deck booking {code} no show",
        "unaccompanied-trailers-stored=stale:unaccompanied_trailer(stored)@dropped_on+0:"
        "unaccompanied trailer {code} stored since {dropped_on}",
        "intermodal-unit-checks-failed=state:intermodal_unit_check(failed):"
        "intermodal unit check {code} failed",
        "intermodal-capacity-held=stale:intermodal_capacity_reservation(held)@reserved_on+0:"
        "intermodal capacity {code} held since {reserved_on}",
        "disbursement-accounts-queried=state:disbursement_account(queried):"
        "disbursement account {code} queried",
        "agency-appointments-expired=stale:agency_appointment(active)@expires_on+0:"
        "agency appointment {code} expired {expires_on}",
        "fuel-quality-claims-open=state:fuel_quality_claim(filed,investigating):"
        "fuel quality claim {code} still {state}",
        "salvage-security-expired=stale:salvage_security(posted,verified)@expires_on+0:"
        "salvage security {reference} expired {expires_on}",
    )
)
