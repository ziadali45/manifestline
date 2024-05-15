"""Catalogue declarations: glass_ceramics_logistics."""

from manifestline.declarations import declare

GLASS_CERAMIC_CONSIGNMENT = declare(
    "glass_ceramic_consignment",
    "booked,packed,in_transit,delivered,cancelled",
    "reference:text:r "
    "product_family:enum:float_glass|container_glass|ceramic_tile|sanitaryware|tableware:r "
    "fragility:enum:standard|fragile|oversize_fragile:r crate_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>delivered",
)
GLASS_CERAMIC_CRATE_PACK = declare(
    "glass_ceramic_crate_pack",
    "planned,packed,sealed,shipped,rejected",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r "
    "packing_kind:enum:timber_crate|stillage|pallet_wrap|foam_lined:r crate_count:count "
    "pack_weight_grams:grams packing_cents:cents packed_on:date",
    transitions="planned>packed planned>rejected packed>sealed sealed>shipped",
)
GLASS_CERAMIC_BREAKAGE_INSPECTION = declare(
    "glass_ceramic_breakage_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r pane_count:count "
    "broken_count:count breakage_bp:bp inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
GLASS_CERAMIC_KILN_BATCH = declare(
    "glass_ceramic_kiln_batch",
    "queued,fired,cooled,graded,rejected",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r kiln_name:text:r "
    "tile_count:count batch_weight_grams:grams firing_cents:cents fired_on:date",
    transitions="queued>fired fired>cooled cooled>graded cooled>rejected",
)
GLASS_CERAMIC_GLAZING_RUN = declare(
    "glass_ceramic_glazing_run",
    "scheduled,glazed,fired,inspected,passed,failed",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r glaze_colour:text:r "
    "piece_count:count glaze_grams:grams glazing_cents:cents glazed_on:date",
    transitions="scheduled>glazed glazed>fired fired>inspected inspected>passed inspected>failed",
)
GLASS_CERAMIC_PANE_CUTTING_ORDER = declare(
    "glass_ceramic_pane_cutting_order",
    "queued,cut,edged,packed,cancelled",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r thickness_mm:mm "
    "pane_width_mm:mm pane_count:count cutting_cents:cents cut_on:date",
    transitions="queued>cut queued>cancelled cut>edged edged>packed",
)
GLASS_CERAMIC_SANITARYWARE_TEST = declare(
    "glass_ceramic_sanitaryware_test",
    "sampled,tested,passed,failed,retested",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r "
    "test_kind:enum:flush_volume|load_bearing|glaze_crazing|water_absorption:r "
    "sample_count:count absorption_bp:bp test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>tested",
)
GLASS_CERAMIC_SHOWROOM_DELIVERY = declare(
    "glass_ceramic_showroom_delivery",
    "planned,routed,delivered,signed,cancelled",
    "glass_ceramic_consignment:ref:glass_ceramic_consignment:r code:text:r showroom_name:text:r "
    "piece_count:count delivery_weight_grams:grams white_glove:bool delivery_cents:cents "
    "delivered_on:date",
    transitions="planned>routed planned>cancelled routed>delivered delivered>signed",
)
ENTITIES = (
    GLASS_CERAMIC_CONSIGNMENT,
    GLASS_CERAMIC_CRATE_PACK,
    GLASS_CERAMIC_BREAKAGE_INSPECTION,
    GLASS_CERAMIC_KILN_BATCH,
    GLASS_CERAMIC_GLAZING_RUN,
    GLASS_CERAMIC_PANE_CUTTING_ORDER,
    GLASS_CERAMIC_SANITARYWARE_TEST,
    GLASS_CERAMIC_SHOWROOM_DELIVERY,
)
