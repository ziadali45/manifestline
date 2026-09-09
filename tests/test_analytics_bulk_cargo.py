"""Exact health analytics for the bulk_cargo commodity areas."""

import pytest

from commodity_rows import BULK_CARGO_ROWS
from conftest import assayed_health_case
from manifestline import analytics_bulk_cargo as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.bauxite_logistics_health,
        "bauxite_consignment",
        "boehmitic",
        "bauxite_alumina_assay",
        (
            "bauxite_mine_lot",
            "accepted",
            "ore_grams",
            24000000000,
            "pit_name",
            "Laterite bauxite pit",
        ),
        ("bauxite_export_certificate", "BXEC-53-H1", "certificate_kind", "moisture"),
    ),
    (
        ana.alumina_logistics_health,
        "alumina_consignment",
        "calcined",
        "alumina_purity_assay",
        (
            "alumina_refinery_lot",
            "accepted",
            "alumina_grams",
            2400000000,
            "refinery_name",
            "Calcined alumina refinery",
        ),
        ("alumina_quality_certificate", "ALQC-53-H1", "certificate_kind", "purity"),
    ),
    (
        ana.urea_logistics_health,
        "urea_consignment",
        "prilled",
        "urea_nitrogen_assay",
        (
            "urea_plant_lot",
            "accepted",
            "urea_grams",
            1000000000,
            "plant_name",
            "Granular urea plant",
        ),
        ("urea_export_certificate", "UREC-53-H1", "certificate_kind", "nitrogen_content"),
    ),
    (
        ana.sulphur_logistics_health,
        "sulphur_consignment",
        "granular",
        "sulphur_purity_assay",
        (
            "sulphur_recovery_lot",
            "accepted",
            "sulphur_grams",
            14400000000,
            "recovery_unit_name",
            "Sulphur recovery unit",
        ),
        ("sulphur_hazard_certificate", "SUHC-53-H1", "certificate_kind", "hydrogen_sulphide"),
    ),
    (
        ana.bitumen_logistics_health,
        "bitumen_consignment",
        "penetration_80_100",
        "bitumen_penetration_assay",
        (
            "bitumen_refinery_lot",
            "accepted",
            "bitumen_grams",
            400000000,
            "refinery_name",
            "Bitumen refinery",
        ),
        ("bitumen_quality_certificate", "BTQC-53-H1", "certificate_kind", "penetration"),
    ),
    (
        ana.ethanol_logistics_health,
        "ethanol_consignment",
        "anhydrous",
        "ethanol_purity_assay",
        (
            "ethanol_distillery_lot",
            "accepted",
            "ethanol_grams",
            2400000000,
            "distillery_name",
            "Fuel ethanol distillery",
        ),
        ("ethanol_excise_certificate", "ETEC-53-H1", "certificate_kind", "excise"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, BULK_CARGO_ROWS, case)
