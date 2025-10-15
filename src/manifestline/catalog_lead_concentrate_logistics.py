"""Catalogue declarations: lead_concentrate_logistics."""

from manifestline.declarations import declare

LEAD_CONCENTRATE_CONSIGNMENT = declare(
    "lead_concentrate_consignment",
    "contracted,sealed,shipped,delivered,cancelled",
    "reference:text:r concentrate_kind:enum:galena|mixed_lead_zinc|silver_bearing|oxide:r "
    "destination_kind:enum:primary_smelter|secondary_smelter|blending_terminal|bonded_warehouse:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>sealed contracted>cancelled sealed>shipped shipped>delivered",
)
LEAD_CONCENTRATE_STOCKPILE_LOT = declare(
    "lead_concentrate_stockpile_lot",
    "received,blended,stockpiled,loaded,rejected",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r "
    "terminal_name:text:r bag_count:count concentrate_grams:grams lot_cents:cents received_on:date",
    transitions="received>blended received>rejected blended>stockpiled stockpiled>loaded",
)
LEAD_CONCENTRATE_DUST_CONTROL_RUN = declare(
    "lead_concentrate_dust_control_run",
    "planned,suppressed,monitored,cleared,failed",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r "
    "suppression_kind:enum:water_mist|foam|enclosed_transfer:r nozzle_count:count "
    "suppressant_grams:grams control_cents:cents run_on:date",
    transitions="planned>suppressed suppressed>monitored monitored>cleared suppressed>failed "
    "failed>planned",
)
LEAD_CONCENTRATE_ASSAY_CERTIFICATE = declare(
    "lead_concentrate_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r lead_grade_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
LEAD_CONCENTRATE_HYGIENE_INSPECTION = declare(
    "lead_concentrate_hygiene_inspection",
    "scheduled,inspected,compliant,non_compliant,reinspected",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r "
    "inspection_kind:enum:dust|blood_lead|housekeeping:r exposure_bp:bp sample_count:count "
    "inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>compliant inspected>non_compliant "
    "non_compliant>reinspected reinspected>compliant reinspected>non_compliant",
)
LEAD_CONCENTRATE_HAZARD_DECLARATION = declare(
    "lead_concentrate_hazard_declaration",
    "drafted,declared,verified,rejected",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r "
    "hazard_class:enum:toxic|environmental_hazard|marine_pollutant:r document_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
LEAD_CONCENTRATE_BONDED_RECEIPT = declare(
    "lead_concentrate_bonded_receipt",
    "expected,received,stored,released,contaminated",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r "
    "warehouse_name:text:r bag_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
LEAD_CONCENTRATE_SEALED_BAGGING_ORDER = declare(
    "lead_concentrate_sealed_bagging_order",
    "requested,filled,sealed,despatched,cancelled",
    "lead_concentrate_consignment:ref:lead_concentrate_consignment:r code:text:r bag_count:count "
    "sealed_grams:grams bagging_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
