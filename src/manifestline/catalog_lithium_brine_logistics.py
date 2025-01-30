"""Catalogue declarations: lithium_brine_logistics."""

from manifestline.declarations import declare

LITHIUM_BRINE_CONSIGNMENT = declare(
    "lithium_brine_consignment",
    "nominated,pumped,shipped,delivered,cancelled",
    "reference:text:r brine_kind:enum:salar|geothermal|oilfield|clay:r "
    "product_form:enum:carbonate|hydroxide|chloride|concentrate:r tanker_count:count "
    "freight_cents:cents ship_on:date",
    transitions="nominated>pumped nominated>cancelled pumped>shipped shipped>delivered",
)
LITHIUM_CARBONATE_LOT = declare(
    "lithium_carbonate_lot",
    "bagged,palletised,loaded,shipped,rejected",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r plant_name:text:r "
    "bag_count:count lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="bagged>palletised bagged>rejected palletised>loaded loaded>shipped "
    "loaded>rejected",
)
LITHIUM_BRINE_ASSAY_CERTIFICATE = declare(
    "lithium_brine_assay_certificate",
    "sampled,assayed,passed,failed,retested",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r lithium_grade_bp:bp "
    "impurity_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>retested retested>passed "
    "retested>failed",
)
LITHIUM_EVAPORATION_POND_BATCH = declare(
    "lithium_evaporation_pond_batch",
    "filled,evaporating,concentrated,harvested,diluted",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r "
    "pond_stage:enum:primary|secondary|final:r "
    "evaporation_method:enum:solar|mechanical|membrane:r "
    "brine_source:enum:salar|geothermal|oilfield:r pond_count:count brine_grams:grams "
    "evaporation_cents:cents started_on:date",
    transitions="filled>evaporating evaporating>concentrated concentrated>harvested "
    "evaporating>diluted diluted>evaporating",
)
LITHIUM_HYDROXIDE_CONVERSION_RUN = declare(
    "lithium_hydroxide_conversion_run",
    "queued,converting,crystallised,bagged,failed",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r "
    "converter_name:text:r feed_grams:grams output_grams:grams conversion_cents:cents "
    "run_on:date",
    transitions="queued>converting converting>crystallised crystallised>bagged "
    "converting>failed failed>queued",
)
LITHIUM_EXPORT_PERMIT_DECLARATION = declare(
    "lithium_export_permit_declaration",
    "drafted,submitted,approved,rejected",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r "
    "permit_kind:enum:export|hazardous|strategic|transit:r shipment_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>submitted submitted>approved submitted>rejected",
)
LITHIUM_BRINE_TANK_RECEIPT = declare(
    "lithium_brine_tank_receipt",
    "expected,received,stored,released,contaminated",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r "
    "terminal_name:text:r tank_count:count stored_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
LITHIUM_ISOTANK_LOADING_ORDER = declare(
    "lithium_isotank_loading_order",
    "requested,filled,sealed,despatched,cancelled",
    "lithium_brine_consignment:ref:lithium_brine_consignment:r code:text:r "
    "container_count:count loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
