"""Health, Prometheus metrics and structured logging.

Metrics are genuinely rendered with prometheus-client from live
database counts. Error tracking is opt-in via a Sentry DSN from the
environment; unset means disabled, never a fake signal.
"""

from __future__ import annotations

import logging
import sys
from typing import Any

import sentry_sdk
import structlog
from prometheus_client import CollectorRegistry, Gauge, generate_latest

from manifestline import catalog
from manifestline.config import Config
from manifestline.engine import Engine


def configure_logging(config: Config) -> structlog.stdlib.BoundLogger:
    """Structured JSON logging via structlog, level from config."""
    logging.basicConfig(format="%(message)s", stream=sys.stderr, level=config.log_level)
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(getattr(logging, config.log_level)),
        cache_logger_on_first_use=True,
    )
    logger: structlog.stdlib.BoundLogger = structlog.get_logger("manifestline")
    return logger


def init_error_tracking(config: Config) -> bool:
    """Initialise Sentry when a DSN is configured; unset means disabled."""
    if not config.sentry_dsn:
        return False
    sentry_sdk.init(dsn=config.sentry_dsn, traces_sample_rate=0.0)
    return True


def capture_error(exc: BaseException) -> None:
    """Report an unexpected failure to the configured error tracker."""
    sentry_sdk.capture_exception(exc)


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
