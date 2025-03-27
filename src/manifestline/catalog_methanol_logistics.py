"""Catalogue declarations: methanol_logistics."""

from manifestline.declarations import declare

METHANOL_CONSIGNMENT = declare(
    "methanol_consignment",
    "contracted,loaded,shipped,discharged,cancelled",
    "reference:text:r grade_kind:enum:aa_grade|fuel_grade|crude|bio_methanol:r "
    "carriage_kind:enum:chemical_tanker|iso_tank|rail_tank_car|barge:r tank_count:count "
    "freight_cents:cents load_on:date",
    transitions="contracted>loaded contracted>cancelled loaded>shipped shipped>discharged",
)
METHANOL_SHORE_TANK_LOT = declare(
    "methanol_shore_tank_lot",
    "nominated,received,stored,loaded,rejected",
    "methanol_consignment:ref:methanol_consignment:r code:text:r terminal_name:text:r "
    "tank_count:count lot_weight_grams:grams lot_cents:cents received_on:date",
    transitions="nominated>received nominated>rejected received>stored stored>loaded "
    "received>rejected",
)
METHANOL_PURITY_ASSAY = declare(
    "methanol_purity_assay",
    "sampled,analysed,passed,failed,retested",
    "methanol_consignment:ref:methanol_consignment:r code:text:r purity_bp:bp "
    "water_content_bp:bp sample_count:count assay_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
METHANOL_TANK_CLEANING_CERTIFICATE = declare(
    "methanol_tank_cleaning_certificate",
    "booked,cleaning,inspected,certified,failed",
    "methanol_consignment:ref:methanol_consignment:r code:text:r "
    "cleaning_kind:enum:water_wash|methanol_rinse|steam_clean|nitrogen_purge:r "
    "previous_cargo:text:r tank_count:count cleaning_cents:cents cleaned_on:date",
    transitions="booked>cleaning cleaning>inspected inspected>certified inspected>failed "
    "failed>booked",
)
METHANOL_VAPOUR_RECOVERY_RECORD = declare(
    "methanol_vapour_recovery_record",
    "planned,connected,recovering,completed,aborted",
    "methanol_consignment:ref:methanol_consignment:r code:text:r "
    "recovery_method:enum:vapour_return_line|shore_recovery_unit|flare|thermal_oxidiser:r "
    "recovered_grams:grams recovery_bp:bp recovery_cents:cents recovered_on:date",
    transitions="planned>connected planned>aborted connected>recovering recovering>completed "
    "recovering>aborted",
)
METHANOL_DANGEROUS_GOODS_DECLARATION = declare(
    "methanol_dangerous_goods_declaration",
    "drafted,declared,verified,rejected",
    "methanol_consignment:ref:methanol_consignment:r code:text:r "
    "hazard_class:enum:flammable_liquid|toxic_liquid|flammable_toxic:r un_code:text:r "
    "package_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
METHANOL_TANK_FARM_RECEIPT = declare(
    "methanol_tank_farm_receipt",
    "expected,received,stored,released,contaminated",
    "methanol_consignment:ref:methanol_consignment:r code:text:r tank_farm_name:text:r "
    "tank_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
METHANOL_BUNKERING_DELIVERY = declare(
    "methanol_bunkering_delivery",
    "nominated,stemmed,delivered,completed,cancelled",
    "methanol_consignment:ref:methanol_consignment:r code:text:r vessel_name:text:r "
    "hose_count:count delivery_grams:grams bunkering_cents:cents delivered_on:date",
    transitions="nominated>stemmed nominated>cancelled stemmed>delivered delivered>completed",
)
