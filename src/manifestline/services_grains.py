"""Grains services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "quinoa_consignment_position": (
        "quinoa_consignment",
        ("seed_kind", "pack_kind", "bag_count"),
        "quinoa_moisture_assay",
        ("quinoa_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("quinoa_warehouse_receipt", "bag_count", ("stored", "released")),
        ("quinoa_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
    ),
    "lentil_consignment_position": (
        "lentil_consignment",
        ("lentil_kind", "pack_kind", "bag_count"),
        "lentil_moisture_assay",
        ("lentil_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("lentil_warehouse_receipt", "bag_count", ("stored", "released")),
        ("lentil_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
    ),
    "chickpea_consignment_position": (
        "chickpea_consignment",
        ("chickpea_kind", "pack_kind", "bag_count"),
        "chickpea_moisture_assay",
        ("chickpea_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("chickpea_warehouse_receipt", "bag_count", ("stored", "released")),
        ("chickpea_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
    ),
    "soybean_consignment_position": (
        "soybean_consignment",
        ("soybean_kind", "format_kind", "bag_count"),
        "soybean_protein_assay",
        ("soybean_harvest_lot", ("bag_count", "lot_cents"), ("graded",)),
        ("soybean_warehouse_receipt", "bag_count", ("stored", "released")),
        ("soybean_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)),
    ),
    "maize_export_shipment_position": (
        "maize_export_shipment",
        ("maize_kind", "grade_class", "wagon_count"),
        "maize_quality_assay",
        ("maize_elevator_lot", ("wagon_count", "lot_cents"), ("loaded",)),
        ("maize_silo_receipt", "wagon_count", ("stored", "released")),
        ("maize_loading_order", ("wagon_count", "loaded_grams"), ("despatched",)),
    ),
    "sorghum_consignment_position": (
        "sorghum_consignment",
        ("sorghum_kind", "pack_kind", "bag_count"),
        "sorghum_tannin_assay",
        ("sorghum_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("sorghum_warehouse_receipt", "bag_count", ("stored", "released")),
        ("sorghum_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
    ),
    "millet_consignment_position": (
        "millet_consignment",
        ("millet_kind", "pack_kind", "bag_count"),
        "millet_moisture_assay",
        ("millet_harvest_lot", ("bag_count", "lot_cents"), ("polished",)),
        ("millet_warehouse_receipt", "bag_count", ("stored", "released")),
        ("millet_packing_order", ("bag_count", "packed_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
