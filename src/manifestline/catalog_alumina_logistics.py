"""Catalogue declarations: alumina_logistics."""

from manifestline.declarations import declare

ALUMINA_CONSIGNMENT = declare(
    "alumina_consignment",
    "contracted,bagged,shipped,delivered,cancelled",
    "reference:text:r "
    "grade_kind:enum:smelter_grade|calcined|hydrated|tabular:r "
    "pack_kind:enum:bulk_silo|big_bag|paper_bag|pneumatic_tanker:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>bagged contracted>cancelled bagged>shipped shipped>delivered",
)
ALUMINA_REFINERY_LOT = declare(
    "alumina_refinery_lot",
    "received,graded,accepted,rejected",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "refinery_name:text:r bag_count:count alumina_grams:grams "
    "lot_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted graded>rejected",
)
ALUMINA_CALCINATION_RUN = declare(
    "alumina_calcination_run",
    "queued,heating,calcined,cooled,failed",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "kiln_name:text:r kiln_count:count calcined_grams:grams "
    "calcination_cents:cents calcined_on:date",
    transitions="queued>heating heating>calcined calcined>cooled heating>failed failed>queued",
)
ALUMINA_PURITY_ASSAY = declare(
    "alumina_purity_assay",
    "sampled,assayed,passed,failed,retested",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "alumina_purity_bp:bp soda_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions=(
        "sampled>assayed assayed>passed assayed>failed failed>retested "
        "retested>passed retested>failed"
    ),
)
ALUMINA_MILLING_RUN = declare(
    "alumina_milling_run",
    "planned,milling,classified,bagged,failed",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "mill_kind:enum:ball_mill|roller_mill|jet_mill|hammer_mill:r "
    "mill_count:count milled_grams:grams milling_cents:cents milled_on:date",
    transitions="planned>milling milling>classified classified>bagged milling>failed "
    "failed>planned",
)
ALUMINA_QUALITY_CERTIFICATE = declare(
    "alumina_quality_certificate",
    "drafted,declared,verified,rejected",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "certificate_kind:enum:purity|particle_size|moisture|origin:r "
    "silo_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
ALUMINA_SILO_RECEIPT = declare(
    "alumina_silo_receipt",
    "expected,received,stored,released,moisture_damaged",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "silo_name:text:r bag_count:count stored_alumina_grams:grams "
    "storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released "
        "received>moisture_damaged moisture_damaged>stored"
    ),
)
ALUMINA_BAGGING_ORDER = declare(
    "alumina_bagging_order",
    "requested,filled,sealed,palletised,despatched,cancelled",
    "alumina_consignment:ref:alumina_consignment:r code:text:r "
    "bag_count:count packed_alumina_grams:grams bagging_cents:cents "
    "ordered_on:date",
    transitions=(
        "requested>filled requested>cancelled filled>sealed sealed>palletised palletised>despatched"
    ),
)
