"""Catalogue declarations: plastic_resin_logistics."""

from manifestline.declarations import declare

RESIN_CONSIGNMENT = declare(
    "resin_consignment",
    "booked,packed,in_transit,delivered,returned,cancelled",
    "reference:text:r polymer_kind:enum:polyethylene|polypropylene|pvc|pet|polystyrene:r "
    "form:enum:pellets|powder|flakes|regrind:r load_grams:grams freight_cents:cents "
    "ship_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>delivered "
    "delivered>returned",
)
RESIN_SILO_STORAGE = declare(
    "resin_silo_storage",
    "reserved,filling,stored,discharging,emptied",
    "resin_consignment:ref:resin_consignment:r code:text:r silo_name:text:r "
    "stored_grams:grams contamination_bp:bp storage_cents:cents stored_on:date",
    transitions="reserved>filling filling>stored stored>discharging discharging>emptied",
)
RESIN_MELT_FLOW_TEST = declare(
    "resin_melt_flow_test",
    "sampled,tested,certified,rejected",
    "resin_consignment:ref:resin_consignment:r code:text:r "
    "method:enum:melt_index|capillary|rheometer:r viscosity_bp:bp sample_count:count "
    "test_cents:cents tested_on:date",
    transitions="sampled>tested tested>certified tested>rejected",
)
RESIN_BAGGING_RUN = declare(
    "resin_bagging_run",
    "planned,running,paused,completed",
    "resin_consignment:ref:resin_consignment:r code:text:r bag_count:count "
    "bag_weight_grams:grams film_thickness_mm:mm bagging_cents:cents bagged_on:date",
    transitions="planned>running running>paused paused>running running>completed",
)
RESIN_CONTAMINATION_CHECK = declare(
    "resin_contamination_check",
    "scheduled,inspected,passed,failed,quarantined",
    "resin_consignment:ref:resin_consignment:r code:text:r inspector_name:text:r "
    "foreign_particle_count:count contamination_bp:bp check_cents:cents checked_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>quarantined "
    "quarantined>inspected",
)
RESIN_RECYCLED_CONTENT_CLAIM = declare(
    "resin_recycled_content_claim",
    "drafted,evidenced,verified,rejected",
    "resin_consignment:ref:resin_consignment:r code:text:r "
    "claim_kind:enum:post_consumer|post_industrial|mass_balance:r recycled_bp:bp "
    "evidence_count:count claim_cents:cents claimed_on:date",
    transitions="drafted>evidenced evidenced>verified evidenced>rejected",
)
RESIN_TANKER_WASH = declare(
    "resin_tanker_wash",
    "booked,washing,inspected,certified,failed",
    "resin_consignment:ref:resin_consignment:r code:text:r tanker_tag:text:r "
    "wash_water_grams:grams residue_bp:bp food_grade:bool wash_cents:cents washed_on:date",
    transitions="booked>washing washing>inspected inspected>certified inspected>failed "
    "failed>washing",
)
RESIN_CONVERTER_DELIVERY = declare(
    "resin_converter_delivery",
    "planned,routed,delivered,accepted,invoiced",
    "resin_consignment:ref:resin_consignment:r code:text:r converter_name:text:r "
    "delivered_grams:grams pallet_count:count delivery_cents:cents delivered_on:date",
    transitions="planned>routed routed>delivered delivered>accepted accepted>invoiced",
)
ENTITIES = (
    RESIN_CONSIGNMENT,
    RESIN_SILO_STORAGE,
    RESIN_MELT_FLOW_TEST,
    RESIN_BAGGING_RUN,
    RESIN_CONTAMINATION_CHECK,
    RESIN_RECYCLED_CONTENT_CLAIM,
    RESIN_TANKER_WASH,
    RESIN_CONVERTER_DELIVERY,
)
