"""Catalogue declarations: edible_oil_logistics."""

from manifestline.declarations import declare

EDIBLE_OIL_SHIPMENT = declare(
    "edible_oil_shipment",
    "contracted,pumped,sailed,discharged,cancelled",
    "reference:text:r oil_kind:enum:palm|sunflower|soybean|rapeseed|olive|groundnut:r "
    "parcel_form:enum:bulk_tanker|flexitank|ibc|drum:r parcel_grams:grams "
    "freight_cents:cents load_on:date",
    transitions="contracted>pumped contracted>cancelled pumped>sailed sailed>discharged",
)
EDIBLE_OIL_TANK_SURVEY = declare(
    "edible_oil_tank_survey",
    "scheduled,surveyed,passed,failed,cleaned",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r tank_name:text:r "
    "previous_cargo:text:r residue_bp:bp survey_cents:cents surveyed_on:date",
    transitions="scheduled>surveyed surveyed>passed surveyed>failed failed>cleaned "
    "cleaned>surveyed",
)
EDIBLE_OIL_QUALITY_CERTIFICATE = declare(
    "edible_oil_quality_certificate",
    "sampled,analysed,passed,failed,retested",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r free_fatty_acid_bp:bp "
    "moisture_bp:bp peroxide_value:count certificate_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed failed>retested "
    "retested>passed retested>failed",
)
EDIBLE_OIL_HEATING_ORDER = declare(
    "edible_oil_heating_order",
    "requested,heating,at_temperature,completed,cancelled",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r "
    "heating_medium:enum:steam_coil|hot_water|electric_trace:r target_temp_c:count "
    "heating_hours:count heating_cents:cents ordered_on:date",
    transitions="requested>heating requested>cancelled heating>at_temperature "
    "at_temperature>completed",
)
EDIBLE_OIL_SHORE_TANK_ALLOCATION = declare(
    "edible_oil_shore_tank_allocation",
    "reserved,receiving,stored,released,overfilled",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r terminal_name:text:r "
    "allocated_grams:grams ullage_mm:mm storage_cents:cents allocated_on:date",
    transitions="reserved>receiving receiving>stored stored>released receiving>overfilled "
    "overfilled>stored",
)
EDIBLE_OIL_FLEXITANK_LOADING = declare(
    "edible_oil_flexitank_loading",
    "fitted,loading,loaded,sealed,rejected",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r container_count:count "
    "loaded_grams:grams valve_checked:bool loading_cents:cents loaded_on:date",
    transitions="fitted>loading fitted>rejected loading>loaded loaded>sealed loading>rejected",
)
EDIBLE_OIL_BLENDING_BATCH = declare(
    "edible_oil_blending_batch",
    "planned,blending,homogenised,certified,failed",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r blend_name:text:r "
    "component_count:count batch_grams:grams blending_cents:cents blended_on:date",
    transitions="planned>blending blending>homogenised homogenised>certified blending>failed "
    "failed>planned",
)
EDIBLE_OIL_SUSTAINABILITY_DECLARATION = declare(
    "edible_oil_sustainability_declaration",
    "drafted,verified,issued,rejected",
    "edible_oil_shipment:ref:edible_oil_shipment:r code:text:r "
    "scheme:enum:rspo|iscc|rsb|organic:r certified_share_bp:bp declaration_cents:cents "
    "issued_on:date",
    transitions="drafted>verified verified>issued verified>rejected",
)
ENTITIES = (
    EDIBLE_OIL_SHIPMENT,
    EDIBLE_OIL_TANK_SURVEY,
    EDIBLE_OIL_QUALITY_CERTIFICATE,
    EDIBLE_OIL_HEATING_ORDER,
    EDIBLE_OIL_SHORE_TANK_ALLOCATION,
    EDIBLE_OIL_FLEXITANK_LOADING,
    EDIBLE_OIL_BLENDING_BATCH,
    EDIBLE_OIL_SUSTAINABILITY_DECLARATION,
)
