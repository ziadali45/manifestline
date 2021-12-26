"""Depth services: insurance, trade finance, sustainability, pricing."""

from __future__ import annotations

from datetime import date

from manifestline import calculators
from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.store import Row


def file_claim(
    engine: Engine,
    actor: str,
    policy_id: str,
    claimed_cents: int,
    *,
    incident: str,
    reported_on: str,
) -> Row:
    """File a claim against an active policy within declared value."""
    if claimed_cents <= 0:
        raise refuse("bad_value", "claimed amount must be positive")
    with engine.store.transaction():
        policy = engine.get(actor, "insurance_policy", policy_id)
        if policy["state"] != "active":
            raise refuse("state_conflict", f"policy is {policy['state']}, not active")
        declared = policy.get("declared_cents")
        if declared is not None and claimed_cents > int(declared):
            raise refuse("state_conflict", "claim exceeds declared value")
        reference = engine.store.next_id("claim_reference").replace("claim_reference-", "CLM-")
        return engine.create(
            actor,
            "insurance_claim",
            {
                "reference": reference,
                "insurance_policy": policy_id,
                "claimed_cents": claimed_cents,
                "reported_on": reported_on,
                "incident": incident,
            },
        )


def approve_claim(engine: Engine, actor: str, claim_id: str) -> Row:
    """Approve an assessed claim; assessment must exist first."""
    with engine.store.transaction():
        claim = engine.get(actor, "insurance_claim", claim_id)
        if claim["state"] != "assessed":
            raise refuse("state_conflict", f"claim is {claim['state']}, not assessed")
        assessments = engine.list_rows(actor, "claim_assessment", {"insurance_claim": claim_id})
        if not assessments:
            raise refuse("state_conflict", "claim has no assessment")
        return engine.transition(actor, "insurance_claim", claim_id, "approved")


def draw_letter_of_credit(engine: Engine, actor: str, lc_id: str, *, today: date) -> Row:
    with engine.store.transaction():
        lc = engine.get(actor, "letter_of_credit", lc_id)
        if lc["state"] not in {"issued", "amended"}:
            raise refuse("state_conflict", f"letter of credit is {lc['state']}")
        expiry = lc.get("expiry_on")
        if expiry and date.fromisoformat(str(expiry)) < today:
            raise refuse("state_conflict", "letter of credit has expired")
        if lc["state"] == "amended":
            # amended -> drawn is declared; issued -> amended is the amend path
            return engine.transition(actor, "letter_of_credit", lc_id, "drawn")
        engine.transition(actor, "letter_of_credit", lc_id, "amended")
        return engine.transition(actor, "letter_of_credit", lc_id, "drawn")


def record_emissions(
    engine: Engine,
    actor: str,
    shipment_id: str,
    co2_grams: int,
    *,
    method: str,
    recorded_on: str,
) -> Row:
    if co2_grams < 0:
        raise refuse("bad_value", "co2_grams cannot be negative")
    with engine.store.transaction():
        engine.get(actor, "shipment", shipment_id)
        return engine.create(
            actor,
            "emission_record",
            {
                "shipment": shipment_id,
                "co2_grams": co2_grams,
                "method": method,
                "recorded_on": recorded_on,
            },
        )


def shipment_emissions(engine: Engine, actor: str, shipment_id: str) -> dict[str, int]:
    rows = engine.list_rows(actor, "emission_record", {"shipment": shipment_id})
    verified = sum(int(r["co2_grams"]) for r in rows if r["state"] == "verified")
    recorded = sum(int(r["co2_grams"]) for r in rows if r["state"] == "recorded")
    return {
        "verified_co2_grams": verified,
        "recorded_co2_grams": recorded,
        "total_co2_grams": verified + recorded,
    }


def apply_discount(
    engine: Engine, actor: str, client_account_id: str, amount_cents: int, *, today: date
) -> int:
    """Apply the client's active discount agreement, if any."""
    agreements = engine.list_rows(
        actor, "discount_agreement", {"client_account": client_account_id, "state": "active"}
    )
    for agreement in agreements:
        starts, ends = agreement.get("starts_on"), agreement.get("ends_on")
        if starts and date.fromisoformat(str(starts)) > today:
            continue
        if ends and date.fromisoformat(str(ends)) < today:
            continue
        return calculators.discount_cents(amount_cents, int(agreement["discount_bp"]))
    return amount_cents


def price_with_surcharges(
    engine: Engine, actor: str, base_cents: int, *, today: date
) -> dict[str, int]:
    """Base price plus active surcharges, floored at minimum charges."""
    surcharges = engine.list_rows(actor, "surcharge", {"state": "active"})
    added = 0
    for surcharge in surcharges:
        valid_from, valid_until = surcharge.get("valid_from"), surcharge.get("valid_until")
        if valid_from and date.fromisoformat(str(valid_from)) > today:
            continue
        if valid_until and date.fromisoformat(str(valid_until)) < today:
            continue
        added += int(surcharge["amount_cents"])
    return {"base_cents": base_cents, "surcharge_cents": added, "total_cents": base_cents + added}
