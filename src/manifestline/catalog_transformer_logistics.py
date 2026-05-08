"""Catalogue declarations: transformer_logistics."""

from manifestline.declarations import declare

POWER_TRANSFORMER_CONSIGNMENT = declare(
    "power_transformer_consignment",
    "booked,preserved,shipped,delivered,cancelled",
    "reference:text:r "
    "transformer_kind:enum:step_up|step_down|distribution|rectifier|autotransformer:r "
    "move_kind:enum:rail_wagon|spmt|barge|road_trailer:r unit_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>preserved booked>cancelled preserved>shipped shipped>delivered",
)
POWER_TRANSFORMER_FACTORY_LOT = declare(
    "power_transformer_factory_lot",
    "received,inspected,accepted,rejected",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "factory_name:text:r unit_count:count unit_grams:grams unit_cents:cents "
    "received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
POWER_TRANSFORMER_OIL_FILL_RUN = declare(
    "power_transformer_oil_fill_run",
    "queued,drying,filling,settled,failed",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "oil_kind:enum:mineral|natural_ester|synthetic_ester|silicone:r "
    "tank_count:count oil_grams:grams filling_cents:cents filled_on:date",
    transitions="queued>drying drying>filling filling>settled filling>failed failed>queued",
)
POWER_TRANSFORMER_DIELECTRIC_TEST = declare(
    "power_transformer_dielectric_test",
    "sampled,energised,passed,failed,retested",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "withstand_bp:bp partial_discharge_bp:bp sample_count:count testing_cents:cents "
    "tested_on:date",
    transitions="sampled>energised energised>passed energised>failed "
    "failed>retested retested>passed retested>failed",
)
POWER_TRANSFORMER_ROUTE_SURVEY = declare(
    "power_transformer_route_survey",
    "drafted,surveyed,cleared,rejected",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "survey_kind:enum:bridge|overhead|turning|ground_bearing:r crossing_count:count "
    "survey_cents:cents surveyed_on:date",
    transitions="drafted>surveyed surveyed>cleared surveyed>rejected",
)
POWER_TRANSFORMER_SUBSTATION_RECEIPT = declare(
    "power_transformer_substation_receipt",
    "expected,received,stored,released,damaged",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "substation_name:text:r unit_count:count stored_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
POWER_TRANSFORMER_BRACING_ORDER = declare(
    "power_transformer_bracing_order",
    "requested,braced,sheeted,despatched,cancelled",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "unit_count:count braced_grams:grams bracing_cents:cents ordered_on:date",
    transitions="requested>braced requested>cancelled braced>sheeted sheeted>despatched",
)
POWER_TRANSFORMER_BUSHING_KIT = declare(
    "power_transformer_bushing_kit",
    "picked,checked,sealed,damaged",
    "power_transformer_consignment:ref:power_transformer_consignment:r code:text:r "
    "bushing_kind:enum:porcelain|composite|oil_filled|dry_type:r crate_count:count "
    "kit_grams:grams kit_cents:cents picked_on:date",
    transitions="picked>checked checked>sealed checked>damaged damaged>picked",
)
