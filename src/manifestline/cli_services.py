"""Service command dispatch for the thin CLI."""

from __future__ import annotations

import argparse
from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline import services, services_depth, services_depth2, services_depth3, services_round2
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
        row = services_depth.file_claim(
            engine,
            actor,
            args.id,
            parse_cents(args.amount),
            incident=args.incident,
            reported_on=args.reported_on,
        )
    elif sub == "approve-claim":
        row = services_depth.approve_claim(engine, actor, args.id)
    elif sub == "draw-letter-of-credit":
        row = services_depth.draw_letter_of_credit(engine, actor, args.id, today=today(args.today))
    elif sub == "record-emissions":
        row = services_depth.record_emissions(
            engine, actor, args.id, args.co2_grams, method=args.method, recorded_on=args.recorded_on
        )
    elif sub == "approve-heavy-lift":
        row = services_depth2.approve_heavy_lift(engine, actor, args.id)
    elif sub == "post-accrual":
        row = services_depth2.post_accrual(engine, actor, args.id)
    elif sub == "approve-write-off":
        row = services_depth2.approve_write_off(engine, actor, args.id)
    elif sub == "close-nonconformance":
        row = services_depth2.close_nonconformance(engine, actor, args.id)
    elif sub == "record-sync-run":
        row = services_depth2.record_sync_run(
            engine, actor, args.id, args.records, args.errors, started_on=args.started_on
        )
    elif sub == "detention-position":
        payload = services_depth3.detention_position(
            engine, actor, args.id, today=today(args.today), free_days=args.free_days
        )
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "landed-cost":
        payload = services_depth3.landed_cost(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "dunning-ladder":
        payload = services_depth3.dunning_ladder(engine, actor, today=today(args.today))
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "milestone-forecast":
        payload = services_depth3.milestone_forecast(
            engine, actor, today=today(args.today), horizon_days=args.horizon_days
        )
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "reefer-excursion-position":
        payload = services_round2.reefer_excursion_position(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "audit-recovery-position":
        payload = services_round2.audit_recovery_position(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "onboarding-readiness":
        payload = services_round2.onboarding_readiness(engine, actor, args.id)
        emit(args, payload, render_record(payload))
        return 0
    elif sub == "credit-exposure-position":
        payload = services_round2.credit_exposure_position(
            engine, actor, args.id, today=today(args.today)
        )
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
