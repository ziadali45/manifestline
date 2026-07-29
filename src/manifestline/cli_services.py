"""Service command dispatch for the thin CLI."""

from __future__ import annotations

import argparse
from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline import (
    services,
    services_bulk_cargo,
    services_fibres,
    services_fruit,
    services_grains,
    services_industrial,
    services_lanes,
    services_marine,
    services_marine2,
    services_metals,
    services_minerals,
    services_operations,
    services_practice,
    services_quality,
    services_round6,
    services_round6b,
    services_round7,
    services_round7b,
    services_round8a,
    services_round8b,
    services_round8c,
    services_round8d,
    services_secure_cargo,
    services_specialist,
    services_specialist2,
    services_trade,
)
from manifestline.config import Config
from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.render import render_record
from manifestline.validation import parse_cents

# Position services take (engine, actor, record_id) and answer a payload.
# This registry is the single home for their names: the CLI parser and
# the dispatch below both derive from it.
POSITION_SERVICES = {
    "reefer-excursion-position": services_practice,
    "audit-recovery-position": services_practice,
    "onboarding-readiness": services_practice,
    "pharma-excursion-position": services_lanes,
    "tank-maintenance-position": services_lanes,
    "vehicle-damage-position": services_lanes,
    "bonded-duty-position": services_lanes,
    "feeder-rotation-position": services_lanes,
    "exhibition-reexport-position": services_lanes,
    "barge-voyage-position": services_marine,
    "short-sea-sailing-position": services_marine,
    "ferry-sailing-position": services_marine,
    "intermodal-journey-position": services_marine,
    "agency-port-call-position": services_marine,
    "bunker-delivery-position": services_marine,
    "salvage-case-position": services_marine,
    "offshore-supply-run-position": services_marine2,
    "towage-job-position": services_marine2,
    "pilotage-assignment-position": services_marine2,
    "empty-repositioning-plan-position": services_marine2,
    "pallet-pool-account-position": services_marine2,
    "hazmat-consignment-position": services_marine2,
    "transit-declaration-position": services_marine2,
    "ftz-admission-position": services_marine2,
    "ballast-water-plan-position": services_marine2,
    "crew-change-request-position": services_marine2,
    "defence-consignment-position": services_marine2,
    "cement-consignment-position": services_specialist,
    "film-shipment-position": services_specialist,
    "sports-event-consignment-position": services_specialist,
    "orchestra-tour-consignment-position": services_specialist,
    "motorsport-consignment-position": services_specialist,
    "satellite-consignment-position": services_specialist,
    "traction-battery-consignment-position": services_specialist,
    "hydrogen-consignment-position": services_specialist,
    "co2-capture-consignment-position": services_specialist2,
    "hospital-equipment-consignment-position": services_specialist2,
    "lab-sample-consignment-position": services_specialist2,
    "seasonal-retail-consignment-position": services_specialist2,
    "yacht-shipment-position": services_specialist2,
    "aero-engine-consignment-position": services_specialist2,
    "crane-hire-booking-position": services_specialist2,
    "modular-home-shipment-position": services_specialist2,
    "canal-transit-booking-position": services_round6,
    "offshore-wind-campaign-position": services_round6,
    "polar-voyage-position": services_round6,
    "subsea-cable-project-position": services_round6,
    "fertilizer-consignment-position": services_round6,
    "livestock-consignment-position": services_round6,
    "resin-consignment-position": services_round6,
    "sugar-consignment-position": services_round6,
    "equine-consignment-position": services_round6,
    "floriculture-consignment-position": services_round6,
    "seafood-consignment-position": services_round6,
    "tyre-consignment-position": services_round6,
    "beverage-consignment-position": services_round6b,
    "cosmetics-consignment-position": services_round6b,
    "footwear-consignment-position": services_round6b,
    "rail-wagon-lease-position": services_round6b,
    "chassis-pool-agreement-position": services_round6b,
    "drydock-booking-position": services_round6b,
    "inland-depot-consignment-position": services_round6b,
    "vessel-charter-fixture-position": services_round6b,
    "lng-cargo-position": services_round6b,
    "oil-spill-incident-position": services_round6b,
    "port-state-inspection-position": services_round6b,
    "shore-power-connection-position": services_round6b,
    "aluminium-consignment-position": services_round7,
    "cotton-contract-position": services_round7,
    "glass-ceramic-consignment-position": services_round7,
    "cruise-supply-order-position": services_round7,
    "steel-shipment-position": services_round7,
    "timber-shipment-position": services_round7,
    "produce-shipment-position": services_round7,
    "wine-shipment-position": services_round7,
    "leather-hide-consignment-position": services_round7b,
    "natural-rubber-consignment-position": services_round7b,
    "ship-recycling-project-position": services_round7b,
    "emissions-voyage-account-position": services_round7b,
    "solar-panel-consignment-position": services_round7b,
    "spice-consignment-position": services_round7b,
    "tobacco-leaf-consignment-position": services_round7b,
    "wool-consignment-position": services_round7b,
    "lithium-brine-consignment-position": services_round8a,
    "rare-earth-consignment-position": services_round8a,
    "graphite-consignment-position": services_round8a,
    "phosphate-consignment-position": services_round8a,
    "potash-consignment-position": services_round8a,
    "ammonia-consignment-position": services_round8a,
    "methanol-consignment-position": services_round8b,
    "soda-ash-consignment-position": services_round8b,
    "salt-bulk-consignment-position": services_round8b,
    "gypsum-consignment-position": services_round8b,
    "copper-concentrate-consignment-position": services_round8b,
    "manganese-ore-consignment-position": services_round8b,
    "iron-ore-shipment-position": services_round8c,
    "coking-coal-shipment-position": services_round8c,
    "wood-pellet-shipment-position": services_round8c,
    "wheat-export-shipment-position": services_round8c,
    "rice-export-shipment-position": services_round8c,
    "barley-malt-shipment-position": services_round8c,
    "cashew-consignment-position": services_round8d,
    "pistachio-consignment-position": services_round8d,
    "olive-oil-consignment-position": services_round8d,
    "honey-consignment-position": services_round8d,
    "cork-consignment-position": services_round8d,
    "jute-consignment-position": services_round8d,
    "tea-consignment-position": services_fibres,
    "sesame-consignment-position": services_fibres,
    "flax-consignment-position": services_fibres,
    "hemp-consignment-position": services_fibres,
    "sisal-consignment-position": services_fibres,
    "coir-consignment-position": services_fibres,
    "ramie-consignment-position": services_fibres,
    "quinoa-consignment-position": services_grains,
    "lentil-consignment-position": services_grains,
    "chickpea-consignment-position": services_grains,
    "soybean-consignment-position": services_grains,
    "maize-export-shipment-position": services_grains,
    "sorghum-consignment-position": services_grains,
    "millet-consignment-position": services_grains,
    "zinc-concentrate-consignment-position": services_metals,
    "lead-concentrate-consignment-position": services_metals,
    "tin-concentrate-consignment-position": services_metals,
    "cobalt-consignment-position": services_metals,
    "tungsten-consignment-position": services_metals,
    "molybdenum-consignment-position": services_metals,
    "vanadium-consignment-position": services_metals,
    "slate-consignment-position": services_minerals,
    "limestone-consignment-position": services_minerals,
    "silica-sand-consignment-position": services_minerals,
    "feldspar-consignment-position": services_minerals,
    "kaolin-consignment-position": services_minerals,
    "bentonite-consignment-position": services_minerals,
    "perlite-consignment-position": services_minerals,
    "banana-consignment-position": services_fruit,
    "citrus-consignment-position": services_fruit,
    "avocado-consignment-position": services_fruit,
    "mango-consignment-position": services_fruit,
    "pineapple-consignment-position": services_fruit,
    "grape-consignment-position": services_fruit,
    "berry-consignment-position": services_fruit,
    "chip-consignment-position": services_industrial,
    "turbine-component-consignment-position": services_industrial,
    "rolling-stock-consignment-position": services_industrial,
    "ship-engine-consignment-position": services_industrial,
    "power-transformer-consignment-position": services_industrial,
    "data-centre-consignment-position": services_industrial,
    "medical-imaging-consignment-position": services_industrial,
    "iron-ore-export-consignment-position": services_bulk_cargo,
    "bauxite-consignment-position": services_bulk_cargo,
    "alumina-consignment-position": services_bulk_cargo,
    "urea-consignment-position": services_bulk_cargo,
    "sulphur-consignment-position": services_bulk_cargo,
    "bitumen-consignment-position": services_bulk_cargo,
    "ethanol-consignment-position": services_bulk_cargo,
    "vaccine-consignment-position": services_secure_cargo,
    "blood-product-consignment-position": services_secure_cargo,
    "organ-transport-consignment-position": services_secure_cargo,
    "currency-shipment-consignment-position": services_secure_cargo,
    "bullion-consignment-position": services_secure_cargo,
    "gemstone-consignment-position": services_secure_cargo,
    "watch-jewellery-consignment-position": services_secure_cargo,
}


def dispatch_service(
    args: argparse.Namespace,
    engine: Engine,
    actor: str,
    *,
    emit: Callable[[argparse.Namespace, Any, str], None],
    today: Callable[[str | None], date],
    config: Config | None = None,
) -> int:
    config = config or Config()
    sub: str = args.service_command
    if sub == "confirm-booking":
        row = services.confirm_booking(engine, actor, args.id)
    elif sub == "accept-quote":
        row = services.accept_quote(engine, actor, args.id, today=today(args.today))
    elif sub == "assess-duty":
        row = services.assess_duty(engine, actor, args.id, vat_bp=config.vat_bp)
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
            engine,
            actor,
            args.id,
            today=today(args.today),
            free_days=config.detention_free_days if args.free_days is None else args.free_days,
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
    elif sub == "credit-exposure-position":
        payload = services_practice.credit_exposure_position(
            engine, actor, args.id, today=today(args.today)
        )
        emit(args, payload, render_record(payload))
        return 0
    elif sub in POSITION_SERVICES:
        module = POSITION_SERVICES[sub]
        payload = getattr(module, sub.replace("-", "_"))(engine, actor, args.id)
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
