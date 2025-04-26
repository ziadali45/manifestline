"""Catalogue declarations: barley_malt_logistics."""

from manifestline.declarations import declare

BARLEY_MALT_SHIPMENT = declare(
    "barley_malt_shipment",
    "contracted,malted,bagged,delivered,cancelled",
    "reference:text:r malt_kind:enum:pale_ale|pilsner|munich|caramel|roasted:r "
    "barley_class:enum:two_row|six_row|winter|spring:r bag_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>malted contracted>cancelled malted>bagged bagged>delivered",
)
BARLEY_MALTING_LOT = declare(
    "barley_malting_lot",
    "steeped,germinated,kilned,bagged,rejected",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r malthouse_name:text:r "
    "bag_count:count lot_weight_grams:grams malting_cents:cents malted_on:date",
    transitions="steeped>germinated steeped>rejected germinated>kilned kilned>bagged "
    "kilned>rejected",
)
BARLEY_MALT_ANALYSIS_CERTIFICATE = declare(
    "barley_malt_analysis_certificate",
    "sampled,analysed,passed,failed,retested",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r extract_bp:bp moisture_bp:bp "
    "protein_bp:bp sample_count:count analysis_cents:cents analysed_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
BARLEY_MALT_SILO_RECEIPT = declare(
    "barley_malt_silo_receipt",
    "expected,received,stored,released,damaged",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r silo_name:text:r "
    "bag_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
BARLEY_MALT_FOOD_SAFETY_DECLARATION = declare(
    "barley_malt_food_safety_declaration",
    "drafted,declared,verified,rejected",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r "
    "hazard_kind:enum:mycotoxin|pesticide|heavy_metal|allergen:r supplier_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BARLEY_STEEPING_RUN = declare(
    "barley_steeping_run",
    "queued,steeping,aerated,transferred,failed",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r vessel_name:text:r "
    "batch_count:count steeped_grams:grams steeping_cents:cents run_on:date",
    transitions="queued>steeping steeping>aerated aerated>transferred steeping>failed "
    "failed>queued",
)
BARLEY_KILNING_RUN = declare(
    "barley_kilning_run",
    "queued,kilning,cured,cooled,failed",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r kiln_name:text:r "
    "batch_count:count kilned_grams:grams kilning_cents:cents run_on:date",
    transitions="queued>kilning kilning>cured cured>cooled kilning>failed failed>queued",
)
BARLEY_MALT_BAGGING_ORDER = declare(
    "barley_malt_bagging_order",
    "requested,bagging,sealed,despatched,cancelled",
    "barley_malt_shipment:ref:barley_malt_shipment:r code:text:r line_name:text:r "
    "bag_count:count bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions="requested>bagging requested>cancelled bagging>sealed sealed>despatched",
)
