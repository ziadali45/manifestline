"""Catalogue declarations: copper_concentrate_logistics."""

from manifestline.declarations import declare

COPPER_CONCENTRATE_CONSIGNMENT = declare(
    "copper_concentrate_consignment",
    "contracted,stockpiled,shipped,discharged,cancelled",
    "reference:text:r "
    "concentrate_kind:enum:chalcopyrite|bornite|chalcocite|mixed_sulfide:r "
    "destination_kind:enum:smelter|blending_terminal|trader_warehouse|refinery:r "
    "hold_count:count freight_cents:cents ship_on:date",
    transitions="contracted>stockpiled contracted>cancelled stockpiled>shipped shipped>discharged",
)
COPPER_CONCENTRATE_STOCKPILE_LOT = declare(
    "copper_concentrate_stockpile_lot",
    "received,blended,stockpiled,loaded,rejected",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "terminal_name:text:r pile_count:count lot_weight_grams:grams lot_cents:cents "
    "received_on:date",
    transitions="received>blended received>rejected blended>stockpiled stockpiled>loaded",
)
COPPER_CONCENTRATE_ASSAY_CERTIFICATE = declare(
    "copper_concentrate_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "copper_grade_bp:bp moisture_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
COPPER_CONCENTRATE_MOISTURE_TEST = declare(
    "copper_concentrate_moisture_test",
    "sampled,tested,within_limit,over_limit,retested",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "moisture_bp:bp tml_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>within_limit tested>over_limit over_limit>retested "
    "retested>within_limit retested>over_limit",
)
COPPER_CONCENTRATE_BLENDING_RUN = declare(
    "copper_concentrate_blending_run",
    "planned,blending,homogenised,loaded,failed",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "feed_grams:grams blended_grams:grams blending_cents:cents run_on:date",
    transitions="planned>blending blending>homogenised homogenised>loaded blending>failed "
    "failed>planned",
)
COPPER_CONCENTRATE_IMSBC_DECLARATION = declare(
    "copper_concentrate_imsbc_declaration",
    "drafted,declared,verified,rejected",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "cargo_group:enum:group_a|group_b|group_a_and_b:r document_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
COPPER_CONCENTRATE_WAREHOUSE_RECEIPT = declare(
    "copper_concentrate_warehouse_receipt",
    "expected,received,stored,released,contaminated",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "warehouse_name:text:r bay_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
COPPER_CONCENTRATE_SMELTER_DELIVERY = declare(
    "copper_concentrate_smelter_delivery",
    "scheduled,loaded,despatched,delivered,cancelled",
    "copper_concentrate_consignment:ref:copper_concentrate_consignment:r code:text:r "
    "smelter_name:text:r wagon_count:count delivery_grams:grams delivery_cents:cents "
    "delivered_on:date",
    transitions="scheduled>loaded scheduled>cancelled loaded>despatched despatched>delivered",
)
