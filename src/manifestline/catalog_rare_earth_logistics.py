"""Catalogue declarations: rare_earth_logistics."""

from manifestline.declarations import declare

RARE_EARTH_CONSIGNMENT = declare(
    "rare_earth_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r oxide_kind:enum:neodymium|praseodymium|dysprosium|terbium|mixed:r "
    "separation_stage:enum:concentrate|mixed_carbonate|separated_oxide|metal:r "
    "drum_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
RARE_EARTH_OXIDE_LOT = declare(
    "rare_earth_oxide_lot",
    "drummed,sealed,loaded,shipped,rejected",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r refinery_name:text:r "
    "drum_count:count lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="drummed>sealed drummed>rejected sealed>loaded loaded>shipped loaded>rejected",
)
RARE_EARTH_PURITY_ASSAY = declare(
    "rare_earth_purity_assay",
    "sampled,assayed,passed,failed,retested",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r purity_bp:bp "
    "impurity_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>retested retested>passed "
    "retested>failed",
)
RARE_EARTH_SEPARATION_RUN = declare(
    "rare_earth_separation_run",
    "queued,separating,calcined,drummed,failed",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r plant_name:text:r "
    "feed_grams:grams oxide_grams:grams separation_cents:cents run_on:date",
    transitions="queued>separating separating>calcined calcined>drummed separating>failed "
    "failed>queued",
)
RARE_EARTH_EXPORT_QUOTA_DECLARATION = declare(
    "rare_earth_export_quota_declaration",
    "drafted,declared,verified,rejected",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r "
    "quota_kind:enum:domestic|export|strategic_reserve|defence:r licence_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
RARE_EARTH_BONDED_WAREHOUSE_RECEIPT = declare(
    "rare_earth_bonded_warehouse_receipt",
    "expected,received,stored,released,quarantined",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r warehouse_name:text:r "
    "drum_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>quarantined "
    "quarantined>stored",
)
RARE_EARTH_MAGNET_ALLOY_BATCH = declare(
    "rare_earth_magnet_alloy_batch",
    "cast,milled,sintered,finished,scrapped",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r "
    "alloy_kind:enum:ndfeb|smco|alnico:r coating_kind:enum:nickel|epoxy|zinc|uncoated:r "
    "batch_count:count alloy_grams:grams alloy_cents:cents cast_on:date",
    transitions="cast>milled milled>sintered sintered>finished milled>scrapped scrapped>cast",
)
RARE_EARTH_BULK_BAG_ORDER = declare(
    "rare_earth_bulk_bag_order",
    "requested,bagged,banded,despatched,cancelled",
    "rare_earth_consignment:ref:rare_earth_consignment:r code:text:r bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions="requested>bagged requested>cancelled bagged>banded banded>despatched",
)
