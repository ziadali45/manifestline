"""specialist checks: one exception check per new freight area."""

from __future__ import annotations

from manifestline.checks_common import check_registry

REGISTRY = check_registry(
    (
        "canal-convoy-slots-undeparted=stale:canal_transit_convoy_slot(allocated,marshalled)"
        "@slot_on+0:canal convoy slot {code} still {state} for {slot_on}",
        "offshore-wind-cable-pull-ins-failed=state:offshore_wind_cable_pull_in(failed):"
        "offshore wind cable pull-in {code} failed",
        "polar-ice-chart-briefings-unreviewed=stale:polar_ice_chart_briefing(issued)"
        "@issued_on+2:polar ice chart briefing {code} unreviewed since {issued_on}",
        "subsea-cable-jointing-failed=state:subsea_cable_jointing(failed):"
        "subsea cable jointing {code} failed",
        "fertilizer-silo-allocations-stale=stale:fertilizer_silo_allocation(stored)"
        "@allocated_on+30:fertilizer silo allocation {code} still {state} since {allocated_on}",
        "livestock-consignments-quarantined=state:livestock_consignment(quarantined):"
        "livestock consignment {reference} quarantined, loaded {load_on}",
        "resin-contamination-unresolved=state:resin_contamination_check(failed,quarantined):"
        "resin contamination check {code} still {state} since {checked_on}",
        "sugar-sampling-surveys-disputed=state:sugar_sampling_survey(disputed):"
        "sugar sampling survey {code} disputed",
        "equine-passport-checks-pending=stale:equine_passport_check(submitted)"
        "@submitted_on+3:equine passport check {code} still {state} since {submitted_on}",
        "floriculture-cold-rooms-quarantined=state:floriculture_cold_room(quarantined):"
        "floriculture cold room {code} quarantined, stored {stored_on}",
        "seafood-temperature-checks-failed=state:seafood_temperature_check(failed):"
        "seafood temperature check {code} failed",
        "tyre-warranty-claims-stale=stale:tyre_warranty_claim(filed,assessed)"
        "@filed_on+14:tyre warranty claim {code} still {state} since {filed_on}",
        "beverage-temperature-logs-alerted=state:beverage_temperature_log(alerted):"
        "beverage temperature log {code} alerted since {recorded_on}",
        "cosmetics-expiry-unresolved=state:cosmetics_expiry_check(failed,quarantined):"
        "cosmetics expiry check {code} still {state} since {checked_on}",
        "footwear-carton-qc-failed=state:footwear_carton_qc(failed):"
        "footwear carton qc {code} failed",
        "rail-wagon-maintenance-overdue=state:rail_wagon_maintenance_job(overdue):"
        "rail wagon maintenance job {code} overdue since {started_on}",
        "chassis-dispatches-unreturned=stale:chassis_pool_dispatch(in_use)"
        "@released_on+14:chassis pool dispatch {code} still {state} since {released_on}",
        "drydock-ballast-discharges-held=state:drydock_ballast_discharge(held):"
        "drydock ballast discharge {code} held",
        "inland-depot-storage-invoices-overdue=state:inland_depot_storage_invoice(overdue):"
        "inland depot storage invoice {code} overdue since {issued_on}",
        "vessel-charter-hire-statements-unpaid=stale:vessel_charter_hire_statement(issued)"
        "@issued_on+30:vessel charter hire statement {code} unpaid since {issued_on}",
        "lng-storage-tanks-stale=stale:lng_storage_tank(holding,maintenance)"
        "@gauged_on+14:lng storage tank {code} still {state} since {gauged_on}",
        "oil-spill-incidents-stale=stale:oil_spill_incident(reported,contained)"
        "@reported_on+2:oil spill incident {reference} still {state} since {reported_on}",
        "port-state-inspections-detained=state:port_state_inspection(detained):"
        "port state inspection {reference} detained on {inspected_on}",
        "shore-power-faults-escalated=state:shore_power_fault_report(escalated):"
        "shore power fault report {code} escalated",
    )
)
