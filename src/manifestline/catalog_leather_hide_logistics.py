"""Catalogue declarations: leather_hide_logistics."""

from manifestline.declarations import declare

LEATHER_HIDE_CONSIGNMENT = declare(
    "leather_hide_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r hide_kind:enum:bovine|sheep|goat|buffalo|pig:r "
    "process_stage:enum:raw_salted|wet_blue|crust|finished:r pallet_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
LEATHER_HIDE_PALLET_LOT = declare(
    "leather_hide_pallet_lot",
    "sorted,stacked,wrapped,shipped,rejected",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r grade_name:text:r "
    "hide_count:count lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="sorted>stacked sorted>rejected stacked>wrapped wrapped>shipped wrapped>rejected",
)
LEATHER_HIDE_GRADING_INSPECTION = declare(
    "leather_hide_grading_inspection",
    "scheduled,inspected,passed,failed,regraded",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r defect_count:count "
    "thickness_mm:mm inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>regraded "
    "regraded>passed",
)
LEATHER_WET_BLUE_DRUM_BATCH = declare(
    "leather_wet_blue_drum_batch",
    "queued,tanning,shaved,graded,failed",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r tannery_name:text:r "
    "hide_count:count chrome_content_bp:bp tanning_cents:cents tanned_on:date",
    transitions="queued>tanning tanning>shaved shaved>graded tanning>failed failed>queued",
)
LEATHER_SALTED_HIDE_CURE = declare(
    "leather_salted_hide_cure",
    "salted,stacked,cured,released,spoiled",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r salt_grams:grams "
    "cure_days:count curing_cents:cents salted_on:date",
    transitions="salted>stacked stacked>cured cured>released stacked>spoiled spoiled>stacked",
)
LEATHER_CHROME_COMPLIANCE_TEST = declare(
    "leather_chrome_compliance_test",
    "sampled,analysed,passed,failed,retested",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r "
    "hexavalent_chrome_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
LEATHER_WAREHOUSE_RECEIPT = declare(
    "leather_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r "
    "warehouse_name:text:r pallet_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
LEATHER_TRACEABILITY_DECLARATION = declare(
    "leather_traceability_declaration",
    "drafted,mapped,verified,rejected",
    "leather_hide_consignment:ref:leather_hide_consignment:r code:text:r farm_count:count "
    "traced_share_bp:bp declaration_cents:cents verified_on:date",
    transitions="drafted>mapped mapped>verified mapped>rejected",
)
ENTITIES = (
    LEATHER_HIDE_CONSIGNMENT,
    LEATHER_HIDE_PALLET_LOT,
    LEATHER_HIDE_GRADING_INSPECTION,
    LEATHER_WET_BLUE_DRUM_BATCH,
    LEATHER_SALTED_HIDE_CURE,
    LEATHER_CHROME_COMPLIANCE_TEST,
    LEATHER_WAREHOUSE_RECEIPT,
    LEATHER_TRACEABILITY_DECLARATION,
)
