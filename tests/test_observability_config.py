"""Health, metrics, logging and configuration."""

from pathlib import Path

import pytest

from conftest import EXPECTED_ENTITIES, make_shipper
from manifestline import observability
from manifestline.config import Config
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_health_and_metrics(engine: Engine) -> None:
    make_shipper(engine)
    payload = observability.health(engine)
    assert payload["status"] == "ok"
    assert payload["entities"] == EXPECTED_ENTITIES
    assert payload["records"] == 1
    text = observability.metrics_text(engine)
    assert "manifestline_records" in text
    assert 'entity="shipper"' in text
    assert "manifestline_audit_events" in text


def test_config_from_env() -> None:
    config = Config.from_env({"MANIFESTLINE_DB": "/tmp/x.db", "MANIFESTLINE_LOG_LEVEL": "debug"})
    assert config.db_path == Path("/tmp/x.db")
    assert config.log_level == "DEBUG"
    assert config.sentry_dsn is None
    with pytest.raises(DomainError):
        Config.from_env({"MANIFESTLINE_LOG_LEVEL": "shouty"})


def test_configure_logging_idempotent() -> None:
    config = Config(log_level="WARNING")
    first = observability.configure_logging(config)
    second = observability.configure_logging(config)
    assert callable(first.info)
    assert callable(second.info)


def test_error_tracking_disabled_without_dsn() -> None:
    assert observability.init_error_tracking(Config()) is False


def test_error_tracking_initialises_with_dsn(monkeypatch) -> None:
    calls = {}
    monkeypatch.setattr(observability.sentry_sdk, "init", lambda **kw: calls.update(kw))
    config = Config(sentry_dsn="https://public@example.invalid/1")
    assert observability.init_error_tracking(config) is True
    assert calls == {"dsn": "https://public@example.invalid/1", "traces_sample_rate": 0.0}


def test_config_rates_from_env() -> None:
    config = Config.from_env(
        {"MANIFESTLINE_VAT_BP": "500", "MANIFESTLINE_DETENTION_FREE_DAYS": "3"}
    )
    assert config.vat_bp == 500
    assert config.detention_free_days == 3
    assert Config.from_env({}).vat_bp == 2000
    assert Config.from_env({}).detention_free_days == 7
    for env in (
        {"MANIFESTLINE_VAT_BP": "lots"},
        {"MANIFESTLINE_VAT_BP": "10001"},
        {"MANIFESTLINE_VAT_BP": "-1"},
        {"MANIFESTLINE_DETENTION_FREE_DAYS": "-2"},
    ):
        with pytest.raises(DomainError):
            Config.from_env(env)
