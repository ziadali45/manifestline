"""Catalogue declarations: berry_export_logistics."""

from manifestline.declarations import declare

BERRY_CONSIGNMENT = declare(
    "berry_consignment",
    "contracted,chilled,shipped,delivered,cancelled",
    "reference:text:r "
    "berry_kind:enum:strawberry|blueberry|raspberry|blackberry|blackcurrant:r "
    "pack_kind:enum:clamshell|punnet|tray_pack|carton:r punnet_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>chilled contracted>cancelled chilled>shipped shipped>delivered",
)
BERRY_FIELD_LOT = declare(
    "berry_field_lot",
    "received,graded,accepted,rejected",
    "berry_consignment:ref:berry_consignment:r code:text:r field_name:text:r "
    "punnet_count:count berry_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
BERRY_SORTING_BATCH = declare(
    "berry_sorting_batch",
    "received,sorted,inspected,clustered,failed",
    "berry_consignment:ref:berry_consignment:r code:text:r belt_name:text:r "
    "belt_count:count sorted_grams:grams sorting_cents:cents sorted_on:date",
    transitions="received>sorted received>failed sorted>inspected inspected>clustered "
    "sorted>failed",
)
BERRY_FIRMNESS_ASSAY = declare(
    "berry_firmness_assay",
    "sampled,pressed,passed,failed,retested",
    "berry_consignment:ref:berry_consignment:r code:text:r firmness_bp:bp mould_bp:bp "
    "sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>pressed pressed>passed pressed>failed failed>retested "
    "retested>passed retested>failed",
)
BERRY_PRECOOLING_RUN = declare(
    "berry_precooling_run",
    "queued,precooling,held,packed,failed",
    "berry_consignment:ref:berry_consignment:r code:text:r "
    "cooling_kind:enum:forced_air|vacuum|hydro|room:r tunnel_count:count "
    "precooled_grams:grams precooling_cents:cents precooled_on:date",
    transitions="queued>precooling precooling>held held>packed precooling>failed failed>queued",
)
BERRY_EXPORT_CERTIFICATE = declare(
    "berry_export_certificate",
    "drafted,declared,verified,rejected",
    "berry_consignment:ref:berry_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|pesticide_residue|organic:r "
    "field_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BERRY_COLD_STORE_RECEIPT = declare(
    "berry_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "berry_consignment:ref:berry_consignment:r code:text:r store_name:text:r "
    "punnet_count:count chilled_berry_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
BERRY_PUNNET_PACKING_ORDER = declare(
    "berry_punnet_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "berry_consignment:ref:berry_consignment:r code:text:r punnet_count:count "
    "packed_berry_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
