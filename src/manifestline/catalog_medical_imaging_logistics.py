"""Catalogue declarations: medical_imaging_logistics."""

from manifestline.declarations import declare

MEDICAL_IMAGING_CONSIGNMENT = declare(
    "medical_imaging_consignment",
    "booked,shielded,shipped,delivered,cancelled",
    "reference:text:r modality_kind:enum:mri|ct|pet_ct|mammography|angiography:r "
    "pack_kind:enum:crated|air_ride|temperature_controlled|shock_mounted:r "
    "scanner_count:count freight_cents:cents ship_on:date",
    transitions="booked>shielded booked>cancelled shielded>shipped shipped>delivered",
)
MEDICAL_IMAGING_FACTORY_LOT = declare(
    "medical_imaging_factory_lot",
    "received,inspected,accepted,rejected",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "factory_name:text:r scanner_count:count scanner_grams:grams "
    "scanner_cents:cents received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
MEDICAL_IMAGING_MAGNET_COOLDOWN_RUN = declare(
    "medical_imaging_magnet_cooldown_run",
    "queued,cooling,stable,completed,failed",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "coolant_kind:enum:helium|nitrogen|closed_cycle|dry_magnet:r magnet_count:count "
    "coolant_grams:grams cooldown_cents:cents cooled_on:date",
    transitions="queued>cooling cooling>stable stable>completed cooling>failed failed>queued",
)
MEDICAL_IMAGING_PHANTOM_TEST = declare(
    "medical_imaging_phantom_test",
    "sampled,scanning,passed,failed,retested",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "uniformity_bp:bp artefact_bp:bp sample_count:count testing_cents:cents "
    "tested_on:date",
    transitions="sampled>scanning scanning>passed scanning>failed "
    "failed>retested retested>passed retested>failed",
)
MEDICAL_IMAGING_RADIATION_LICENCE = declare(
    "medical_imaging_radiation_licence",
    "drafted,declared,verified,rejected",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "licence_kind:enum:import|installation|radiation_source|site_acceptance:r "
    "site_count:count licence_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
MEDICAL_IMAGING_HOSPITAL_RECEIPT = declare(
    "medical_imaging_hospital_receipt",
    "expected,received,stored,released,damaged",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "hospital_name:text:r scanner_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
MEDICAL_IMAGING_CRATING_ORDER = declare(
    "medical_imaging_crating_order",
    "requested,braced,crated,despatched,cancelled",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "scanner_count:count crated_grams:grams crating_cents:cents ordered_on:date",
    transitions="requested>braced requested>cancelled braced>crated crated>despatched",
)
MEDICAL_IMAGING_SHIELDING_KIT = declare(
    "medical_imaging_shielding_kit",
    "picked,checked,sealed,damaged",
    "medical_imaging_consignment:ref:medical_imaging_consignment:r code:text:r "
    "shielding_kind:enum:lead_panel|rf_cage|ferrous_plate|acoustic:r "
    "panel_count:count kit_grams:grams kit_cents:cents picked_on:date",
    transitions="picked>checked checked>sealed checked>damaged damaged>picked",
)
