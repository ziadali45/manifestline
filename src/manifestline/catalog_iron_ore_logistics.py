"""Catalogue declarations: iron_ore_logistics."""

from manifestline.declarations import declare

IRON_ORE_SHIPMENT = declare(
    "iron_ore_shipment",
    "contracted,stockpiled,loaded,delivered,cancelled",
    "reference:text:r ore_kind:enum:hematite|magnetite|limonite|siderite|taconite:r "
    "grade_class:enum:direct_shipping|beneficiated|pellet_feed|sinter_fines|lump:r "
    "wagon_count:count freight_cents:cents ship_on:date",
    transitions="contracted>stockpiled contracted>cancelled stockpiled>loaded loaded>delivered",
)
IRON_ORE_STOCKPILE_LOT = declare(
    "iron_ore_stockpile_lot",
    "formed,sampled,reclaimed,loaded,rejected",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r stockpile_name:text:r "
    "wagon_count:count lot_weight_grams:grams handling_cents:cents formed_on:date",
    transitions="formed>sampled formed>rejected sampled>reclaimed sampled>rejected "
    "reclaimed>loaded",
)
IRON_ORE_ASSAY_CERTIFICATE = declare(
    "iron_ore_assay_certificate",
    "sampled,assayed,passed,failed,retested",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r iron_content_bp:bp silica_bp:bp "
    "alumina_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>retested retested>passed "
    "retested>failed",
)
IRON_ORE_TRAIN_RAKE = declare(
    "iron_ore_train_rake",
    "assembled,loading,loaded,departed,held",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r rail_operator:text:r "
    "wagon_count:count rake_weight_grams:grams haulage_cents:cents assembled_on:date",
    transitions="assembled>loading assembled>held loading>loaded loaded>departed held>assembled",
)
IRON_ORE_PORT_STOCKYARD_RECEIPT = declare(
    "iron_ore_port_stockyard_receipt",
    "expected,received,stored,reclaimed,contaminated",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r stockyard_name:text:r "
    "wagon_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>reclaimed received>contaminated "
    "contaminated>stored",
)
IRON_ORE_MOISTURE_DECLARATION = declare(
    "iron_ore_moisture_declaration",
    "drafted,declared,verified,rejected",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r "
    "moisture_basis:enum:transportable_limit|flow_point|imsbc_group_a|imsbc_group_c:r "
    "moisture_bp:bp hold_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
IRON_ORE_SHIP_LOADER_RUN = declare(
    "iron_ore_ship_loader_run",
    "queued,loading,trimmed,completed,failed",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r loader_name:text:r hold_count:count "
    "loaded_grams:grams loading_cents:cents run_on:date",
    transitions="queued>loading loading>trimmed trimmed>completed loading>failed failed>queued",
)
IRON_ORE_BLENDING_ORDER = declare(
    "iron_ore_blending_order",
    "requested,blending,blended,despatched,cancelled",
    "iron_ore_shipment:ref:iron_ore_shipment:r code:text:r target_iron_bp:bp wagon_count:count "
    "blended_grams:grams blending_cents:cents ordered_on:date",
    transitions="requested>blending requested>cancelled blending>blended blended>despatched",
)
