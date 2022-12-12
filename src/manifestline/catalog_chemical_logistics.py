"""Catalogue declarations: chemical_logistics."""

from manifestline.declarations import declare

CHEMICAL_SHIPMENT = declare(
    "chemical_logistics",
    "chemical_shipment",
    "planned,packed,in_transit,delivered,quarantined,rejected",
    "reference:text:r shipment:ref:shipment product_name:text:r "
    "hazard_division:enum:flammable|corrosive|toxic|oxidising|environmental:r "
    "drum_count:count:r freight_cents:cents dispatch_on:date "
    "arrival_on:date",
    transitions="planned>packed planned>rejected packed>in_transit in_transit>delivered "
    "in_transit>quarantined quarantined>delivered quarantined>rejected",
)
SAFETY_DATA_SHEET_REVIEW = declare(
    "chemical_logistics",
    "safety_data_sheet_review",
    "pending,reviewing,approved,returned",
    "chemical_shipment:ref:chemical_shipment:r code:text:r "
    "revision:text:r language:text reviewer:text fee_cents:cents "
    "reviewed_on:date",
    transitions="pending>reviewing reviewing>approved reviewing>returned returned>reviewing",
)
CHEMICAL_COMPATIBILITY_CHECK = declare(
    "chemical_logistics",
    "chemical_compatibility_check",
    "requested,checking,compatible,incompatible",
    "chemical_shipment:ref:chemical_shipment:r code:text:r "
    "neighbour_cargo:text:r segregation_mm:mm check_count:count "
    "fee_cents:cents checked_on:date",
    transitions="requested>checking checking>compatible checking>incompatible",
)
IBC_RECONDITIONING_ORDER = declare(
    "chemical_logistics",
    "ibc_reconditioning_order",
    "received,washing,tested,released,scrapped",
    "code:text:r ibc_serial:text:r previous_product:text wash_count:count "
    "cost_cents:cents completed_on:date",
    transitions="received>washing washing>tested tested>released tested>scrapped",
)
CHEMICAL_SPILL_RESPONSE = declare(
    "chemical_logistics",
    "chemical_spill_response",
    "reported,containing,cleaned,closed",
    "chemical_shipment:ref:chemical_shipment:r reference:text:r "
    "spilled_grams:grams:r recovered_bp:bp cleanup_cents:cents "
    "occurred_on:date",
    transitions="reported>containing containing>cleaned cleaned>closed",
)
RESTRICTED_SUBSTANCE_PERMIT = declare(
    "chemical_logistics",
    "restricted_substance_permit",
    "applied,under_review,granted,refused,expired",
    "code:text:r substance_name:text:r authority:text "
    "permitted_grams:grams fee_cents:cents valid_from:date "
    "valid_until:date",
    transitions="applied>under_review under_review>granted under_review>refused granted>expired",
)
CHEMICAL_WAREHOUSE_BAY = declare(
    "chemical_logistics",
    "chemical_warehouse_bay",
    "available,reserved,occupied,maintenance",
    "code:text:r site_name:text:r bay_capacity_grams:grams:r "
    "occupancy_bp:bp monthly_rent_cents:cents opened_on:date",
    transitions="available>reserved available>maintenance reserved>occupied "
    "occupied>available maintenance>available",
)
SAMPLE_RETENTION_RECORD = declare(
    "chemical_logistics",
    "sample_retention_record",
    "retained,stored,released,destroyed",
    "chemical_shipment:ref:chemical_shipment:r code:text:r "
    "sample_count:count:r storage_temp_celsius:text retention_days:count "
    "cost_cents:cents retained_on:date",
    transitions="retained>stored stored>released stored>destroyed",
)

ENTITIES = (
    CHEMICAL_SHIPMENT,
    SAFETY_DATA_SHEET_REVIEW,
    CHEMICAL_COMPATIBILITY_CHECK,
    IBC_RECONDITIONING_ORDER,
    CHEMICAL_SPILL_RESPONSE,
    RESTRICTED_SUBSTANCE_PERMIT,
    CHEMICAL_WAREHOUSE_BAY,
    SAMPLE_RETENTION_RECORD,
)
