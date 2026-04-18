"""Industrial analytics: area health analytics."""

from __future__ import annotations


def semiconductor_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Semiconductor Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "chip_consignment",
        "device_kind",
        "cassette_count",
        "chip_probe_test",
        ("chip_wafer_lot", "wafer_grams", "accepted", "fab_name"),
        ("chip_export_licence", "licence_kind"),
        "consignments",
    )
