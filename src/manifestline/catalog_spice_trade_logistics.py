"""Catalogue declarations: spice_trade_logistics."""

from manifestline.declarations import declare

SPICE_CONSIGNMENT = declare(
    "spice_consignment",
    "booked,packed,in_transit,delivered,cancelled",
    "reference:text:r spice_kind:enum:black_pepper|cardamom|turmeric|cumin|chilli|vanilla:r "
    "pack_form:enum:jute_bag|vacuum_pack|carton|drum:r bag_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>delivered",
)
SPICE_BAG_LOT = declare(
    "spice_bag_lot",
    "cleaned,graded,bagged,shipped,rejected",
    "spice_consignment:ref:spice_consignment:r code:text:r grade_name:text:r bag_count:count "
    "lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="cleaned>graded cleaned>rejected graded>bagged bagged>shipped bagged>rejected",
)
SPICE_STEAM_STERILISATION_RUN = declare(
    "spice_steam_sterilisation_run",
    "queued,sterilising,cooled,passed,failed",
    "spice_consignment:ref:spice_consignment:r code:text:r plant_name:text:r "
    "batch_grams:grams run_hours:count sterilisation_cents:cents run_on:date",
    transitions="queued>sterilising sterilising>cooled cooled>passed cooled>failed failed>queued",
)
SPICE_RESIDUE_TEST = declare(
    "spice_residue_test",
    "sampled,analysed,passed,failed,retested",
    "spice_consignment:ref:spice_consignment:r code:text:r analyte_count:count "
    "detection_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
SPICE_GRINDING_BATCH = declare(
    "spice_grinding_batch",
    "planned,grinding,sieved,packed,failed",
    "spice_consignment:ref:spice_consignment:r code:text:r mesh_size_mm:mm batch_grams:grams "
    "volatile_oil_bp:bp grinding_cents:cents ground_on:date",
    transitions="planned>grinding grinding>sieved sieved>packed grinding>failed failed>planned",
)
SPICE_AUCTION_LOT = declare(
    "spice_auction_lot",
    "offered,bid,sold,withdrawn,settled",
    "spice_consignment:ref:spice_consignment:r code:text:r auction_centre:text:r "
    "bag_count:count lot_weight_grams:grams hammer_cents:cents auctioned_on:date",
    transitions="offered>bid offered>withdrawn bid>sold sold>settled",
)
SPICE_WAREHOUSE_RECEIPT = declare(
    "spice_warehouse_receipt",
    "expected,received,stored,released,infested",
    "spice_consignment:ref:spice_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>infested "
    "infested>stored",
)
SPICE_ORIGIN_CERTIFICATE = declare(
    "spice_origin_certificate",
    "applied,verified,issued,rejected",
    "spice_consignment:ref:spice_consignment:r code:text:r origin_region:text:r "
    "farm_count:count certificate_cents:cents issued_on:date",
    transitions="applied>verified verified>issued verified>rejected",
)
ENTITIES = (
    SPICE_CONSIGNMENT,
    SPICE_BAG_LOT,
    SPICE_STEAM_STERILISATION_RUN,
    SPICE_RESIDUE_TEST,
    SPICE_GRINDING_BATCH,
    SPICE_AUCTION_LOT,
    SPICE_WAREHOUSE_RECEIPT,
    SPICE_ORIGIN_CERTIFICATE,
)
