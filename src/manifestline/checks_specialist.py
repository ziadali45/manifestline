"""Specialist checks: one exception check per specialist freight area."""

from __future__ import annotations

from manifestline.checks_common import check_registry

REGISTRY = check_registry(
    (
        "cement-quality-tests-failed=state:aggregate_quality_test(failed):"
        "aggregate quality test {code} failed",
        "film-dailies-failed=state:film_dailies_transfer(failed):"
        "film dailies transfer {code} failed",
        "sports-doping-kits-unsealed=stale:sports_anti_doping_kit(issued,collected)"
        "@collected_on+2:sports anti-doping kit {code} still {state} since {collected_on}",
        "orchestra-rehearsals-unconfirmed=stale:orchestra_rehearsal_booking(requested)"
        "@rehearsal_on+0:orchestra rehearsal {code} unconfirmed for {rehearsal_on}",
        "motorsport-carnets-expired=state:motorsport_carnet(expired):"
        "motorsport carnet {code} expired {valid_until}",
        "satellite-shock-alarms-unreviewed=stale:satellite_shock_logger(recording,downloaded)"
        "@armed_on+7:satellite shock logger {code} still {state} since {armed_on}",
        "battery-quarantine-open=state:traction_battery_quarantine(reported,isolated,assessed):"
        "traction battery quarantine {code} still {state}",
        "hydrogen-leak-tests-failed=state:hydrogen_leak_test(failed):"
        "hydrogen leak test {code} failed",
        "carbon-leaks-escalated=state:co2_leak_response(escalated):"
        "carbon leak response {code} escalated",
        "hospital-loan-units-overdue=state:hospital_loan_unit(overdue):"
        "hospital loan unit {code} overdue",
        "lab-cold-chain-breached=state:lab_cold_chain_log(breached):"
        "lab cold chain log {code} breached",
        "retail-markdowns-stale=stale:seasonal_markdown_plan(live)@starts_on+30:"
        "seasonal markdown plan {code} live since {starts_on}",
        "yacht-customs-held=state:yacht_customs_entry(held):yacht customs entry {code} held",
        "aero-engine-borescopes-escalated=state:aero_engine_borescope_report(escalated):"
        "aero engine borescope report {code} escalated",
        "crane-ground-checks-failed=state:crane_hire_ground_check(failed):"
        "crane hire ground check {code} failed",
        "modular-foundations-not-ready=state:modular_foundation_readiness(not_ready):"
        "modular foundation readiness {code} not ready",
    )
)
