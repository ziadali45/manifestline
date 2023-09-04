"""Marine2 checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR
from manifestline import checks_marine2
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def _details(engine: Engine, name: str) -> list[str]:
    return [f["detail"] for f in checks_marine2.REGISTRY[name](engine, ACTOR, TODAY)]


def test_offshore_towage_pilotage_checks(engine: Engine, seed) -> None:
    d = _details
    standby = seed("platform_standby_charge", reference="PSC-1", standby_hours=7)
    _move(engine, "platform_standby_charge", standby, "disputed")
    wire = seed("tow_wire_inspection", code="TWI-1")
    _move(engine, "tow_wire_inspection", wire, "failed")
    invoice = seed(
        "towage_invoice_line", reference="TIL-1", amount_cents=120000, due_on="2027-01-10"
    )
    _move(engine, "towage_invoice_line", invoice, "issued")
    current = seed(
        "towage_invoice_line", reference="TIL-2", amount_cents=50000, due_on="2027-12-01"
    )
    _move(engine, "towage_invoice_line", current, "issued")
    incident = seed("pilot_incident_report", reference="PIR-1", incident_kind="contact")
    _move(engine, "pilot_incident_report", incident, "reviewing", "escalated")
    assert d(engine, "offshore-standby-disputed") == ["offshore standby charge PSC-1 disputed"]
    assert d(engine, "tow-wires-failed") == ["tow wire inspection TWI-1 failed"]
    assert d(engine, "towage-invoices-overdue") == ["towage invoice TIL-1 overdue since 2027-01-10"]
    assert d(engine, "pilot-incidents-escalated") == ["pilot incident PIR-1 escalated"]


def test_empty_pallet_hazmat_checks(engine: Engine, seed) -> None:
    d = _details
    lease = seed("empty_lease_return", code="ELR-1", damage_count=2)
    _move(engine, "empty_lease_return", lease, "inspected", "rejected")
    account = seed("pallet_pool_account", reference="PPA-1", pallet_kind="euro")
    _move(engine, "pallet_pool_account", account, "active", "suspended")
    seed("pallet_loss_claim", pallet_pool_account=account["id"], reference="PLC-1", lost_count=8)
    check = seed("hazmat_package_check", code="HPC-1", package_type="box", defect_count=3)
    _move(engine, "hazmat_package_check", check, "inspected", "failed")
    assert d(engine, "empty-lease-returns-rejected") == ["empty lease return ELR-1 rejected"]
    assert d(engine, "pallet-accounts-suspended") == ["pallet pool account PPA-1 suspended"]
    assert d(engine, "pallet-losses-open") == ["pallet loss claim PLC-1 still raised"]
    assert d(engine, "hazmat-package-checks-failed") == ["hazmat package check HPC-1 failed"]


def test_dg_transit_ftz_checks(engine: Engine, seed) -> None:
    d = _details
    emergency = seed("dg_emergency_response", code="DER-1", incident_type="leak")
    _move(engine, "dg_emergency_response", emergency, "responding")
    seal = seed("transit_seal_check", code="TSC-1", seal_number="S-9")
    _move(engine, "transit_seal_check", seal, "verified", "broken")
    debt = seed("transit_debt_notice", code="TDN-1", duty_cents=400000)
    _move(engine, "transit_debt_notice", debt, "notified")
    licence = seed("ftz_operator_licence", code="FOL-1", expires_on="2027-01-15")
    _move(engine, "ftz_operator_licence", licence, "granted")
    assert d(engine, "dg-emergencies-open") == ["dangerous goods emergency DER-1 still responding"]
    assert d(engine, "transit-seals-broken") == ["transit seal check TSC-1 broken"]
    assert d(engine, "transit-debts-open") == ["transit debt notice TDN-1 still notified"]
    assert d(engine, "ftz-licences-expired") == ["ftz operator licence FOL-1 expired 2027-01-15"]


def test_ftz_ballast_crew_defence_checks(engine: Engine, seed) -> None:
    d = _details
    count = seed("ftz_inventory_count", code="FIC-1", variance_packages=4)
    _move(engine, "ftz_inventory_count", count, "counting", "discrepancy")
    sample = seed("ballast_sampling_record", code="BSR-1", organisms_per_cbm=40)
    _move(engine, "ballast_sampling_record", sample, "sampled", "analysed", "non_compliant")
    medical = seed("crew_medical_certificate", code="CMC-1", expires_on="2027-02-01")
    _move(engine, "crew_medical_certificate", medical, "examined", "fit")
    current = seed("crew_medical_certificate", code="CMC-2", expires_on="2028-02-01")
    _move(engine, "crew_medical_certificate", current, "examined", "fit")
    route = seed("defence_route_clearance", code="DRC-1", route_kilometres=340)
    _move(engine, "defence_route_clearance", route, "assessed", "blocked")
    assert d(engine, "ftz-inventory-discrepancies") == [
        "ftz inventory count FIC-1 has a discrepancy"
    ]
    assert d(engine, "ballast-samples-non-compliant") == ["ballast sample BSR-1 non-compliant"]
    assert d(engine, "crew-medicals-expired") == ["crew medical CMC-1 expired 2027-02-01"]
    assert d(engine, "defence-routes-blocked") == ["defence route clearance DRC-1 blocked"]
    assert len(checks_marine2.REGISTRY) == 16
