"""Catalogue declarations: ship_engine_logistics."""

from manifestline.declarations import declare

SHIP_ENGINE_CONSIGNMENT = declare(
    "ship_engine_consignment",
    "contracted,crated,shipped,delivered,cancelled",
    "reference:text:r "
    "engine_kind:enum:two_stroke|four_stroke|dual_fuel|auxiliary|hybrid:r "
    "pack_kind:enum:crated|skid_mounted|containerised|breakbulk:r "
    "engine_count:count freight_cents:cents ship_on:date",
    transitions="contracted>crated contracted>cancelled crated>shipped shipped>delivered",
)
SHIP_ENGINE_WORKS_LOT = declare(
    "ship_engine_works_lot",
    "received,inspected,accepted,rejected",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r "
    "works_name:text:r engine_count:count engine_grams:grams engine_cents:cents "
    "received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
SHIP_ENGINE_PRESERVATION_RUN = declare(
    "ship_engine_preservation_run",
    "queued,flushing,inhibited,sealed,failed",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r "
    "preservative_kind:enum:vapour_inhibitor|oil_film|nitrogen|desiccant:r "
    "cylinder_count:count preserved_grams:grams preservation_cents:cents "
    "preserved_on:date",
    transitions="queued>flushing flushing>inhibited inhibited>sealed flushing>failed failed>queued",
)
SHIP_ENGINE_TEST_BED_RUN = declare(
    "ship_engine_test_bed_run",
    "sampled,running,passed,failed,retested",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r load_bp:bp "
    "vibration_bp:bp sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>running running>passed running>failed "
    "failed>retested retested>passed retested>failed",
)
SHIP_ENGINE_CLASS_CERTIFICATE = declare(
    "ship_engine_class_certificate",
    "drafted,declared,verified,rejected",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r "
    "certificate_kind:enum:type_approval|nox|materials|shop_trial:r "
    "survey_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SHIP_ENGINE_QUAY_RECEIPT = declare(
    "ship_engine_quay_receipt",
    "expected,received,stored,released,damaged",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r "
    "quay_name:text:r engine_count:count stored_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SHIP_ENGINE_CRATING_ORDER = declare(
    "ship_engine_crating_order",
    "requested,cradled,crated,despatched,cancelled",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r "
    "engine_count:count crated_grams:grams crating_cents:cents ordered_on:date",
    transitions="requested>cradled requested>cancelled cradled>crated crated>despatched",
)
SHIP_ENGINE_SPARE_KIT = declare(
    "ship_engine_spare_kit",
    "picked,checked,sealed,short_picked",
    "ship_engine_consignment:ref:ship_engine_consignment:r code:text:r "
    "kit_kind:enum:overhaul|voyage|commissioning|warranty:r crate_count:count "
    "kit_grams:grams kit_cents:cents picked_on:date",
    transitions="picked>checked checked>sealed checked>short_picked short_picked>picked",
)
