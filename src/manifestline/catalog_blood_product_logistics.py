"""Catalogue declarations: blood_product_logistics."""

from manifestline.declarations import declare

BLOOD_PRODUCT_CONSIGNMENT = declare(
    "blood_product_consignment",
    "booked,packed,shipped,delivered,cancelled",
    "reference:text:r "
    "component_kind:enum:red_cells|plasma|platelets|whole_blood|cryoprecipitate:r "
    "pack_kind:enum:validated_shipper|gel_pack_box|dry_ice_shipper|blood_transport_bag:r "
    "cooler_count:count freight_cents:cents ship_on:date",
    transitions="booked>packed booked>cancelled packed>shipped shipped>delivered",
)
BLOOD_PRODUCT_DONATION_LOT = declare(
    "blood_product_donation_lot",
    "received,screened,cleared,rejected",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "centre_name:text:r cooler_count:count unit_grams:grams "
    "collection_cents:cents collected_on:date",
    transitions="received>screened received>rejected screened>cleared cleared>rejected",
)
BLOOD_PRODUCT_SCREENING_RUN = declare(
    "blood_product_screening_run",
    "queued,testing,reported,failed",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "panel_kind:enum:infectious_disease|blood_group|antibody|haemoglobin:r "
    "analyser_count:count sample_grams:grams screening_cents:cents "
    "screened_on:date",
    transitions="queued>testing testing>reported testing>failed failed>queued",
)
BLOOD_PRODUCT_COMPATIBILITY_ASSAY = declare(
    "blood_product_compatibility_assay",
    "sampled,crossmatched,passed,failed,retested",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "match_bp:bp antibody_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions="sampled>crossmatched crossmatched>passed crossmatched>failed "
    "failed>retested retested>passed retested>failed",
)
BLOOD_PRODUCT_COMPONENT_PROCESSING_RUN = declare(
    "blood_product_component_processing_run",
    "queued,separating,irradiating,freezing,failed",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "process_kind:enum:centrifugation|leucodepletion|irradiation|pathogen_reduction:r "
    "centrifuge_count:count processed_grams:grams processing_cents:cents "
    "processed_on:date",
    transitions="queued>separating separating>irradiating irradiating>freezing "
    "separating>failed failed>queued",
)
BLOOD_PRODUCT_TRANSFUSION_CERTIFICATE = declare(
    "blood_product_transfusion_certificate",
    "drafted,declared,verified,rejected",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "certificate_kind:enum:donor_screening|traceability|import_permit|cold_chain:r "
    "centre_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BLOOD_PRODUCT_BLOOD_BANK_RECEIPT = declare(
    "blood_product_blood_bank_receipt",
    "expected,received,stored,released,quarantined",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "bank_name:text:r cooler_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released "
    "received>quarantined quarantined>stored",
)
BLOOD_PRODUCT_COOLER_PACKING_ORDER = declare(
    "blood_product_cooler_packing_order",
    "requested,conditioned,filled,sealed,despatched,cancelled",
    "blood_product_consignment:ref:blood_product_consignment:r code:text:r "
    "cooler_count:count packed_grams:grams packing_cents:cents "
    "ordered_on:date",
    transitions="requested>conditioned requested>cancelled conditioned>filled "
    "filled>sealed sealed>despatched",
)
