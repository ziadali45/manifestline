"""Catalogue declarations: soda_ash_logistics."""

from manifestline.declarations import declare

SODA_ASH_CONSIGNMENT = declare(
    "soda_ash_consignment",
    "contracted,bagged,shipped,delivered,cancelled",
    "reference:text:r soda_kind:enum:dense|light|food_grade|pharma_grade:r "
    "pack_kind:enum:bulk_vessel|big_bag|paper_bag|bulk_truck:r bag_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>bagged contracted>cancelled bagged>shipped shipped>delivered",
)
SODA_ASH_SILO_LOT = declare(
    "soda_ash_silo_lot",
    "milled,screened,siloed,loaded,rejected",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r plant_name:text:r "
    "bag_count:count lot_weight_grams:grams lot_cents:cents siloed_on:date",
    transitions="milled>screened milled>rejected screened>siloed siloed>loaded screened>rejected",
)
SODA_ASH_ASSAY_CERTIFICATE = declare(
    "soda_ash_assay_certificate",
    "sampled,tested,passed,failed,retested",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r purity_bp:bp "
    "chloride_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
SODA_ASH_BAGGING_RUN = declare(
    "soda_ash_bagging_run",
    "queued,bagging,sealed,palletised,failed",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r "
    "bag_kind:enum:woven_pp|paper_valve|big_bag_liner|bulk_liner:r bag_count:count "
    "filled_grams:grams bagging_cents:cents run_on:date",
    transitions="queued>bagging bagging>sealed sealed>palletised bagging>failed failed>queued",
)
SODA_ASH_CAKING_INSPECTION = declare(
    "soda_ash_caking_inspection",
    "scheduled,inspecting,passed,failed,rechecked",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r moisture_bp:bp "
    "caked_bag_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspecting inspecting>passed inspecting>failed failed>rechecked "
    "rechecked>passed rechecked>failed",
)
SODA_ASH_EXPORT_DECLARATION = declare(
    "soda_ash_export_declaration",
    "drafted,filed,cleared,rejected",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r "
    "end_use_kind:enum:glass_making|detergent|chemical_feedstock|water_treatment:r "
    "document_count:count declaration_cents:cents filed_on:date",
    transitions="drafted>filed filed>cleared filed>rejected",
)
SODA_ASH_WAREHOUSE_RECEIPT = declare(
    "soda_ash_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r warehouse_name:text:r "
    "bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SODA_ASH_BULK_LOADING_ORDER = declare(
    "soda_ash_bulk_loading_order",
    "requested,loading,trimmed,despatched,cancelled",
    "soda_ash_consignment:ref:soda_ash_consignment:r code:text:r hold_count:count "
    "loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>loading requested>cancelled loading>trimmed trimmed>despatched",
)
