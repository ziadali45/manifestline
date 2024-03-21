"""Catalogue declarations: floriculture_logistics."""

from manifestline.declarations import declare

FLORICULTURE_CONSIGNMENT = declare(
    "floriculture_consignment",
    "booked,cooled,in_transit,delivered,cancelled",
    "reference:text:r flower_kind:enum:rose|tulip|lily|orchid|chrysanthemum:r "
    "channel:enum:auction|wholesale|retail|event:r stem_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>cooled booked>cancelled cooled>in_transit in_transit>delivered",
)
FLORICULTURE_QUALITY_GRADE = declare(
    "floriculture_quality_grade",
    "sampled,graded,passed,failed,regraded",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "grade:enum:premium|standard|export|seconds:r bunch_count:count defect_bp:bp "
    "grading_cents:cents graded_on:date",
    transitions="sampled>graded graded>passed graded>failed failed>regraded regraded>passed",
)
FLORICULTURE_COLD_ROOM = declare(
    "floriculture_cold_room",
    "planned,precooled,stored,dispatched,quarantined",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "room_name:text:r crate_count:count humidity_bp:bp storage_cents:cents "
    "stored_on:date",
    transitions="planned>precooled precooled>stored stored>dispatched stored>quarantined "
    "quarantined>stored",
)
FLORICULTURE_BUNCHING_RUN = declare(
    "floriculture_bunching_run",
    "queued,bunched,sleeved,boxed,dispatched",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "stems_per_bunch:count run_bunch_count:count sleeve_count:count "
    "bunching_cents:cents bunched_on:date",
    transitions="queued>bunched bunched>sleeved sleeved>boxed boxed>dispatched",
)
FLORICULTURE_AUCTION_LOT = declare(
    "floriculture_auction_lot",
    "listed,bid,sold,unsold,collected",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "auction_name:text:r lot_count:count reserve_cents:cents commission_bp:bp "
    "auction_fee_cents:cents listed_on:date",
    transitions="listed>bid bid>sold bid>unsold sold>collected",
)
FLORICULTURE_VASE_LIFE_TEST = declare(
    "floriculture_vase_life_test",
    "prepared,conditioned,observed,passed,failed",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "sample_count:count vase_days:count wilting_bp:bp test_cents:cents "
    "observed_on:date",
    transitions="prepared>conditioned conditioned>observed observed>passed observed>failed",
)
FLORICULTURE_DELIVERY_ROUND = declare(
    "floriculture_delivery_round",
    "planned,routed,delivered,signed,failed",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "florist_name:text:r drop_count:count bucket_count:count delivery_cents:cents "
    "delivered_on:date",
    transitions="planned>routed routed>delivered delivered>signed routed>failed",
)
FLORICULTURE_PHYTOSANITARY_CERTIFICATE = declare(
    "floriculture_phytosanitary_certificate",
    "applied,inspected,issued,rejected",
    "floriculture_consignment:ref:floriculture_consignment:r code:text:r "
    "pest_kind:enum:thrips|aphid|whitefly|none_found:r sample_count:count "
    "infestation_bp:bp certificate_cents:cents applied_on:date",
    transitions="applied>inspected inspected>issued inspected>rejected",
)
ENTITIES = (
    FLORICULTURE_CONSIGNMENT,
    FLORICULTURE_QUALITY_GRADE,
    FLORICULTURE_COLD_ROOM,
    FLORICULTURE_BUNCHING_RUN,
    FLORICULTURE_AUCTION_LOT,
    FLORICULTURE_VASE_LIFE_TEST,
    FLORICULTURE_DELIVERY_ROUND,
    FLORICULTURE_PHYTOSANITARY_CERTIFICATE,
)
