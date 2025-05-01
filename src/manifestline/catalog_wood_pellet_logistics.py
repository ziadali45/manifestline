"""Catalogue declarations: wood_pellet_logistics."""

from manifestline.declarations import declare

WOOD_PELLET_SHIPMENT = declare(
    "wood_pellet_shipment",
    "contracted,bagged,loaded,delivered,cancelled",
    "reference:text:r pellet_kind:enum:industrial|residential|torrefied|white|bark:r "
    "certification_class:enum:enplus_a1|enplus_a2|enplus_b|industrial_grade:r bag_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>bagged contracted>cancelled bagged>loaded loaded>delivered",
)
WOOD_PELLET_PRODUCTION_LOT = declare(
    "wood_pellet_production_lot",
    "pressed,cooled,screened,bagged,rejected",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r mill_name:text:r "
    "bag_count:count lot_weight_grams:grams production_cents:cents produced_on:date",
    transitions="pressed>cooled pressed>rejected cooled>screened screened>bagged screened>rejected",
)
WOOD_PELLET_QUALITY_CERTIFICATE = declare(
    "wood_pellet_quality_certificate",
    "sampled,tested,passed,failed,retested",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r moisture_bp:bp ash_bp:bp "
    "fines_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
WOOD_PELLET_SILO_RECEIPT = declare(
    "wood_pellet_silo_receipt",
    "expected,received,stored,released,bridged",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r silo_name:text:r "
    "bag_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released stored>bridged bridged>stored",
)
WOOD_PELLET_SUSTAINABILITY_DECLARATION = declare(
    "wood_pellet_sustainability_declaration",
    "drafted,declared,verified,rejected",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r "
    "scheme_kind:enum:fsc|pefc|sbp|residue_only:r "
    "feedstock_kind:enum:sawdust|roundwood|residues|recycled:r supplier_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
WOOD_PELLET_BAGGING_RUN = declare(
    "wood_pellet_bagging_run",
    "queued,bagging,sealed,palletised,failed",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r line_name:text:r "
    "bag_count:count bagged_grams:grams bagging_cents:cents run_on:date",
    transitions="queued>bagging bagging>sealed sealed>palletised bagging>failed failed>queued",
)
WOOD_PELLET_DUST_CONTROL_INSPECTION = declare(
    "wood_pellet_dust_control_inspection",
    "scheduled,inspected,passed,failed,remediated",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r area_name:text:r dust_bp:bp "
    "zone_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>remediated "
    "remediated>inspected",
)
WOOD_PELLET_VESSEL_LOADING_ORDER = declare(
    "wood_pellet_vessel_loading_order",
    "requested,loading,trimmed,completed,cancelled",
    "wood_pellet_shipment:ref:wood_pellet_shipment:r code:text:r loader_name:text:r "
    "hold_count:count loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>loading requested>cancelled loading>trimmed trimmed>completed",
)
