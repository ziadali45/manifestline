"""Catalogue declarations: wool_trade_logistics."""

from manifestline.declarations import declare

WOOL_CONSIGNMENT = declare(
    "wool_consignment",
    "contracted,baled,shipped,delivered,cancelled",
    "reference:text:r wool_kind:enum:merino|crossbred|mohair|alpaca|cashmere:r "
    "micron_class:enum:ultrafine|superfine|fine|medium|strong:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>baled contracted>cancelled baled>shipped shipped>delivered",
)
WOOL_BALE_LOT = declare(
    "wool_bale_lot",
    "classed,pressed,baled,shipped,rejected",
    "wool_consignment:ref:wool_consignment:r code:text:r brand_name:text:r bale_count:count "
    "lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="classed>pressed classed>rejected pressed>baled baled>shipped baled>rejected",
)
WOOL_CORE_TEST_CERTIFICATE = declare(
    "wool_core_test_certificate",
    "cored,tested,passed,failed,retested",
    "wool_consignment:ref:wool_consignment:r code:text:r yield_bp:bp vegetable_matter_bp:bp "
    "sample_count:count test_cents:cents tested_on:date",
    transitions="cored>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
WOOL_AUCTION_LOT = declare(
    "wool_auction_lot",
    "offered,bid,sold,passed_in,settled",
    "wool_consignment:ref:wool_consignment:r code:text:r sale_centre:text:r bale_count:count "
    "lot_weight_grams:grams hammer_cents:cents auctioned_on:date",
    transitions="offered>bid offered>passed_in bid>sold sold>settled",
)
WOOL_SCOURING_RUN = declare(
    "wool_scouring_run",
    "queued,scouring,dried,baled,failed",
    "wool_consignment:ref:wool_consignment:r code:text:r scour_name:text:r "
    "greasy_grams:grams clean_grams:grams scouring_cents:cents run_on:date",
    transitions="queued>scouring scouring>dried dried>baled scouring>failed failed>queued",
)
WOOL_MULESING_DECLARATION = declare(
    "wool_mulesing_declaration",
    "drafted,declared,verified,rejected",
    "wool_consignment:ref:wool_consignment:r code:text:r "
    "status_kind:enum:non_mulesed|ceased_mulesing|pain_relief:r farm_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
WOOL_WAREHOUSE_RECEIPT = declare(
    "wool_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "wool_consignment:ref:wool_consignment:r code:text:r warehouse_name:text:r "
    "bale_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
WOOL_DUMPING_ORDER = declare(
    "wool_dumping_order",
    "requested,dumped,banded,despatched,cancelled",
    "wool_consignment:ref:wool_consignment:r code:text:r bale_count:count "
    "dumped_weight_grams:grams dumping_cents:cents ordered_on:date",
    transitions="requested>dumped requested>cancelled dumped>banded banded>despatched",
)
ENTITIES = (
    WOOL_CONSIGNMENT,
    WOOL_BALE_LOT,
    WOOL_CORE_TEST_CERTIFICATE,
    WOOL_AUCTION_LOT,
    WOOL_SCOURING_RUN,
    WOOL_MULESING_DECLARATION,
    WOOL_WAREHOUSE_RECEIPT,
    WOOL_DUMPING_ORDER,
)
