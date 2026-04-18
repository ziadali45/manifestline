"""Catalogue declarations: semiconductor_logistics."""

from manifestline.declarations import declare

CHIP_CONSIGNMENT = declare(
    "chip_consignment",
    "booked,packed,shipped,delivered,cancelled",
    "reference:text:r device_kind:enum:logic|memory|power|sensor|analogue:r "
    "pack_kind:enum:cassette|tape_reel|tray|wafer_shipper:r cassette_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>packed booked>cancelled packed>shipped shipped>delivered",
)
CHIP_WAFER_LOT = declare(
    "chip_wafer_lot",
    "received,inspected,accepted,rejected",
    "chip_consignment:ref:chip_consignment:r code:text:r fab_name:text:r "
    "cassette_count:count wafer_grams:grams wafer_cents:cents received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
CHIP_DICING_RUN = declare(
    "chip_dicing_run",
    "queued,dicing,inspected,completed,failed",
    "chip_consignment:ref:chip_consignment:r code:text:r "
    "blade_kind:enum:resin_bond|metal_bond|laser|stealth:r wafer_count:count "
    "diced_grams:grams dicing_cents:cents diced_on:date",
    transitions="queued>dicing dicing>inspected inspected>completed dicing>failed failed>queued",
)
CHIP_PROBE_TEST = declare(
    "chip_probe_test",
    "sampled,probing,passed,failed,retested",
    "chip_consignment:ref:chip_consignment:r code:text:r yield_bp:bp defect_bp:bp "
    "sample_count:count probing_cents:cents tested_on:date",
    transitions="sampled>probing probing>passed probing>failed "
    "failed>retested retested>passed retested>failed",
)
CHIP_EXPORT_LICENCE = declare(
    "chip_export_licence",
    "drafted,declared,verified,rejected",
    "chip_consignment:ref:chip_consignment:r code:text:r "
    "licence_kind:enum:dual_use|end_user|technology|re_export:r fab_count:count "
    "licence_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
CHIP_DRY_STORE_RECEIPT = declare(
    "chip_dry_store_receipt",
    "expected,received,stored,released,damaged",
    "chip_consignment:ref:chip_consignment:r code:text:r store_name:text:r "
    "cassette_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
CHIP_MOISTURE_PACKING_ORDER = declare(
    "chip_moisture_packing_order",
    "requested,filled,barrier_sealed,despatched,cancelled",
    "chip_consignment:ref:chip_consignment:r code:text:r cassette_count:count "
    "packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled "
    "filled>barrier_sealed barrier_sealed>despatched",
)
CHIP_CARRIER_INSPECTION = declare(
    "chip_carrier_inspection",
    "booked,inspecting,cleared,condemned",
    "chip_consignment:ref:chip_consignment:r code:text:r "
    "carrier_kind:enum:foup|fosb|tape_reel|tray:r carrier_count:count "
    "humidity_bp:bp inspection_cents:cents inspected_on:date",
    transitions="booked>inspecting inspecting>cleared inspecting>condemned condemned>booked",
)
