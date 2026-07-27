"""Catalogue declarations: watch_jewellery_logistics."""

from manifestline.declarations import declare

WATCH_JEWELLERY_CONSIGNMENT = declare(
    "watch_jewellery_consignment",
    "contracted,inspected,shipped,delivered,cancelled",
    "reference:text:r "
    "piece_kind:enum:wristwatch|necklace|bracelet|earrings|brooch:r "
    "pack_kind:enum:presentation_box|sealed_pouch|display_tray|vault_case:r "
    "box_count:count freight_cents:cents ship_on:date",
    transitions="contracted>inspected contracted>cancelled inspected>shipped shipped>delivered",
)
WATCH_JEWELLERY_ATELIER_LOT = declare(
    "watch_jewellery_atelier_lot",
    "received,inspected,accepted,rejected",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r atelier_name:text:r box_count:count piece_grams:grams "
    "inspection_cents:cents received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
WATCH_JEWELLERY_MOVEMENT_SERVICE_RUN = declare(
    "watch_jewellery_movement_service_run",
    "queued,servicing,regulating,testing,failed",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r bench_name:text:r watchmaker_count:count "
    "movement_grams:grams accuracy_bp:bp servicing_cents:cents "
    "serviced_on:date",
    transitions="queued>servicing servicing>regulating regulating>testing "
    "servicing>failed failed>queued",
)
WATCH_JEWELLERY_AUTHENTICITY_ASSAY = declare(
    "watch_jewellery_authenticity_assay",
    "sampled,examined,passed,failed,retested",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r authenticity_bp:bp hallmark_bp:bp sample_count:count "
    "assay_cents:cents assayed_on:date",
    transitions="sampled>examined examined>passed examined>failed "
    "failed>retested retested>passed retested>failed",
)
WATCH_JEWELLERY_SETTING_RUN = declare(
    "watch_jewellery_setting_run",
    "queued,setting,polishing,finishing,failed",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r setting_kind:enum:prong|bezel|pave|channel:r "
    "bench_count:count set_grams:grams setting_cents:cents set_on:date",
    transitions="queued>setting setting>polishing polishing>finishing setting>failed failed>queued",
)
WATCH_JEWELLERY_VALUATION_CERTIFICATE = declare(
    "watch_jewellery_valuation_certificate",
    "drafted,declared,verified,rejected",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r "
    "certificate_kind:enum:valuation|authenticity|insurance|import_permit:r "
    "atelier_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
WATCH_JEWELLERY_BOUTIQUE_RECEIPT = declare(
    "watch_jewellery_boutique_receipt",
    "expected,received,stored,released,damaged",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r boutique_name:text:r box_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
WATCH_JEWELLERY_BOX_PACKING_ORDER = declare(
    "watch_jewellery_box_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "watch_jewellery_consignment:ref:watch_jewellery_consignment:r "
    "code:text:r box_count:count packed_grams:grams packing_cents:cents "
    "ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
