"""Catalogue declarations: wheat_export_logistics."""

from manifestline.declarations import declare

WHEAT_EXPORT_SHIPMENT = declare(
    "wheat_export_shipment",
    "nominated,received,loaded,delivered,cancelled",
    "reference:text:r "
    "wheat_kind:enum:hard_red_winter|soft_red_winter|hard_red_spring|durum|white:r "
    "grade_class:enum:grade_one|grade_two|grade_three|feed_grade:r wagon_count:count "
    "freight_cents:cents ship_on:date",
    transitions="nominated>received nominated>cancelled received>loaded loaded>delivered",
)
WHEAT_ELEVATOR_LOT = declare(
    "wheat_elevator_lot",
    "received,cleaned,stored,shipped,rejected",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r elevator_name:text:r "
    "wagon_count:count lot_weight_grams:grams handling_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>stored stored>shipped cleaned>rejected",
)
WHEAT_QUALITY_CERTIFICATE = declare(
    "wheat_quality_certificate",
    "sampled,tested,passed,failed,retested",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r protein_bp:bp "
    "moisture_bp:bp dockage_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
WHEAT_SILO_RECEIPT = declare(
    "wheat_silo_receipt",
    "expected,received,stored,released,infested",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r silo_name:text:r "
    "wagon_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>infested "
    "infested>stored",
)
WHEAT_PHYTOSANITARY_CERTIFICATE = declare(
    "wheat_phytosanitary_certificate",
    "drafted,inspected,certified,rejected",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r "
    "treatment_kind:enum:fumigated|heat_treated|untreated|irradiated:r hold_count:count "
    "certificate_cents:cents issued_on:date",
    transitions="drafted>inspected inspected>certified inspected>rejected",
)
WHEAT_FUMIGATION_TREATMENT = declare(
    "wheat_fumigation_treatment",
    "scheduled,fumigating,aerated,cleared,failed",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r "
    "fumigant_kind:enum:phosphine|methyl_bromide|sulfuryl_fluoride:r silo_count:count "
    "treatment_cents:cents treated_on:date",
    transitions="scheduled>fumigating fumigating>aerated aerated>cleared fumigating>failed "
    "failed>scheduled",
)
WHEAT_BARGE_LOADING_ORDER = declare(
    "wheat_barge_loading_order",
    "requested,loading,trimmed,completed,cancelled",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r loader_name:text:r "
    "hold_count:count loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>loading requested>cancelled loading>trimmed trimmed>completed",
)
WHEAT_EXPORT_LICENCE_DECLARATION = declare(
    "wheat_export_licence_declaration",
    "drafted,submitted,approved,rejected,expired",
    "wheat_export_shipment:ref:wheat_export_shipment:r code:text:r "
    "quota_kind:enum:tariff_rate|open_general|bilateral|food_aid:r wagon_count:count "
    "licence_cents:cents declared_on:date",
    transitions="drafted>submitted submitted>approved submitted>rejected approved>expired",
)
