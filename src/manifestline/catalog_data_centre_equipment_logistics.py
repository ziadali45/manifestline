"""Catalogue declarations: data_centre_equipment_logistics."""

from manifestline.declarations import declare

DATA_CENTRE_CONSIGNMENT = declare(
    "data_centre_consignment",
    "contracted,integrated,shipped,delivered,cancelled",
    "reference:text:r "
    "equipment_kind:enum:server_rack|ups|cooling_unit|generator|switchgear:r "
    "pack_kind:enum:crated|racked|palletised|shock_mounted:r rack_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>integrated contracted>cancelled integrated>shipped shipped>delivered",
)
DATA_CENTRE_FACTORY_LOT = declare(
    "data_centre_factory_lot",
    "received,inspected,accepted,rejected",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r "
    "factory_name:text:r rack_count:count equipment_grams:grams "
    "equipment_cents:cents received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
DATA_CENTRE_RACK_INTEGRATION_RUN = declare(
    "data_centre_rack_integration_run",
    "queued,racking,cabling,completed,failed",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r "
    "integration_kind:enum:compute|storage|network|power:r node_count:count "
    "integrated_grams:grams integration_cents:cents integrated_on:date",
    transitions="queued>racking racking>cabling cabling>completed racking>failed failed>queued",
)
DATA_CENTRE_BURN_IN_TEST = declare(
    "data_centre_burn_in_test",
    "sampled,running,passed,failed,retested",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r load_bp:bp "
    "error_bp:bp sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>running running>passed running>failed "
    "failed>retested retested>passed retested>failed",
)
DATA_CENTRE_SITE_ACCESS_PERMIT = declare(
    "data_centre_site_access_permit",
    "drafted,declared,verified,rejected",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r "
    "permit_kind:enum:loading_dock|lift_booking|security_clearance|power_shutdown:r "
    "visit_count:count permit_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
DATA_CENTRE_WHITE_SPACE_RECEIPT = declare(
    "data_centre_white_space_receipt",
    "expected,received,stored,released,damaged",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r "
    "hall_name:text:r rack_count:count stored_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
DATA_CENTRE_SHOCK_PACKING_ORDER = declare(
    "data_centre_shock_packing_order",
    "requested,foamed,crated,despatched,cancelled",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r "
    "rack_count:count packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>foamed requested>cancelled foamed>crated crated>despatched",
)
DATA_CENTRE_BATTERY_STRING = declare(
    "data_centre_battery_string",
    "picked,charged,checked,condemned",
    "data_centre_consignment:ref:data_centre_consignment:r code:text:r "
    "battery_kind:enum:lithium_ion|lead_acid|nickel_zinc|flow:r module_count:count "
    "battery_grams:grams battery_cents:cents charged_on:date",
    transitions="picked>charged charged>checked checked>condemned condemned>picked",
)
