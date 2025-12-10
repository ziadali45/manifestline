"""Analytics Minerals: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def slate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Slate logistics consignments by slate kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "slate_consignment", ("crate_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("slate_flexural_assay")
    done = q.totals("slate_block_lot", ("block_grams",), ("trimmed",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("slate_consignment"),
        "consignments_by_slate_kind": q.count("slate_consignment", "slate_kind"),
        "crate_count": loads["crate_count"],
        "freight_cents": loads["freight_cents"],
        "slate_flexural_assay_by_state": checks,
        "slate_flexural_assay_pass_bp": ratio_bp(passed, passed + failed),
        "trimmed_block_grams": done["block_grams"],
        "trimmed_block_grams_by_quarry_name": q.group(
            "slate_block_lot",
            "quarry_name",
            "block_grams",
            ("trimmed",),
        ),
        "slate_origin_declaration_by_declaration_kind": q.count(
            "slate_origin_declaration", "declaration_kind"
        ),
    }


def limestone_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Limestone logistics consignments by limestone kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "limestone_consignment", ("wagon_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("limestone_purity_assay")
    done = q.totals("limestone_quarry_lot", ("stone_grams",), ("screened",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("limestone_consignment"),
        "consignments_by_limestone_kind": q.count("limestone_consignment", "limestone_kind"),
        "wagon_count": loads["wagon_count"],
        "freight_cents": loads["freight_cents"],
        "limestone_purity_assay_by_state": checks,
        "limestone_purity_assay_pass_bp": ratio_bp(passed, passed + failed),
        "screened_stone_grams": done["stone_grams"],
        "screened_stone_grams_by_quarry_name": q.group(
            "limestone_quarry_lot",
            "quarry_name",
            "stone_grams",
            ("screened",),
        ),
        "limestone_export_declaration_by_declaration_kind": q.count(
            "limestone_export_declaration", "declaration_kind"
        ),
    }


def silica_sand_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Silica sand logistics consignments by sand kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "silica_sand_consignment", ("bulk_bag_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("silica_sand_purity_assay")
    done = q.totals("silica_sand_pit_lot", ("sand_grams",), ("dried",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("silica_sand_consignment"),
        "consignments_by_sand_kind": q.count("silica_sand_consignment", "sand_kind"),
        "bulk_bag_count": loads["bulk_bag_count"],
        "freight_cents": loads["freight_cents"],
        "silica_sand_purity_assay_by_state": checks,
        "silica_sand_purity_assay_pass_bp": ratio_bp(passed, passed + failed),
        "dried_sand_grams": done["sand_grams"],
        "dried_sand_grams_by_pit_name": q.group(
            "silica_sand_pit_lot",
            "pit_name",
            "sand_grams",
            ("dried",),
        ),
        "silica_sand_export_declaration_by_declaration_kind": q.count(
            "silica_sand_export_declaration", "declaration_kind"
        ),
    }


def feldspar_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Feldspar logistics consignments by feldspar kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "feldspar_consignment", ("bulk_bag_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("feldspar_alkali_assay")
    done = q.totals("feldspar_ore_lot", ("ore_grams",), ("milled",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("feldspar_consignment"),
        "consignments_by_feldspar_kind": q.count("feldspar_consignment", "feldspar_kind"),
        "bulk_bag_count": loads["bulk_bag_count"],
        "freight_cents": loads["freight_cents"],
        "feldspar_alkali_assay_by_state": checks,
        "feldspar_alkali_assay_pass_bp": ratio_bp(passed, passed + failed),
        "milled_ore_grams": done["ore_grams"],
        "milled_ore_grams_by_mine_name": q.group(
            "feldspar_ore_lot",
            "mine_name",
            "ore_grams",
            ("milled",),
        ),
        "feldspar_export_declaration_by_declaration_kind": q.count(
            "feldspar_export_declaration", "declaration_kind"
        ),
    }


def kaolin_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Kaolin logistics consignments by kaolin kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "kaolin_consignment", ("pallet_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("kaolin_brightness_assay")
    done = q.totals("kaolin_pit_lot", ("clay_grams",), ("refined",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("kaolin_consignment"),
        "consignments_by_kaolin_kind": q.count("kaolin_consignment", "kaolin_kind"),
        "pallet_count": loads["pallet_count"],
        "freight_cents": loads["freight_cents"],
        "kaolin_brightness_assay_by_state": checks,
        "kaolin_brightness_assay_pass_bp": ratio_bp(passed, passed + failed),
        "refined_clay_grams": done["clay_grams"],
        "refined_clay_grams_by_pit_name": q.group(
            "kaolin_pit_lot",
            "pit_name",
            "clay_grams",
            ("refined",),
        ),
        "kaolin_export_declaration_by_declaration_kind": q.count(
            "kaolin_export_declaration", "declaration_kind"
        ),
    }


def bentonite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Bentonite logistics consignments by bentonite kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "bentonite_consignment", ("bulk_bag_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("bentonite_swelling_assay")
    done = q.totals("bentonite_pit_lot", ("clay_grams",), ("activated",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("bentonite_consignment"),
        "consignments_by_bentonite_kind": q.count("bentonite_consignment", "bentonite_kind"),
        "bulk_bag_count": loads["bulk_bag_count"],
        "freight_cents": loads["freight_cents"],
        "bentonite_swelling_assay_by_state": checks,
        "bentonite_swelling_assay_pass_bp": ratio_bp(passed, passed + failed),
        "activated_clay_grams": done["clay_grams"],
        "activated_clay_grams_by_pit_name": q.group(
            "bentonite_pit_lot",
            "pit_name",
            "clay_grams",
            ("activated",),
        ),
        "bentonite_export_declaration_by_declaration_kind": q.count(
            "bentonite_export_declaration", "declaration_kind"
        ),
    }


def perlite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Perlite logistics consignments by perlite kind, tests and lots."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "perlite_consignment", ("bulk_bag_count", "freight_cents"), (), ("cancelled",)
    )
    checks = q.count("perlite_density_assay")
    done = q.totals("perlite_ore_lot", ("ore_grams",), ("expanded",))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("perlite_consignment"),
        "consignments_by_perlite_kind": q.count("perlite_consignment", "perlite_kind"),
        "bulk_bag_count": loads["bulk_bag_count"],
        "freight_cents": loads["freight_cents"],
        "perlite_density_assay_by_state": checks,
        "perlite_density_assay_pass_bp": ratio_bp(passed, passed + failed),
        "expanded_ore_grams": done["ore_grams"],
        "expanded_ore_grams_by_mine_name": q.group(
            "perlite_ore_lot",
            "mine_name",
            "ore_grams",
            ("expanded",),
        ),
        "perlite_export_declaration_by_declaration_kind": q.count(
            "perlite_export_declaration", "declaration_kind"
        ),
    }
