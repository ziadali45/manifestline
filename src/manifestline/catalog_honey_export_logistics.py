"""Catalogue declarations: honey_export_logistics."""

from manifestline.declarations import declare

HONEY_CONSIGNMENT = declare(
    "honey_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r honey_kind:enum:acacia|wildflower|manuka|orange_blossom|buckwheat:r "
    "format_kind:enum:bulk_drum|retail_jar|comb:r drum_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
HONEY_HARVEST_LOT = declare(
    "honey_harvest_lot",
    "collected,extracted,strained,settled,rejected",
    "honey_consignment:ref:honey_consignment:r code:text:r apiary_name:text:r frame_count:count "
    "harvest_grams:grams lot_cents:cents collected_on:date",
    transitions="collected>extracted collected>rejected extracted>strained strained>settled "
    "settled>rejected",
)
HONEY_MOISTURE_ASSAY = declare(
    "honey_moisture_assay",
    "sampled,tested,passed,failed,retested",
    "honey_consignment:ref:honey_consignment:r code:text:r moisture_bp:bp heat_damage_bp:bp "
    "sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
HONEY_DRUM_FILLING_RUN = declare(
    "honey_drum_filling_run",
    "queued,filling,sealed,labelled,failed",
    "honey_consignment:ref:honey_consignment:r code:text:r "
    "drum_kind:enum:steel_drum|food_grade_pail|ibc_tote:r drum_count:count filled_grams:grams "
    "filling_cents:cents filled_on:date",
    transitions="queued>filling filling>sealed sealed>labelled filling>failed failed>queued",
)
HONEY_AUTHENTICITY_CERTIFICATE = declare(
    "honey_authenticity_certificate",
    "drafted,submitted,verified,rejected",
    "honey_consignment:ref:honey_consignment:r code:text:r "
    "test_kind:enum:pollen_analysis|isotope|nmr_profile:r apiary_count:count "
    "certificate_cents:cents certified_on:date",
    transitions="drafted>submitted submitted>verified submitted>rejected",
)
HONEY_WAREHOUSE_RECEIPT = declare(
    "honey_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "honey_consignment:ref:honey_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
HONEY_DECANTING_ORDER = declare(
    "honey_decanting_order",
    "requested,warmed,decanted,despatched,cancelled",
    "honey_consignment:ref:honey_consignment:r code:text:r vessel_count:count "
    "decanted_grams:grams decanting_cents:cents ordered_on:date",
    transitions="requested>warmed requested>cancelled warmed>decanted decanted>despatched",
)
HONEY_JAR_PACKING_LOT = declare(
    "honey_jar_packing_lot",
    "assembled,filled,sealed,shipped,rejected",
    "honey_consignment:ref:honey_consignment:r code:text:r "
    "jar_format:enum:hex_jar|round_jar|squeeze_bottle:r jar_count:count packed_grams:grams "
    "packing_cents:cents packed_on:date",
    transitions="assembled>filled assembled>rejected filled>sealed sealed>shipped filled>rejected",
)
