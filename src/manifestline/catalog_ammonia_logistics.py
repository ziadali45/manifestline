"""Catalogue declarations: ammonia_logistics."""

from manifestline.declarations import declare

AMMONIA_CONSIGNMENT = declare(
    "ammonia_consignment",
    "nominated,loaded,shipped,delivered,cancelled",
    "reference:text:r ammonia_kind:enum:grey|blue|green|conventional:r "
    "cargo_form:enum:refrigerated|pressurised|aqueous:r tank_count:count freight_cents:cents "
    "ship_on:date",
    transitions="nominated>loaded nominated>cancelled loaded>shipped shipped>delivered",
)
AMMONIA_REFRIGERATED_LOT = declare(
    "ammonia_refrigerated_lot",
    "produced,cooled,loaded,shipped,rejected",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r plant_name:text:r "
    "tank_count:count lot_weight_grams:grams lot_cents:cents loaded_on:date",
    transitions="produced>cooled produced>rejected cooled>loaded loaded>shipped loaded>rejected",
)
AMMONIA_PURITY_ASSAY = declare(
    "ammonia_purity_assay",
    "sampled,analysed,passed,failed,retested",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r purity_bp:bp water_bp:bp "
    "sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
AMMONIA_SYNTHESIS_RUN = declare(
    "ammonia_synthesis_run",
    "queued,synthesising,condensed,stored,failed",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r plant_name:text:r "
    "feed_gas_grams:grams ammonia_grams:grams synthesis_cents:cents run_on:date",
    transitions="queued>synthesising synthesising>condensed condensed>stored "
    "synthesising>failed failed>queued",
)
AMMONIA_HAZARD_DECLARATION = declare(
    "ammonia_hazard_declaration",
    "drafted,submitted,approved,rejected",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r "
    "hazard_class:enum:toxic_gas|corrosive|environmental:r shipment_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>submitted submitted>approved submitted>rejected",
)
AMMONIA_SPHERE_STORAGE_RECEIPT = declare(
    "ammonia_sphere_storage_receipt",
    "expected,received,stored,released,isolated",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r terminal_name:text:r "
    "sphere_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>isolated "
    "isolated>stored",
)
AMMONIA_CRACKING_BATCH = declare(
    "ammonia_cracking_batch",
    "received,cracking,purified,compressed,vented",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r "
    "cracker_kind:enum:catalytic|thermal|plasma:r "
    "hydrogen_grade:enum:fuel_cell|industrial|refinery:r batch_count:count "
    "hydrogen_grams:grams cracking_cents:cents cracked_on:date",
    transitions="received>cracking cracking>purified purified>compressed cracking>vented "
    "vented>received",
)
AMMONIA_TANK_CONTAINER_ORDER = declare(
    "ammonia_tank_container_order",
    "requested,purged,filled,despatched,cancelled",
    "ammonia_consignment:ref:ammonia_consignment:r code:text:r container_count:count "
    "filled_grams:grams filling_cents:cents ordered_on:date",
    transitions="requested>purged requested>cancelled purged>filled filled>despatched",
)
