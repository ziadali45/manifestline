"""Catalogue declarations: granite_marble_logistics."""

from manifestline.declarations import declare

STONE_CONSIGNMENT = declare(
    "stone_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r stone_kind:enum:granite|marble|travertine|slate|quartzite:r "
    "product_form:enum:block|slab|tile|cut_to_size:r crate_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
STONE_SLAB_CRATE = declare(
    "stone_slab_crate",
    "cut,polished,crated,shipped,rejected",
    "stone_consignment:ref:stone_consignment:r code:text:r "
    "finish:enum:polished|honed|flamed|brushed:r slab_count:count crate_weight_grams:grams "
    "crating_cents:cents crated_on:date",
    transitions="cut>polished cut>rejected polished>crated crated>shipped crated>rejected",
)
STONE_BLOCK_QUARRY_LOT = declare(
    "stone_block_quarry_lot",
    "extracted,squared,graded,shipped,rejected",
    "stone_consignment:ref:stone_consignment:r code:text:r quarry_name:text:r "
    "block_count:count lot_weight_grams:grams lot_cents:cents extracted_on:date",
    transitions="extracted>squared extracted>rejected squared>graded graded>shipped "
    "graded>rejected",
)
STONE_SLAB_INSPECTION = declare(
    "stone_slab_inspection",
    "scheduled,inspected,passed,failed,repaired",
    "stone_consignment:ref:stone_consignment:r code:text:r slab_length_mm:mm "
    "slab_width_mm:mm crack_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>repaired "
    "repaired>passed",
)
STONE_GANG_SAW_RUN = declare(
    "stone_gang_saw_run",
    "queued,sawing,slabbed,released,failed",
    "stone_consignment:ref:stone_consignment:r code:text:r saw_name:text:r slab_count:count "
    "blade_count:count sawing_cents:cents run_on:date",
    transitions="queued>sawing sawing>slabbed slabbed>released sawing>failed failed>queued",
)
STONE_RESIN_TREATMENT_BATCH = declare(
    "stone_resin_treatment_batch",
    "queued,treated,cured,certified,failed",
    "stone_consignment:ref:stone_consignment:r code:text:r "
    "resin_kind:enum:epoxy|polyester|acrylic:r slab_count:count treatment_cents:cents "
    "treated_on:date",
    transitions="queued>treated treated>cured cured>certified treated>failed failed>queued",
)
STONE_AFRAME_TRANSPORT_ORDER = declare(
    "stone_aframe_transport_order",
    "booked,loaded,despatched,delivered,cancelled",
    "stone_consignment:ref:stone_consignment:r code:text:r carrier_name:text:r "
    "aframe_count:count load_weight_grams:grams transport_cents:cents loaded_on:date",
    transitions="booked>loaded booked>cancelled loaded>despatched despatched>delivered",
)
STONE_WAREHOUSE_RECEIPT = declare(
    "stone_warehouse_receipt",
    "expected,received,stored,released,chipped",
    "stone_consignment:ref:stone_consignment:r code:text:r warehouse_name:text:r "
    "crate_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>chipped chipped>stored",
)
ENTITIES = (
    STONE_CONSIGNMENT,
    STONE_SLAB_CRATE,
    STONE_BLOCK_QUARRY_LOT,
    STONE_SLAB_INSPECTION,
    STONE_GANG_SAW_RUN,
    STONE_RESIN_TREATMENT_BATCH,
    STONE_AFRAME_TRANSPORT_ORDER,
    STONE_WAREHOUSE_RECEIPT,
)
