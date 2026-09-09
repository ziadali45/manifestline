"""Catalogue declarations: wind_turbine_component_logistics."""

from manifestline.declarations import declare

TURBINE_COMPONENT_CONSIGNMENT = declare(
    "turbine_component_consignment",
    "contracted,marshalled,shipped,delivered,cancelled",
    "reference:text:r component_kind:enum:blade|nacelle|tower_section|hub|gearbox:r "
    "transport_kind:enum:blade_trailer|spmt|deck_barge|rail_wagon:r "
    "piece_count:count freight_cents:cents ship_on:date",
    transitions="contracted>marshalled contracted>cancelled marshalled>shipped shipped>delivered",
)
TURBINE_COMPONENT_FACTORY_LOT = declare(
    "turbine_component_factory_lot",
    "received,inspected,accepted,rejected",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "plant_name:text:r piece_count:count component_grams:grams "
    "component_cents:cents received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
TURBINE_COMPONENT_COATING_RUN = declare(
    "turbine_component_coating_run",
    "queued,coating,cured,completed,failed",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "coating_kind:enum:marine_epoxy|polyurethane|zinc_primer|gelcoat:r "
    "panel_count:count coated_grams:grams coating_cents:cents coated_on:date",
    transitions="queued>coating coating>cured cured>completed coating>failed failed>queued",
)
TURBINE_COMPONENT_LOAD_TEST = declare(
    "turbine_component_load_test",
    "sampled,loading,passed,failed,retested",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "strain_bp:bp deflection_bp:bp sample_count:count testing_cents:cents "
    "tested_on:date",
    transitions="sampled>loading loading>passed loading>failed "
    "failed>retested retested>passed retested>failed",
)
TURBINE_COMPONENT_ROUTE_PERMIT = declare(
    "turbine_component_route_permit",
    "drafted,declared,verified,rejected",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "permit_kind:enum:oversize|bridge|night_move|escort:r crossing_count:count "
    "permit_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
TURBINE_COMPONENT_PORT_RECEIPT = declare(
    "turbine_component_port_receipt",
    "expected,received,stored,released,damaged",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "port_name:text:r piece_count:count stored_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
TURBINE_COMPONENT_SECURING_ORDER = declare(
    "turbine_component_securing_order",
    "requested,cradled,lashed,despatched,cancelled",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "piece_count:count secured_grams:grams securing_cents:cents ordered_on:date",
    transitions="requested>cradled requested>cancelled cradled>lashed lashed>despatched",
)
TURBINE_COMPONENT_CRANE_BOOKING = declare(
    "turbine_component_crane_booking",
    "booked,rigged,lifted,aborted",
    "turbine_component_consignment:ref:turbine_component_consignment:r code:text:r "
    "crane_kind:enum:crawler|mobile|floating|gantry:r lift_count:count "
    "wind_limit_bp:bp crane_cents:cents booked_on:date",
    transitions="booked>rigged rigged>lifted rigged>aborted aborted>booked",
)
