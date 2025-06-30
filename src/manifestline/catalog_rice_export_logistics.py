"""Catalogue declarations: rice_export_logistics."""

from manifestline.declarations import declare

RICE_EXPORT_SHIPMENT = declare(
    "rice_export_shipment",
    "contracted,milled,bagged,delivered,cancelled",
    "reference:text:r rice_kind:enum:basmati|jasmine|long_grain|parboiled|broken:r "
    "grade_class:enum:premium|grade_a|grade_b|industrial:r bag_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>milled contracted>cancelled milled>bagged bagged>delivered",
)
RICE_MILLING_LOT = declare(
    "rice_milling_lot",
    "received,milled,polished,bagged,rejected",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r mill_name:text:r "
    "bag_count:count lot_weight_grams:grams milling_cents:cents milled_on:date",
    transitions="received>milled received>rejected milled>polished polished>bagged "
    "polished>rejected",
)
RICE_QUALITY_CERTIFICATE = declare(
    "rice_quality_certificate",
    "sampled,tested,passed,failed,retested",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r broken_bp:bp moisture_bp:bp "
    "chalky_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
RICE_WAREHOUSE_RECEIPT = declare(
    "rice_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r warehouse_name:text:r "
    "bag_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
RICE_ORIGIN_DECLARATION = declare(
    "rice_origin_declaration",
    "drafted,declared,verified,rejected",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r "
    "origin_kind:enum:single_origin|blended_origin|re_export:r farm_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
RICE_PARBOILING_RUN = declare(
    "rice_parboiling_run",
    "queued,soaking,steaming,dried,failed",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r plant_name:text:r "
    "batch_count:count parboiled_grams:grams parboiling_cents:cents run_on:date",
    transitions="queued>soaking soaking>steaming steaming>dried soaking>failed failed>queued",
)
RICE_CONTAINER_STUFFING_ORDER = declare(
    "rice_container_stuffing_order",
    "requested,stuffing,sealed,despatched,cancelled",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r depot_name:text:r "
    "container_count:count stuffed_grams:grams stuffing_cents:cents ordered_on:date",
    transitions="requested>stuffing requested>cancelled stuffing>sealed sealed>despatched",
)
RICE_FORTIFICATION_BATCH = declare(
    "rice_fortification_batch",
    "drafted,fortified,tested,approved,rejected",
    "rice_export_shipment:ref:rice_export_shipment:r code:text:r "
    "nutrient_kind:enum:iron|folic_acid|vitamin_a|zinc|multi_nutrient:r dosage_bp:bp "
    "batch_count:count fortification_cents:cents produced_on:date",
    transitions="drafted>fortified fortified>tested tested>approved tested>rejected",
)
