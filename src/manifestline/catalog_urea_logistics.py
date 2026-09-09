"""Catalogue declarations: urea_logistics."""

from manifestline.declarations import declare

UREA_CONSIGNMENT = declare(
    "urea_consignment",
    "booked,conditioned,shipped,delivered,cancelled",
    "reference:text:r "
    "grade_kind:enum:prilled|granular|technical|feed_grade:r "
    "pack_kind:enum:bulk|big_bag|woven_bag|palletised:r pallet_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>conditioned booked>cancelled conditioned>shipped shipped>delivered",
)
UREA_PLANT_LOT = declare(
    "urea_plant_lot",
    "received,graded,accepted,rejected",
    "urea_consignment:ref:urea_consignment:r code:text:r plant_name:text:r "
    "pallet_count:count urea_grams:grams lot_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
UREA_GRANULATION_RUN = declare(
    "urea_granulation_run",
    "queued,granulating,screened,cooled,failed",
    "urea_consignment:ref:urea_consignment:r code:text:r "
    "granulator_name:text:r granulator_count:count granulated_grams:grams "
    "granulation_cents:cents granulated_on:date",
    transitions=(
        "queued>granulating granulating>screened screened>cooled granulating>failed failed>queued"
    ),
)
UREA_NITROGEN_ASSAY = declare(
    "urea_nitrogen_assay",
    "sampled,assayed,passed,failed,retested",
    "urea_consignment:ref:urea_consignment:r code:text:r nitrogen_bp:bp "
    "biuret_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions=(
        "sampled>assayed assayed>passed assayed>failed failed>retested "
        "retested>passed retested>failed"
    ),
)
UREA_ANTICAKING_RUN = declare(
    "urea_anticaking_run",
    "planned,coating,cured,bagged,failed",
    "urea_consignment:ref:urea_consignment:r code:text:r "
    "coating_kind:enum:amine|wax|formaldehyde|oil:r coater_count:count "
    "coated_grams:grams coating_cents:cents coated_on:date",
    transitions="planned>coating coating>cured cured>bagged coating>failed failed>planned",
)
UREA_EXPORT_CERTIFICATE = declare(
    "urea_export_certificate",
    "drafted,declared,verified,rejected",
    "urea_consignment:ref:urea_consignment:r code:text:r "
    "certificate_kind:enum:nitrogen_content|biuret|moisture|origin:r "
    "warehouse_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
UREA_WAREHOUSE_RECEIPT = declare(
    "urea_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "urea_consignment:ref:urea_consignment:r code:text:r "
    "warehouse_name:text:r pallet_count:count stored_urea_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
UREA_PALLETISING_ORDER = declare(
    "urea_palletising_order",
    "requested,stacked,wrapped,labelled,despatched,cancelled",
    "urea_consignment:ref:urea_consignment:r code:text:r pallet_count:count "
    "packed_urea_grams:grams palletising_cents:cents ordered_on:date",
    transitions=(
        "requested>stacked requested>cancelled stacked>wrapped wrapped>labelled labelled>despatched"
    ),
)
