"""Catalogue declarations: clinical_trial_logistics."""

from manifestline.declarations import declare

CLINICAL_TRIAL_SHIPMENT = declare(
    "clinical_trial_shipment",
    "booked,packed,in_transit,delivered,cancelled",
    "reference:text:r "
    "material_kind:enum:investigational_product|placebo|lab_kit|comparator|ancillary_supplies:r "
    "temperature_band:enum:ambient|refrigerated|frozen|ultra_low:r shipper_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>delivered",
)
CLINICAL_TRIAL_KIT_PACK = declare(
    "clinical_trial_kit_pack",
    "picked,labelled,packed,despatched,rejected",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r kit_count:count "
    "pack_weight_grams:grams blinded:bool packing_cents:cents packed_on:date",
    transitions="picked>labelled picked>rejected labelled>packed packed>despatched packed>rejected",
)
CLINICAL_TRIAL_TEMPERATURE_EXCURSION = declare(
    "clinical_trial_temperature_excursion",
    "detected,assessed,passed,failed,quarantined",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r peak_temp_c:count "
    "excursion_hours:count affected_kits:count assessment_cents:cents detected_on:date",
    transitions="detected>assessed assessed>passed assessed>failed failed>quarantined",
)
CLINICAL_TRIAL_DEPOT_RECEIPT = declare(
    "clinical_trial_depot_receipt",
    "expected,received,stored,released,damaged",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r depot_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
CLINICAL_TRIAL_SITE_DELIVERY = declare(
    "clinical_trial_site_delivery",
    "scheduled,despatched,delivered,acknowledged,refused",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r site_name:text:r "
    "kit_count:count delivery_cents:cents delivered_on:date",
    transitions="scheduled>despatched despatched>delivered delivered>acknowledged "
    "delivered>refused refused>scheduled",
)
CLINICAL_TRIAL_RETURN_SHIPMENT = declare(
    "clinical_trial_return_shipment",
    "authorised,collected,in_transit,received,destroyed",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r "
    "return_kind:enum:unused_product|used_kits|samples|equipment:r shipper_count:count "
    "return_cents:cents collected_on:date",
    transitions="authorised>collected collected>in_transit in_transit>received received>destroyed",
)
CLINICAL_TRIAL_IMPORT_LICENCE = declare(
    "clinical_trial_import_licence",
    "applied,reviewed,issued,rejected",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r "
    "destination_country:text:r licence_cents:cents issued_on:date",
    transitions="applied>reviewed reviewed>issued reviewed>rejected",
)
CLINICAL_TRIAL_CHAIN_OF_CUSTODY = declare(
    "clinical_trial_chain_of_custody",
    "opened,signed,verified,closed,disputed",
    "clinical_trial_shipment:ref:clinical_trial_shipment:r code:text:r handoff_count:count "
    "custody_cents:cents opened_on:date",
    transitions="opened>signed signed>verified verified>closed signed>disputed disputed>verified",
)
ENTITIES = (
    CLINICAL_TRIAL_SHIPMENT,
    CLINICAL_TRIAL_KIT_PACK,
    CLINICAL_TRIAL_TEMPERATURE_EXCURSION,
    CLINICAL_TRIAL_DEPOT_RECEIPT,
    CLINICAL_TRIAL_SITE_DELIVERY,
    CLINICAL_TRIAL_RETURN_SHIPMENT,
    CLINICAL_TRIAL_IMPORT_LICENCE,
    CLINICAL_TRIAL_CHAIN_OF_CUSTODY,
)
