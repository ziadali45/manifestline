"""Catalogue declarations: cashew_logistics."""

from manifestline.declarations import declare

CASHEW_CONSIGNMENT = declare(
    "cashew_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r kernel_grade:enum:w240|w320|w450|butts|pieces:r "
    "process_kind:enum:raw|roasted|salted|honey_roasted:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
CASHEW_RAW_NUT_LOT = declare(
    "cashew_raw_nut_lot",
    "received,dried,shelled,peeled,rejected",
    "cashew_consignment:ref:cashew_consignment:r code:text:r supplier_name:text:r "
    "bag_count:count raw_weight_grams:grams lot_cents:cents received_on:date",
    transitions="received>dried received>rejected dried>shelled shelled>peeled peeled>rejected",
)
CASHEW_KERNEL_GRADING = declare(
    "cashew_kernel_grading",
    "sampled,graded,passed,failed,regraded",
    "cashew_consignment:ref:cashew_consignment:r code:text:r "
    "grade_kind:enum:w240|w320|w450|butts|pieces:r outturn_bp:bp defect_bp:bp "
    "sample_count:count grading_cents:cents graded_on:date",
    transitions="sampled>graded graded>passed graded>failed failed>regraded regraded>passed "
    "regraded>failed",
)
CASHEW_FUMIGATION_TREATMENT = declare(
    "cashew_fumigation_treatment",
    "scheduled,treated,aerated,cleared,failed",
    "cashew_consignment:ref:cashew_consignment:r code:text:r "
    "fumigant_kind:enum:phosphine|heat|controlled_atmosphere:r chamber_count:count "
    "treated_grams:grams treatment_cents:cents treated_on:date",
    transitions="scheduled>treated scheduled>failed treated>aerated aerated>cleared treated>failed",
)
CASHEW_VACUUM_PACKING_RUN = declare(
    "cashew_vacuum_packing_run",
    "queued,packing,sealed,cartoned,failed",
    "cashew_consignment:ref:cashew_consignment:r code:text:r "
    "pack_format:enum:vacuum_bag|tin|bulk_carton:r carton_count:count packed_grams:grams "
    "packing_cents:cents packed_on:date",
    transitions="queued>packing packing>sealed sealed>cartoned packing>failed failed>queued",
)
CASHEW_PHYTOSANITARY_CERTIFICATE = declare(
    "cashew_phytosanitary_certificate",
    "drafted,inspected,issued,rejected",
    "cashew_consignment:ref:cashew_consignment:r code:text:r "
    "certificate_kind:enum:phytosanitary|health|origin:r authority_name:text:r lot_count:count "
    "certificate_cents:cents issued_on:date",
    transitions="drafted>inspected inspected>issued inspected>rejected",
)
CASHEW_WAREHOUSE_RECEIPT = declare(
    "cashew_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "cashew_consignment:ref:cashew_consignment:r code:text:r warehouse_name:text:r "
    "carton_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
CASHEW_CONTAINER_LOADING_ORDER = declare(
    "cashew_container_loading_order",
    "requested,stuffed,sealed,despatched,cancelled",
    "cashew_consignment:ref:cashew_consignment:r code:text:r container_count:count "
    "loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>stuffed requested>cancelled stuffed>sealed sealed>despatched",
)
