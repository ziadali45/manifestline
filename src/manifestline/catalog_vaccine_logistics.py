"""Catalogue declarations: vaccine_logistics."""

from manifestline.declarations import declare

VACCINE_CONSIGNMENT = declare(
    "vaccine_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r "
    "vaccine_kind:enum:mrna|viral_vector|inactivated|live_attenuated|subunit:r "
    "pack_kind:enum:vial_tray|dry_ice_shipper|ultracold_box|gel_pack_carton:r "
    "shipper_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
VACCINE_BATCH_LOT = declare(
    "vaccine_batch_lot",
    "received,quarantined,released,rejected",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r "
    "facility_name:text:r shipper_count:count vial_grams:grams "
    "batch_cents:cents received_on:date",
    transitions="received>quarantined received>rejected quarantined>released released>rejected",
)
VACCINE_COLD_CHAIN_RUN = declare(
    "vaccine_cold_chain_run",
    "started,stabilised,monitored,completed,failed",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r "
    "lane_name:text:r logger_count:count coolant_grams:grams excursion_bp:bp "
    "monitoring_cents:cents started_on:date",
    transitions="started>stabilised started>failed stabilised>monitored "
    "monitored>completed monitored>failed failed>started",
)
VACCINE_POTENCY_ASSAY = declare(
    "vaccine_potency_assay",
    "sampled,incubated,passed,failed,retested",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r potency_bp:bp "
    "purity_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>incubated incubated>passed incubated>failed "
    "failed>retested retested>passed retested>failed",
)
VACCINE_FILL_FINISH_RUN = declare(
    "vaccine_fill_finish_run",
    "queued,filling,capping,labelling,failed",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r "
    "fill_kind:enum:vial|syringe|ampoule|cartridge:r line_count:count "
    "filled_grams:grams filling_cents:cents filled_on:date",
    transitions="queued>filling filling>capping capping>labelling filling>failed failed>queued",
)
VACCINE_EXPORT_CERTIFICATE = declare(
    "vaccine_export_certificate",
    "drafted,declared,verified,rejected",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r "
    "certificate_kind:enum:batch_release|cold_chain|origin|import_permit:r "
    "site_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
VACCINE_DEPOT_RECEIPT = declare(
    "vaccine_depot_receipt",
    "expected,received,stored,released,damaged",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r "
    "depot_name:text:r shipper_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
VACCINE_SHIPPER_PACKING_ORDER = declare(
    "vaccine_shipper_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "vaccine_consignment:ref:vaccine_consignment:r code:text:r "
    "shipper_count:count packed_grams:grams packing_cents:cents "
    "ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
