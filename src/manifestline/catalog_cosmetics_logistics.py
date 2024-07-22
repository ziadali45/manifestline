"""Catalogue declarations: cosmetics_logistics."""

from manifestline.declarations import declare

COSMETICS_CONSIGNMENT = declare(
    "cosmetics_consignment",
    "booked,packed,quality_checked,in_transit,delivered,cancelled",
    "reference:text:r "
    "product_family:enum:skincare|haircare|fragrance|makeup|sun_care:r "
    "temperature_class:enum:ambient|cool|chilled:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>packed booked>cancelled packed>quality_checked "
    "quality_checked>in_transit in_transit>delivered",
)
COSMETICS_EXPIRY_CHECK = declare(
    "cosmetics_expiry_check",
    "scheduled,checked,passed,failed,quarantined",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "warehouse_name:text:r batch_count:count near_expiry_count:count "
    "check_cents:cents checked_on:date",
    transitions="scheduled>checked checked>passed checked>failed failed>quarantined",
)
COSMETICS_SAMPLE_KIT = declare(
    "cosmetics_sample_kit",
    "assembled,packed,shipped,delivered,returned",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "campaign_name:text:r kit_count:count sample_count:count kit_cents:cents "
    "packed_on:date",
    transitions="assembled>packed packed>shipped shipped>delivered delivered>returned",
)
COSMETICS_HAZMAT_DECLARATION = declare(
    "cosmetics_hazmat_declaration",
    "drafted,declared,accepted,rejected,amended",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "hazard_kind:enum:aerosol|perfume|nail_polish:r aerosol_count:count "
    "flammable_bp:bp declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>accepted declared>rejected rejected>amended "
    "amended>declared",
)
COSMETICS_FRAGILE_PACKING = declare(
    "cosmetics_fragile_packing",
    "planned,packed,cushioned,shipped,damaged",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "glass_jar_count:count cushion_mm:mm packing_cents:cents packed_on:date",
    transitions="planned>packed packed>cushioned cushioned>shipped shipped>damaged",
)
COSMETICS_LABEL_COMPLIANCE = declare(
    "cosmetics_label_compliance",
    "submitted,reviewed,approved,rejected,relabelled",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "market:enum:eu|uk|us|gcc:r label_count:count language_count:count "
    "review_cents:cents reviewed_on:date",
    transitions="submitted>reviewed reviewed>approved reviewed>rejected rejected>relabelled "
    "relabelled>reviewed",
)
COSMETICS_RETURN_INSPECTION = declare(
    "cosmetics_return_inspection",
    "received,inspected,restocked,disposed,credited",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "reason:enum:damaged|expired|wrong_item:r returned_count:count "
    "opened_count:count handling_cents:cents received_on:date",
    transitions="received>inspected inspected>restocked inspected>disposed restocked>credited "
    "disposed>credited",
)
COSMETICS_TEMPERATURE_EXCURSION = declare(
    "cosmetics_temperature_excursion",
    "detected,assessed,released,destroyed,closed",
    "cosmetics_consignment:ref:cosmetics_consignment:r code:text:r "
    "storage_zone:text:r affected_count:count excursion_bp:bp "
    "assessment_cents:cents detected_on:date",
    transitions="detected>assessed assessed>released assessed>destroyed released>closed "
    "destroyed>closed",
)
ENTITIES = (
    COSMETICS_CONSIGNMENT,
    COSMETICS_EXPIRY_CHECK,
    COSMETICS_SAMPLE_KIT,
    COSMETICS_HAZMAT_DECLARATION,
    COSMETICS_FRAGILE_PACKING,
    COSMETICS_LABEL_COMPLIANCE,
    COSMETICS_RETURN_INSPECTION,
    COSMETICS_TEMPERATURE_EXCURSION,
)
