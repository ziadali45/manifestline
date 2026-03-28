"""Catalogue declarations: avocado_export_logistics."""

from manifestline.declarations import declare

AVOCADO_CONSIGNMENT = declare(
    "avocado_consignment",
    "contracted,graded,shipped,delivered,cancelled",
    "reference:text:r variety_kind:enum:hass|fuerte|bacon|reed|zutano:r "
    "pack_kind:enum:carton|tray_pack|crate|bag_liner:r tray_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>graded contracted>cancelled graded>shipped shipped>delivered",
)
AVOCADO_ORCHARD_LOT = declare(
    "avocado_orchard_lot",
    "received,graded,accepted,rejected",
    "avocado_consignment:ref:avocado_consignment:r code:text:r orchard_name:text:r "
    "tray_count:count fruit_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
AVOCADO_BRUSHING_BATCH = declare(
    "avocado_brushing_batch",
    "received,brushed,sorted,sized,failed",
    "avocado_consignment:ref:avocado_consignment:r code:text:r brush_name:text:r "
    "brush_count:count sized_grams:grams brushing_cents:cents brushed_on:date",
    transitions="received>brushed received>failed brushed>sorted sorted>sized brushed>failed",
)
AVOCADO_DRY_MATTER_ASSAY = declare(
    "avocado_dry_matter_assay",
    "sampled,sliced,passed,failed,retested",
    "avocado_consignment:ref:avocado_consignment:r code:text:r dry_matter_bp:bp oil_bp:bp "
    "sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>sliced sliced>passed sliced>failed failed>retested "
    "retested>passed retested>failed",
)
AVOCADO_RIPENING_RUN = declare(
    "avocado_ripening_run",
    "queued,conditioning,vented,cooled,failed",
    "avocado_consignment:ref:avocado_consignment:r code:text:r "
    "conditioning_kind:enum:ethylene|controlled_atmosphere|ambient|cold_shock:r "
    "room_count:count conditioned_grams:grams conditioning_cents:cents "
    "conditioned_on:date",
    transitions="queued>conditioning conditioning>vented vented>cooled failed>queued "
    "conditioning>failed",
)
AVOCADO_EXPORT_CERTIFICATE = declare(
    "avocado_export_certificate",
    "drafted,declared,verified,rejected",
    "avocado_consignment:ref:avocado_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|pesticide_residue|organic:r "
    "orchard_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
AVOCADO_COLD_STORE_RECEIPT = declare(
    "avocado_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "avocado_consignment:ref:avocado_consignment:r code:text:r store_name:text:r "
    "tray_count:count chilled_fruit_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
AVOCADO_TRAY_PACKING_ORDER = declare(
    "avocado_tray_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "avocado_consignment:ref:avocado_consignment:r code:text:r tray_count:count "
    "packed_fruit_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
