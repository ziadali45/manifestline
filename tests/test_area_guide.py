"""Outcome tests for catalogue areas covered by the executed guide.

Each area's behaviour cases derive from its guide section, so the
worked records stay the single source of truth.
"""

import pytest

from conftest import guide_behaviour_cases

AREAS = (
    "alumina_logistics",
    "avocado_export_logistics",
    "banana_export_logistics",
    "bauxite_logistics",
    "bentonite_logistics",
    "berry_export_logistics",
    "bitumen_logistics",
    "blood_product_logistics",
    "bullion_logistics",
    "chickpea_trade_logistics",
    "citrus_export_logistics",
    "cobalt_logistics",
    "coir_fibre_logistics",
    "currency_shipment_logistics",
    "data_centre_equipment_logistics",
    "ethanol_logistics",
    "feldspar_logistics",
    "flax_fibre_logistics",
    "gemstone_logistics",
    "grape_export_logistics",
    "hemp_fibre_logistics",
    "kaolin_logistics",
    "lead_concentrate_logistics",
    "lentil_trade_logistics",
    "limestone_logistics",
    "maize_export_logistics",
    "mango_export_logistics",
    "medical_imaging_logistics",
    "millet_trade_logistics",
    "molybdenum_logistics",
    "organ_transport_logistics",
    "perlite_logistics",
    "pineapple_export_logistics",
    "quinoa_export_logistics",
    "rail_rolling_stock_logistics",
    "ramie_fibre_logistics",
    "semiconductor_logistics",
    "sesame_seed_logistics",
    "ship_engine_logistics",
    "silica_sand_logistics",
    "sisal_fibre_logistics",
    "slate_logistics",
    "sorghum_trade_logistics",
    "soybean_trade_logistics",
    "sulphur_logistics",
    "tea_export_logistics",
    "tin_concentrate_logistics",
    "transformer_logistics",
    "tungsten_logistics",
    "urea_logistics",
    "vaccine_logistics",
    "vanadium_logistics",
    "watch_jewellery_logistics",
    "wind_turbine_component_logistics",
    "zinc_concentrate_logistics",
)


@pytest.mark.parametrize("area", AREAS)
def test_guide_area_behaviour(area, behaviour) -> None:
    for entity, moves, overrides in guide_behaviour_cases(area):
        behaviour(entity, moves, **overrides)
