"""Thin CLI: parse, call domain, format. Exit 0 answered, 1 negative
or partial, 2 unusable input/environment."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any

from manifestline import (
    analytics,
    analytics_lanes,
    analytics_marine,
    analytics_marine2,
    analytics_practice,
    analytics_round6a,
    analytics_round6b,
    analytics_round6c,
    analytics_round6d,
    analytics_round7a,
    analytics_round7b,
    analytics_round7c,
    analytics_round7d,
    analytics_specialist,
    analytics_specialist2,
    backup,
    calculators,
    catalog,
    checks,
    cli_services,
    diary,
    observability,
    portal,
    porting,
    reports,
    search,
    sweeps,
)
from manifestline.config import Config
from manifestline.engine import Engine
from manifestline.errors import DomainError, refuse
from manifestline.render import render_json, render_record, render_table
from manifestline.store import Store
from manifestline.validation import parse_bp, parse_cents, parse_int


def _parse_field_value(entity_name: str, name: str, raw: str) -> Any:
    item = catalog.entity(entity_name).field(name)
    if item.kind == "cents":
        return parse_cents(raw)
    if item.kind == "bp":
        return parse_bp(raw, field=name)
    if item.kind in {"count", "grams", "mm"}:
        return parse_int(raw, field=name)
    if item.kind == "bool":
        if raw.lower() in {"true", "yes", "1"}:
            return True
        if raw.lower() in {"false", "no", "0"}:
            return False
        raise refuse("bad_value", f"{name} must be true or false")
    return raw


def _parse_sets(entity_name: str, sets: list[str]) -> dict[str, Any]:
    payload: dict[str, Any] = {}
    for item in sets:
        if "=" not in item:
            raise refuse("bad_value", f"expected field=value, got {item!r}")
        name, raw = item.split("=", 1)
        payload[name] = _parse_field_value(entity_name, name, raw)
    return payload


ANALYTICS = {
    "lane-performance": analytics.lane_performance,
    "client-profitability": analytics.client_profitability,
    "carrier-scorecard": analytics.carrier_scorecard,
    "quote-win-rate": analytics.quote_win_rate,
    "modal-mix": analytics_practice.modal_mix,
    "audit-recovery-by-scope": analytics_practice.audit_recovery_by_scope,
    "onboarding-funnel": analytics_practice.onboarding_funnel,
    "credit-hold-exposure": analytics_practice.credit_hold_exposure,
    "lease-portfolio": analytics_practice.lease_portfolio,
    "pharma-lane-health": analytics_lanes.pharma_lane_health,
    "tank-fleet-health": analytics_lanes.tank_fleet_health,
    "bonded-duty-exposure": analytics_lanes.bonded_duty_exposure,
    "feeder-network-load": analytics_lanes.feeder_network_load,
    "inland-waterway-health": analytics_marine.inland_waterway_health,
    "short-sea-network-health": analytics_marine.short_sea_network_health,
    "ferry-network-health": analytics_marine.ferry_network_health,
    "intermodal-network-health": analytics_marine.intermodal_network_health,
    "ship-agency-health": analytics_marine.ship_agency_health,
    "bunkering-health": analytics_marine.bunkering_health,
    "marine-salvage-health": analytics_marine.marine_salvage_health,
    "offshore-supply-health": analytics_marine2.offshore_supply_health,
    "towage-health": analytics_marine2.towage_health,
    "pilotage-health": analytics_marine2.pilotage_health,
    "empty-repositioning-health": analytics_marine2.empty_repositioning_health,
    "pallet-pooling-health": analytics_marine2.pallet_pooling_health,
    "dangerous-goods-health": analytics_marine2.dangerous_goods_health,
    "customs-transit-health": analytics_marine2.customs_transit_health,
    "free-trade-zone-health": analytics_marine2.free_trade_zone_health,
    "ballast-water-health": analytics_marine2.ballast_water_health,
    "crew-change-health": analytics_marine2.crew_change_health,
    "defence-freight-health": analytics_marine2.defence_freight_health,
    "cement-aggregates-health": analytics_specialist.cement_aggregates_health,
    "film-production-health": analytics_specialist.film_production_health,
    "sports-event-health": analytics_specialist.sports_event_health,
    "orchestra-touring-health": analytics_specialist.orchestra_touring_health,
    "motorsport-logistics-health": analytics_specialist.motorsport_logistics_health,
    "satellite-freight-health": analytics_specialist.satellite_freight_health,
    "battery-logistics-health": analytics_specialist.battery_logistics_health,
    "hydrogen-logistics-health": analytics_specialist.hydrogen_logistics_health,
    "carbon-capture-health": analytics_specialist2.carbon_capture_health,
    "hospital-equipment-health": analytics_specialist2.hospital_equipment_health,
    "laboratory-samples-health": analytics_specialist2.laboratory_samples_health,
    "retail-seasonal-health": analytics_specialist2.retail_seasonal_health,
    "yacht-transport-health": analytics_specialist2.yacht_transport_health,
    "aircraft-engines-health": analytics_specialist2.aircraft_engines_health,
    "crane-hire-health": analytics_specialist2.crane_hire_health,
    "modular-housing-health": analytics_specialist2.modular_housing_health,
    "offshore-wind-logistics-health": analytics_round6a.offshore_wind_logistics_health,
    "cruise-ship-supply-health": analytics_round6d.cruise_ship_supply_health,
    "glass-ceramics-logistics-health": analytics_round6d.glass_ceramics_logistics_health,
    "cotton-trade-health": analytics_round6d.cotton_trade_health,
    "aluminium-logistics-health": analytics_round6d.aluminium_logistics_health,
    "lng-terminal-operations-health": analytics_round6c.lng_terminal_operations_health,
    "shore-power-operations-health": analytics_round6c.shore_power_operations_health,
    "oil-spill-response-health": analytics_round6c.oil_spill_response_health,
    "port-state-control-health": analytics_round6c.port_state_control_health,
    "vessel-chartering-health": analytics_round6c.vessel_chartering_health,
    "dry-dock-operations-health": analytics_round6c.dry_dock_operations_health,
    "inland-container-depot-health": analytics_round6c.inland_container_depot_health,
    "chassis-pooling-health": analytics_round6c.chassis_pooling_health,
    "rail-wagon-leasing-health": analytics_round6b.rail_wagon_leasing_health,
    "footwear-logistics-health": analytics_round6b.footwear_logistics_health,
    "cosmetics-logistics-health": analytics_round6b.cosmetics_logistics_health,
    "beverage-logistics-health": analytics_round6b.beverage_logistics_health,
    "seafood-cold-chain-health": analytics_round6b.seafood_cold_chain_health,
    "floriculture-logistics-health": analytics_round6b.floriculture_logistics_health,
    "equine-transport-health": analytics_round6b.equine_transport_health,
    "tyre-logistics-health": analytics_round6b.tyre_logistics_health,
    "plastic-resin-logistics-health": analytics_round6a.plastic_resin_logistics_health,
    "sugar-bulk-trade-health": analytics_round6a.sugar_bulk_trade_health,
    "fertilizer-logistics-health": analytics_round6a.fertilizer_logistics_health,
    "livestock-shipping-health": analytics_round6a.livestock_shipping_health,
    "polar-shipping-health": analytics_round6a.polar_shipping_health,
    "canal-transit-operations-health": analytics_round6a.canal_transit_operations_health,
    "subsea-cable-logistics-health": analytics_round6a.subsea_cable_logistics_health,
    "agricultural-machinery-logistics-health": analytics_round7a.agricultural_machinery_logistics_health,
    "clinical-trial-logistics-health": analytics_round7a.clinical_trial_logistics_health,
    "edible-oil-logistics-health": analytics_round7a.edible_oil_logistics_health,
    "flexitank-liquid-logistics-health": analytics_round7a.flexitank_liquid_logistics_health,
    "frozen-meat-logistics-health": analytics_round7b.frozen_meat_logistics_health,
    "general-average-adjustment-health": analytics_round7b.general_average_adjustment_health,
    "granite-marble-logistics-health": analytics_round7b.granite_marble_logistics_health,
    "leather-hide-logistics-health": analytics_round7b.leather_hide_logistics_health,
    "natural-rubber-logistics-health": analytics_round7c.natural_rubber_logistics_health,
    "nickel-logistics-health": analytics_round7c.nickel_logistics_health,
    "ship-recycling-operations-health": analytics_round7c.ship_recycling_operations_health,
    "shipping-emissions-trading-health": analytics_round7c.shipping_emissions_trading_health,
    "solar-panel-logistics-health": analytics_round7d.solar_panel_logistics_health,
    "spice-trade-logistics-health": analytics_round7d.spice_trade_logistics_health,
    "tobacco-leaf-logistics-health": analytics_round7d.tobacco_leaf_logistics_health,
    "wool-trade-logistics-health": analytics_round7d.wool_trade_logistics_health,
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="manifestline",
        description="International freight-forwarding operations CLI",
    )
    parser.add_argument("--db", help="database path (default from MANIFESTLINE_DB)")
    parser.add_argument("--actor", default="operator", help="acting staff code/name")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="initialise the database")
    sub.add_parser("health", help="health summary")
    sub.add_parser("healthcheck", help="alias of health")
    sub.add_parser("metrics", help="Prometheus metrics")
    sub.add_parser("catalog", help="list catalogue entities")

    entity = sub.add_parser("entity", help="record operations")
    entity_sub = entity.add_subparsers(dest="entity_command", required=True)
    create = entity_sub.add_parser("create")
    create.add_argument("entity")
    create.add_argument("--set", action="append", default=[], dest="sets")
    listing = entity_sub.add_parser("list")
    listing.add_argument("entity")
    listing.add_argument("--state")
    listing.add_argument("--limit", type=int)
    listing.add_argument("--table", action="store_true")
    get = entity_sub.add_parser("get")
    get.add_argument("entity")
    get.add_argument("id")
    update = entity_sub.add_parser("update")
    update.add_argument("entity")
    update.add_argument("id")
    update.add_argument("--set", action="append", default=[], dest="sets")
    transition = entity_sub.add_parser("transition")
    transition.add_argument("entity")
    transition.add_argument("id")
    transition.add_argument("target")

    report = sub.add_parser("report", help="reports")
    report_sub = report.add_subparsers(dest="report_command", required=True)
    report_sub.add_parser("list")
    run_report = report_sub.add_parser("run")
    run_report.add_argument("name", choices=sorted(reports.REGISTRY))

    check = sub.add_parser("check", help="reconciliation checks")
    check_sub = check.add_subparsers(dest="check_command", required=True)
    check_sub.add_parser("list")
    run_check = check_sub.add_parser("run")
    run_check.add_argument("name", choices=[*sorted(checks.REGISTRY), "all"])
    run_check.add_argument("--today")

    calc = sub.add_parser("calc", help="freight calculators")
    calc_sub = calc.add_subparsers(dest="calc_command", required=True)
    calc_sub.add_parser("list")
    run_calc = calc_sub.add_parser("run")
    run_calc.add_argument("name", choices=sorted(calculators.REGISTRY))
    run_calc.add_argument("--set", action="append", default=[], dest="sets")

    service = sub.add_parser("service", help="cross-record services")
    service_sub = service.add_subparsers(dest="service_command", required=True)
    for name in (
        "confirm-booking",
        "accept-quote",
        "assess-duty",
        "issue-invoice",
        "close-consolidation",
    ):
        item = service_sub.add_parser(name)
        item.add_argument("id")
        if name == "accept-quote":
            item.add_argument("--today")
    pay = service_sub.add_parser("record-payment")
    pay.add_argument("id")
    pay.add_argument("--amount", required=True)
    pay.add_argument("--paid-on", required=True)
    pay.add_argument("--method", required=True)
    screen = service_sub.add_parser("screen-party")
    screen.add_argument("party_name")
    screen.add_argument("--today")
    milestone = service_sub.add_parser("advance-milestone")
    milestone.add_argument("id")
    milestone.add_argument("--reached-on", required=True)
    credit = service_sub.add_parser("credit-position")
    credit.add_argument("id")
    claim = service_sub.add_parser("file-claim")
    claim.add_argument("id")
    claim.add_argument("--amount", required=True)
    claim.add_argument("--incident", required=True)
    claim.add_argument("--reported-on", required=True)
    approve = service_sub.add_parser("approve-claim")
    approve.add_argument("id")
    draw = service_sub.add_parser("draw-letter-of-credit")
    draw.add_argument("id")
    draw.add_argument("--today")
    emissions = service_sub.add_parser("record-emissions")
    emissions.add_argument("id")
    emissions.add_argument("--co2-grams", type=int, required=True)
    emissions.add_argument("--method", required=True)
    emissions.add_argument("--recorded-on", required=True)
    for name in ("approve-heavy-lift", "post-accrual", "approve-write-off", "close-nonconformance"):
        item = service_sub.add_parser(name)
        item.add_argument("id")
    sync = service_sub.add_parser("record-sync-run")
    sync.add_argument("id")
    sync.add_argument("--records", type=int, required=True)
    sync.add_argument("--errors", type=int, required=True)
    sync.add_argument("--started-on", required=True)
    detention = service_sub.add_parser("detention-position")
    detention.add_argument("id")
    detention.add_argument("--today")
    detention.add_argument("--free-days", type=int, default=None)
    landed = service_sub.add_parser("landed-cost")
    landed.add_argument("id")
    dunning = service_sub.add_parser("dunning-ladder")
    dunning.add_argument("--today")
    forecast = service_sub.add_parser("milestone-forecast")
    forecast.add_argument("--today")
    forecast.add_argument("--horizon-days", type=int, default=14)
    for name in cli_services.POSITION_SERVICES:
        item = service_sub.add_parser(name)
        item.add_argument("id")
    exposure = service_sub.add_parser("credit-exposure-position")
    exposure.add_argument("id")
    exposure.add_argument("--today")

    diary_cmd = sub.add_parser("diary", help="dated obligations")
    diary_cmd.add_argument("--today")
    diary_cmd.add_argument("--horizon-days", type=int, default=30)

    export = sub.add_parser("export", help="export an entity as JSON")
    export.add_argument("entity")
    import_cmd = sub.add_parser("import", help="import JSON records")
    import_cmd.add_argument("entity")
    import_cmd.add_argument("path")

    backup_cmd = sub.add_parser("backup", help="backup operations")
    backup_sub = backup_cmd.add_subparsers(dest="backup_command", required=True)
    create_backup = backup_sub.add_parser("create")
    create_backup.add_argument("path")
    restore_backup = backup_sub.add_parser("restore")
    restore_backup.add_argument("path")

    portal_cmd = sub.add_parser("portal", help="client portal exports")
    portal_sub = portal_cmd.add_subparsers(dest="portal_command", required=True)
    portal_export = portal_sub.add_parser("export")
    portal_export.add_argument("client_account_id")

    sweep = sub.add_parser("sweep", help="idempotent expiry sweeps")
    sweep.add_argument("--today")
    search_cmd = sub.add_parser("search", help="cross-catalogue search")
    search_cmd.add_argument("query")
    search_cmd.add_argument("--limit", type=int, default=20)
    analytics_cmd = sub.add_parser("analytics", help="freight analytics")
    analytics_cmd.add_argument("name", choices=sorted(ANALYTICS))
    audit = sub.add_parser("audit", help="audit trail")
    audit.add_argument("--limit", type=int, default=100)
    return parser


def _today(raw: str | None) -> date:
    return date.fromisoformat(raw) if raw else date.today()


def _emit(args: argparse.Namespace, payload: Any, text: str) -> None:
    print(render_json(payload) if args.json else text)


def dispatch(args: argparse.Namespace, engine: Engine, config: Config | None = None) -> int:
    actor: str = args.actor
    command: str = args.command
    if command == "init":
        _emit(args, {"status": "initialised"}, "initialised")
        return 0
    if command in {"health", "healthcheck"}:
        payload: Any = observability.health(engine)
        _emit(args, payload, render_record(payload))
        return 0 if payload["status"] == "ok" else 1
    if command == "metrics":
        print(observability.metrics_text(engine), end="")
        return 0
    if command == "catalog":
        payload = [
            {"name": item.name, "area": item.area, "states": list(item.states)}
            for item in catalog.ENTITIES
        ]
        _emit(args, payload, render_table(payload, ["name", "area"]))
        return 0
    if command == "entity":
        return _entity(args, engine, actor)
    if command == "report":
        if args.report_command == "list":
            names = sorted(reports.REGISTRY)
            _emit(args, names, "\n".join(names))
            return 0
        payload = reports.run_report(engine, actor, args.name)
        _emit(args, payload, render_json(payload))
        return 0
    if command == "check":
        if args.check_command == "list":
            names = sorted(checks.REGISTRY)
            _emit(args, names, "\n".join(names))
            return 0
        today = _today(args.today)
        findings = (
            checks.run_all(engine, actor, today=today)
            if args.name == "all"
            else checks.run_check(engine, actor, args.name, today=today)
        )
        _emit(args, findings, render_json(findings) if findings else "clean")
        return 1 if findings else 0
    if command == "calc":
        if args.calc_command == "list":
            payload = [
                {"name": item.name, "description": item.description, "params": list(item.params)}
                for item in calculators.REGISTRY.values()
            ]
            _emit(args, payload, "\n".join(sorted(calculators.REGISTRY)))
            return 0
        values: dict[str, int] = {}
        for item in args.sets:
            if "=" not in item:
                raise refuse("bad_value", f"expected param=value, got {item!r}")
            name, raw = item.split("=", 1)
            values[name] = parse_int(raw, field=name)
        calc_result = calculators.run(args.name, values)
        _emit(args, {"calculator": args.name, "result": calc_result}, str(calc_result))
        return 0
    if command == "service":
        return cli_services.dispatch_service(
            args, engine, actor, emit=_emit, today=_today, config=config or Config()
        )
    if command == "diary":
        entries = diary.diary(
            engine, actor, today=_today(args.today), horizon_days=args.horizon_days
        )
        _emit(
            args,
            entries,
            render_table(entries, ["due", "entity", "id", "state"]) if entries else "(diary empty)",
        )
        return 0
    if command == "export":
        payload = porting.export_entity(engine, actor, args.entity)
        print(render_json(payload))
        return 0
    if command == "import":
        config = Config.from_env()
        raw = Path(args.path).read_bytes()
        if len(raw) > config.import_max_bytes:
            raise refuse("too_large", "import file too large")
        rows = porting.parse_import_text(raw.decode("utf-8"), max_bytes=config.import_max_bytes)
        result = porting.import_rows(engine, actor, args.entity, rows)
        _emit(args, result, render_json(result))
        return 1 if result["quarantined"] else 0
    if command == "backup":
        if args.backup_command == "create":
            dest = backup.create_backup(engine, actor, args.path)
            _emit(args, {"backup": str(dest)}, f"backup created: {dest}")
        else:
            live = backup.restore_backup(engine, actor, args.path)
            _emit(args, {"restored": str(live)}, f"restored: {live}")
        return 0
    if command == "portal":
        payload = portal.portal_export(engine, actor, args.client_account_id)
        print(render_json(payload))
        return 0
    if command == "sweep":
        payload = sweeps.run_all(engine, actor, today=_today(args.today))
        _emit(args, payload, render_json(payload))
        return 0
    if command == "search":
        payload = search.search(engine, actor, args.query, limit=args.limit)
        _emit(args, payload, render_json(payload))
        return 0 if payload["total"] else 1
    if command == "analytics":
        payload = ANALYTICS[args.name](engine, actor)
        _emit(args, payload, render_json(payload))
        return 0
    if command == "audit":
        engine.authorize_read(actor)
        rows = engine.store.audit_trail(args.limit)
        _emit(args, rows, render_table(rows, ["id", "actor", "action", "entity", "record_id"]))
        return 0
    raise refuse("bad_value", f"unknown command {command!r}")


def _entity(args: argparse.Namespace, engine: Engine, actor: str) -> int:
    sub: str = args.entity_command
    if sub == "create":
        row = engine.create(actor, args.entity, _parse_sets(args.entity, args.sets))
        _emit(args, row, render_record(row))
        return 0
    if sub == "list":
        filters = {"state": args.state} if args.state else {}
        total, rows = engine.list_page(actor, args.entity, filters, limit=args.limit)
        payload = {"total": total, "records": rows}
        if args.table:
            text = render_table(rows, ["id", "state", "created_at"])
        else:
            text = "\n\n".join(render_record(row) for row in rows) or "(no records)"
        _emit(args, payload, text)
        return 0
    if sub == "get":
        row = engine.get(actor, args.entity, args.id)
        _emit(args, row, render_record(row))
        return 0
    if sub == "update":
        row = engine.update(actor, args.entity, args.id, _parse_sets(args.entity, args.sets))
        _emit(args, row, render_record(row))
        return 0
    if sub == "transition":
        row = engine.transition(actor, args.entity, args.id, args.target)
        _emit(args, row, render_record(row))
        return 0
    raise refuse("bad_value", f"unknown entity command {sub!r}")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        config = Config.from_env()
        observability.configure_logging(config)
        observability.init_error_tracking(config)
        db_path = Path(args.db) if args.db else config.db_path
        engine = Engine(Store(db_path))
        try:
            return dispatch(args, engine, config)
        finally:
            engine.store.close()
    except DomainError as exc:
        print(json.dumps({"error": exc.code, "message": exc.message}), file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 1
    except Exception as exc:  # unexpected: report, then surface as unusable
        observability.capture_error(exc)
        print(json.dumps({"error": "internal_error", "message": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
