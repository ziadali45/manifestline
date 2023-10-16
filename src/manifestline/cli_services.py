"""Service command dispatch for the thin CLI."""

from __future__ import annotations

import argparse
from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline import (
    services,
    services_lanes,
    services_marine,
    services_marine2,
    services_operations,
    services_practice,
    services_quality,
    services_trade,
)
from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.render import render_record
from manifestline.validation import parse_cents


def dispatch_service(
    args: argparse.Namespace,
    engine: Engine,
    actor: str,
    *,
    emit: Callable[[argparse.Namespace, Any, str], None],
    today: Callable[[str | None], date],
) -> int:
    sub: str = args.service_command
    if sub == "confirm-booking":
        row = services.confirm_booking(engine, actor, args.id)
    elif sub == "accept-quote":
        row = services.accept_quote(engine, actor, args.id, today=today(args.today))
    elif sub == "assess-duty":
        row = services.assess_duty(engine, actor, args.id)
    elif sub == "issue-invoice":
        row = services.issue_invoice(engine, actor, args.id)
    elif sub == "close-consolidation":
        row = services.close_consolidation(engine, actor, args.id)
    elif sub == "record-payment":
        row = services.record_payment(
            engine,
            actor,
            args.id,
            parse_cents(args.amount),
            paid_on=args.paid_on,
            method=args.method,
        )
    elif sub == "screen-party":
        row = services.screen_party(engine, actor, args.party_name, today=today(args.today))
    elif sub == "advance-milestone":
        row = services.advance_milestone(engine, actor, args.id, reached_on=args.reached_on)
    elif sub == "file-claim":
        row = services_trade.file_claim(
            engine,
            actor,
            args.id,
            parse_cents(args.amount),
            incident=args.incident,
            reported_on=args.reported_on,
        )
    elif sub == "approve-claim":
        row = services_trade.approve_claim(engine, actor, args.id)
    elif sub == "draw-letter-of-credit":
        row = services_trade.draw_letter_of_credit(engine, actor, args.id, today=today(args.today))
    elif sub == "record-emissions":
        row = services_trade.record_emissions(
            engine, actor, args.id, args.co2_grams, method=args.method, recorded_on=args.recorded_on
        )
    elif sub == "approve-heavy-lift":
        row = services_quality.approve_heavy_lift(engine, actor, args.id)
    elif sub == "post-accrual":
        row = services_quality.post_accrual(engine, actor, args.id)
    elif sub == "approve-write-off":
        row = services_quality.approve_write_off(engine, actor, args.id)
    elif sub == "close-nonconformance":
        row = services_quality.close_nonconformance(engine, actor, args.id)
    elif sub == "record-sync-run":
        row = services_quality.record_sync_run(
            engine, actor, args.id, args.records, args.errors, started_on=args.started_on
        )
    elif sub == "detention-position":
        payload = services_operations.detention_position(
            engine, actor, args.id, today=today(args.today), free_days=args.free_days
        )
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "landed-cost":
        payload = services_operations.landed_cost(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "dunning-ladder":
        payload = services_operations.dunning_ladder(engine, actor, today=today(args.today))
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "milestone-forecast":
        payload = services_operations.milestone_forecast(
            engine, actor, today=today(args.today), horizon_days=args.horizon_days
        )
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "reefer-excursion-position":
        payload = services_practice.reefer_excursion_position(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "audit-recovery-position":
        payload = services_practice.audit_recovery_position(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "onboarding-readiness":
        payload = services_practice.onboarding_readiness(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "credit-exposure-position":
        payload = services_practice.credit_exposure_position(
            engine, actor, args.id, today=today(args.today)
        )
        emit(args, payload, render_record(payload))
        return 0
    elif sub in {
        "pharma-excursion-position",
        "tank-maintenance-position",
        "vehicle-damage-position",
        "bonded-duty-position",
        "feeder-rotation-position",
        "exhibition-reexport-position",
    }:
        payload = getattr(services_lanes, sub.replace("-", "_"))(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub in {
        "barge-voyage-position",
        "short-sea-sailing-position",
        "ferry-sailing-position",
        "intermodal-journey-position",
        "agency-port-call-position",
        "bunker-delivery-position",
        "salvage-case-position",
    }:
        payload = getattr(services_marine, sub.replace("-", "_"))(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub in {
        "offshore-supply-run-position",
        "towage-job-position",
        "pilotage-assignment-position",
        "empty-repositioning-plan-position",
        "pallet-pool-account-position",
        "hazmat-consignment-position",
        "transit-declaration-position",
        "ftz-admission-position",
        "ballast-water-plan-position",
        "crew-change-request-position",
        "defence-consignment-position",
    }:
        payload = getattr(services_marine2, sub.replace("-", "_"))(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "credit-position":
        payload = services.credit_position(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    else:
        raise refuse("bad_value", f"unknown service {sub!r}")
    emit(args, row, render_record(row))
    return 0
