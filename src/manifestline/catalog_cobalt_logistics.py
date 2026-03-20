"""Catalogue declarations: cobalt_logistics."""

from manifestline.declarations import declare

COBALT_CONSIGNMENT = declare(
    "cobalt_consignment",
    "contracted,drummed,shipped,delivered,cancelled",
    "reference:text:r "
    "product_kind:enum:cobalt_hydroxide|cobalt_sulfate|cobalt_metal|mixed_hydroxide_precipitate:r "
    "destination_kind:enum:refinery|battery_precursor_plant|alloy_maker|trader_warehouse:r "
    "drum_count:count freight_cents:cents ship_on:date",
    transitions="contracted>drummed contracted>cancelled drummed>shipped shipped>delivered",
)
COBALT_FEED_LOT = declare(
    "cobalt_feed_lot",
    "received,filtered,dried,loaded,rejected",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r plant_name:text:r drum_count:count "
    "feed_grams:grams lot_cents:cents received_on:date",
    transitions="received>filtered received>rejected filtered>dried dried>loaded",
)
COBALT_PRECIPITATION_BATCH = declare(
    "cobalt_precipitation_batch",
    "queued,precipitated,washed,filtered,failed",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r "
    "reagent_kind:enum:magnesia|lime|soda_ash:r reactor_count:count precipitated_grams:grams "
    "precipitation_cents:cents run_on:date",
    transitions="queued>precipitated precipitated>washed washed>filtered precipitated>failed "
    "failed>queued",
)
COBALT_ASSAY_CERTIFICATE = declare(
    "cobalt_assay_certificate",
    "sampled,analysed,passed,failed,retested",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r laboratory_name:text:r "
    "cobalt_grade_bp:bp moisture_bp:bp sample_count:count assay_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested retested>passed "
    "retested>failed",
)
COBALT_SULFATE_CRYSTALLISATION_RUN = declare(
    "cobalt_sulfate_crystallisation_run",
    "planned,crystallising,centrifuged,bagged,failed",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r "
    "crystal_kind:enum:heptahydrate|monohydrate:r crystalliser_count:count crystal_grams:grams "
    "crystallisation_cents:cents run_on:date",
    transitions="planned>crystallising crystallising>centrifuged centrifuged>bagged "
    "crystallising>failed failed>planned",
)
COBALT_DUE_DILIGENCE_DECLARATION = declare(
    "cobalt_due_diligence_declaration",
    "drafted,declared,verified,rejected",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r "
    "audit_scheme:enum:oecd|rmap|chain_of_custody:r mine_count:count declaration_cents:cents "
    "declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
COBALT_BONDED_WAREHOUSE_RECEIPT = declare(
    "cobalt_bonded_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r warehouse_name:text:r "
    "drum_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
COBALT_DRUMMING_ORDER = declare(
    "cobalt_drumming_order",
    "requested,filled,sealed,despatched,cancelled",
    "cobalt_consignment:ref:cobalt_consignment:r code:text:r drum_count:count drummed_grams:grams "
    "drumming_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
