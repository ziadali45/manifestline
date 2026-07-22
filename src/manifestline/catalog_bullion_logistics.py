"""Catalogue declarations: bullion_logistics."""

from manifestline.declarations import declare

BULLION_CONSIGNMENT = declare(
    "bullion_consignment",
    "contracted,assayed,shipped,delivered,cancelled",
    "reference:text:r "
    "metal_kind:enum:gold|silver|platinum|palladium|rhodium:r "
    "pack_kind:enum:sealed_crate|bar_tray|vault_case|tamper_bag:r "
    "crate_count:count freight_cents:cents ship_on:date",
    transitions="contracted>assayed contracted>cancelled assayed>shipped shipped>delivered",
)
BULLION_REFINERY_LOT = declare(
    "bullion_refinery_lot",
    "received,weighed,accepted,rejected",
    "bullion_consignment:ref:bullion_consignment:r code:text:r "
    "refinery_name:text:r crate_count:count bar_grams:grams "
    "refining_cents:cents received_on:date",
    transitions="received>weighed received>rejected weighed>accepted accepted>rejected",
)
BULLION_MELTING_RUN = declare(
    "bullion_melting_run",
    "charged,molten,cast,cooled,failed",
    "bullion_consignment:ref:bullion_consignment:r code:text:r "
    "furnace_name:text:r crucible_count:count cast_grams:grams loss_bp:bp "
    "melting_cents:cents cast_on:date",
    transitions="charged>molten molten>cast cast>cooled molten>failed failed>charged",
)
BULLION_FINENESS_ASSAY = declare(
    "bullion_fineness_assay",
    "sampled,drilled,passed,failed,retested",
    "bullion_consignment:ref:bullion_consignment:r code:text:r fineness_bp:bp "
    "impurity_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>drilled drilled>passed drilled>failed failed>retested "
    "retested>passed retested>failed",
)
BULLION_BAR_STAMPING_RUN = declare(
    "bullion_bar_stamping_run",
    "queued,stamping,serialising,polishing,failed",
    "bullion_consignment:ref:bullion_consignment:r code:text:r "
    "stamp_kind:enum:refiner_mark|serial_number|weight_mark|hallmark:r "
    "press_count:count stamped_grams:grams stamping_cents:cents "
    "stamped_on:date",
    transitions="queued>stamping stamping>serialising serialising>polishing "
    "stamping>failed failed>queued",
)
BULLION_VAULT_CERTIFICATE = declare(
    "bullion_vault_certificate",
    "drafted,declared,verified,rejected",
    "bullion_consignment:ref:bullion_consignment:r code:text:r "
    "certificate_kind:enum:assay|origin|insurance|import_permit:r "
    "vault_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BULLION_VAULT_RECEIPT = declare(
    "bullion_vault_receipt",
    "expected,received,stored,released,damaged",
    "bullion_consignment:ref:bullion_consignment:r code:text:r "
    "vault_name:text:r crate_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
BULLION_CRATE_PACKING_ORDER = declare(
    "bullion_crate_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "bullion_consignment:ref:bullion_consignment:r code:text:r "
    "crate_count:count packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
