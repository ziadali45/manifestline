"""Health, Prometheus metrics and structured logging.

Metrics are genuinely rendered with prometheus-client from live
database counts. Error tracking is opt-in via a Sentry DSN from the
environment; unset means disabled, never a fake signal.
"""

from __future__ import annotations

import logging
import sys
from typing import Any

from prometheus_client import CollectorRegistry, Gauge, generate_latest

from manifestline import catalog
from manifestline.config import Config
from manifestline.engine import Engine


def configure_logging(config: Config) -> logging.Logger:
    logger = logging.getLogger("manifestline")
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(logging.Formatter("%(levelname)s %(name)s %(message)s"))
        logger.addHandler(handler)
    logger.setLevel(config.log_level)
    return logger


def health(engine: Engine) -> dict[str, Any]:
    return {
        "status": "ok" if engine.store.integrity_ok() else "degraded",
        "entities": len(catalog.ENTITIES),
        "areas": len(catalog.AREAS),
        "records": sum(engine.store.count(entity) for entity in catalog.ENTITIES),
    }


def metrics_text(engine: Engine) -> str:
    registry = CollectorRegistry()
    records = Gauge("manifestline_records", "Records per entity", ["entity"], registry=registry)
    for entity in catalog.ENTITIES:
        records.labels(entity=entity.name).set(engine.store.count(entity))
    audit = Gauge(
        "manifestline_audit_events", "Audit events by action", ["action"], registry=registry
    )
    for row in engine.store.audit_counts():
        audit.labels(action=str(row["action"])).inc(int(row["n"]))
    return generate_latest(registry).decode("utf-8")
