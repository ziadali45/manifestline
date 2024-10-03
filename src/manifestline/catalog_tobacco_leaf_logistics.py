"""Catalogue declarations: tobacco_leaf_logistics."""

from manifestline.declarations import declare

TOBACCO_LEAF_CONSIGNMENT = declare(
    "tobacco_leaf_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r leaf_kind:enum:flue_cured|burley|oriental|dark_air_cured|cigar_leaf:r "
    "pack_form:enum:case|bale|hogshead:r case_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
TOBACCO_LEAF_CASE_PACK = declare(
    "tobacco_leaf_case_pack",
    "graded,pressed,cased,shipped,rejected",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r grade_name:text:r "
    "case_count:count pack_weight_grams:grams packing_cents:cents packed_on:date",
    transitions="graded>pressed graded>rejected pressed>cased cased>shipped cased>rejected",
)
TOBACCO_LEAF_MOISTURE_TEST = declare(
    "tobacco_leaf_moisture_test",
    "sampled,measured,passed,failed,redried",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r moisture_bp:bp "
    "sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>measured measured>passed measured>failed failed>redried redried>measured",
)
TOBACCO_LEAF_REDRYING_RUN = declare(
    "tobacco_leaf_redrying_run",
    "queued,redrying,conditioned,released,failed",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r plant_name:text:r "
    "throughput_grams:grams run_hours:count redrying_cents:cents run_on:date",
    transitions="queued>redrying redrying>conditioned conditioned>released redrying>failed "
    "failed>queued",
)
TOBACCO_LEAF_AUCTION_LOT = declare(
    "tobacco_leaf_auction_lot",
    "offered,bid,sold,withdrawn,settled",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r "
    "auction_floor:text:r bale_count:count lot_weight_grams:grams hammer_cents:cents "
    "auctioned_on:date",
    transitions="offered>bid offered>withdrawn bid>sold sold>settled",
)
TOBACCO_LEAF_FUMIGATION_TREATMENT = declare(
    "tobacco_leaf_fumigation_treatment",
    "scheduled,sealed,treated,aerated,failed",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r "
    "fumigant:enum:phosphine|sulfuryl_fluoride|carbon_dioxide:r exposure_hours:count "
    "treatment_cents:cents treated_on:date",
    transitions="scheduled>sealed sealed>treated treated>aerated treated>failed failed>scheduled",
)
TOBACCO_LEAF_BONDED_WAREHOUSE_RECEIPT = declare(
    "tobacco_leaf_bonded_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r "
    "warehouse_name:text:r case_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
TOBACCO_LEAF_EXCISE_MOVEMENT = declare(
    "tobacco_leaf_excise_movement",
    "declared,despatched,in_transit,received,discharged",
    "tobacco_leaf_consignment:ref:tobacco_leaf_consignment:r code:text:r "
    "guarantee_cents:cents duty_bp:bp movement_cents:cents declared_on:date",
    transitions="declared>despatched despatched>in_transit in_transit>received received>discharged",
)
ENTITIES = (
    TOBACCO_LEAF_CONSIGNMENT,
    TOBACCO_LEAF_CASE_PACK,
    TOBACCO_LEAF_MOISTURE_TEST,
    TOBACCO_LEAF_REDRYING_RUN,
    TOBACCO_LEAF_AUCTION_LOT,
    TOBACCO_LEAF_FUMIGATION_TREATMENT,
    TOBACCO_LEAF_BONDED_WAREHOUSE_RECEIPT,
    TOBACCO_LEAF_EXCISE_MOVEMENT,
)
