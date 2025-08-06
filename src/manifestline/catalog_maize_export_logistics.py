"""Catalogue declarations: maize_export_logistics."""

from manifestline.declarations import declare

MAIZE_EXPORT_SHIPMENT = declare(
    "maize_export_shipment",
    "contracted,loaded,shipped,delivered,cancelled",
    "reference:text:r maize_kind:enum:yellow|white|waxy|high_oil:r "
    "grade_class:enum:grade_one|grade_two|grade_three|feed:r wagon_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>loaded contracted>cancelled loaded>shipped shipped>delivered",
)
MAIZE_ELEVATOR_LOT = declare(
    "maize_elevator_lot",
    "received,cleaned,dried,loaded,rejected",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r "
    "elevator_name:text:r wagon_count:count elevator_grams:grams lot_cents:cents "
    "received_on:date",
    transitions="received>cleaned received>rejected cleaned>dried dried>loaded loaded>rejected",
)
MAIZE_DRYING_BATCH = declare(
    "maize_drying_batch",
    "queued,drying,cooled,binned,failed",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r "
    "dryer_name:text:r batch_count:count dried_grams:grams drying_cents:cents "
    "dried_on:date",
    transitions="queued>drying queued>failed drying>cooled cooled>binned drying>failed",
)
MAIZE_QUALITY_ASSAY = declare(
    "maize_quality_assay",
    "sampled,tested,passed,failed,retested",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r moisture_bp:bp "
    "damaged_kernel_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
MAIZE_MILLING_RUN = declare(
    "maize_milling_run",
    "queued,milling,inspected,bagged,failed",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r "
    "grind_kind:enum:grits|meal|flour|starch:r mill_count:count milled_grams:grams "
    "milling_cents:cents milled_on:date",
    transitions="queued>milling milling>inspected inspected>bagged milling>failed failed>queued",
)
MAIZE_EXPORT_DECLARATION = declare(
    "maize_export_declaration",
    "drafted,declared,verified,rejected",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r "
    "declaration_kind:enum:origin|phytosanitary|non_gmo|grade:r farm_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
MAIZE_SILO_RECEIPT = declare(
    "maize_silo_receipt",
    "expected,received,stored,released,damaged",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r silo_name:text:r "
    "wagon_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
MAIZE_LOADING_ORDER = declare(
    "maize_loading_order",
    "requested,staged,loaded,despatched,cancelled",
    "maize_export_shipment:ref:maize_export_shipment:r code:text:r "
    "wagon_count:count loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>staged requested>cancelled staged>loaded loaded>despatched",
)
