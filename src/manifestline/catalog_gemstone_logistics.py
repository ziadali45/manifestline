"""Catalogue declarations: gemstone_logistics."""

from manifestline.declarations import declare

GEMSTONE_CONSIGNMENT = declare(
    "gemstone_consignment",
    "contracted,sorted,shipped,delivered,cancelled",
    "reference:text:r stone_kind:enum:diamond|ruby|sapphire|emerald|opal:r "
    "pack_kind:enum:sealed_parcel|gem_box|tamper_envelope|display_case:r "
    "parcel_count:count freight_cents:cents ship_on:date",
    transitions="contracted>sorted contracted>cancelled sorted>shipped shipped>delivered",
)
GEMSTONE_MINE_LOT = declare(
    "gemstone_mine_lot",
    "received,sorted,accepted,rejected",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "mine_name:text:r parcel_count:count rough_grams:grams "
    "sorting_cents:cents received_on:date",
    transitions="received>sorted received>rejected sorted>accepted accepted>rejected",
)
GEMSTONE_CUTTING_RUN = declare(
    "gemstone_cutting_run",
    "queued,cleaving,faceting,polishing,failed",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "workshop_name:text:r wheel_count:count polished_grams:grams yield_bp:bp "
    "cutting_cents:cents cut_on:date",
    transitions="queued>cleaving cleaving>faceting faceting>polishing "
    "cleaving>failed failed>queued",
)
GEMSTONE_GRADING_ASSAY = declare(
    "gemstone_grading_assay",
    "sampled,examined,passed,failed,retested",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "clarity_bp:bp colour_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions="sampled>examined examined>passed examined>failed "
    "failed>retested retested>passed retested>failed",
)
GEMSTONE_PARCEL_SORTING_RUN = declare(
    "gemstone_parcel_sorting_run",
    "queued,sorting,weighing,sealing,failed",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "sort_kind:enum:size|colour|clarity|carat_band:r tray_count:count "
    "sorted_grams:grams sorting_cents:cents sorted_on:date",
    transitions="queued>sorting sorting>weighing weighing>sealing sorting>failed failed>queued",
)
GEMSTONE_EXPORT_CERTIFICATE = declare(
    "gemstone_export_certificate",
    "drafted,declared,verified,rejected",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "certificate_kind:enum:kimberley|origin|valuation|import_permit:r "
    "mine_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
GEMSTONE_GEM_VAULT_RECEIPT = declare(
    "gemstone_gem_vault_receipt",
    "expected,received,stored,released,damaged",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "vault_name:text:r parcel_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
GEMSTONE_PARCEL_PACKING_ORDER = declare(
    "gemstone_parcel_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "gemstone_consignment:ref:gemstone_consignment:r code:text:r "
    "parcel_count:count packed_grams:grams packing_cents:cents "
    "ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
