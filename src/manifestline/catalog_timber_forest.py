"""Catalogue declarations: timber_forest."""

from manifestline.declarations import declare

TIMBER_SHIPMENT = declare(
    "timber_forest",
    "timber_shipment",
    "requested,confirmed,loaded,delivered,cancelled",
    "reference:text:r booking:ref:booking shipment:ref:shipment "
    "species:text:r origin_forest:text:r log_count:count:r "
    "freight_cents:cents load_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>loaded "
    "confirmed>cancelled loaded>delivered",
)
HARVEST_PERMIT = declare(
    "timber_forest",
    "harvest_permit",
    "applied,approved,expired,revoked",
    "timber_shipment:ref:timber_shipment:r reference:text:r "
    "issuing_authority:text:r concession_code:text "
    "concession_area_hectares:count valid_from:date:r valid_until:date "
    "fee_cents:cents",
    transitions="applied>approved applied>revoked approved>expired approved>revoked",
)
LOG_SCALING_RECORD = declare(
    "timber_forest",
    "log_scaling_record",
    "recorded,reviewed,disputed,closed",
    "timber_shipment:ref:timber_shipment:r code:text:r scaler:text:r "
    "log_count:count:r gross_volume_centi:count defect_bp:bp "
    "scaling_cents:cents scaled_on:date",
    transitions="recorded>reviewed recorded>disputed reviewed>closed disputed>closed",
)
FOREST_HEALTH_CERTIFICATE = declare(
    "timber_forest",
    "forest_health_certificate",
    "applied,issued,rejected,expired",
    "timber_shipment:ref:timber_shipment:r reference:text:r "
    "treatment:enum:heat|fumigation|debarking:r inspector:text:r "
    "issued_on:date expires_on:date fee_cents:cents",
    transitions="applied>issued applied>rejected issued>expired",
)
CHAIN_OF_CUSTODY_RECORD = declare(
    "timber_forest",
    "chain_of_custody_record",
    "opened,verified,flagged,closed",
    "timber_shipment:ref:timber_shipment:r reference:text:r "
    "scheme:enum:fsc|pefc|national:r custodian:text:r transfer_on:date "
    "audit_cents:cents",
    transitions="opened>verified opened>flagged verified>closed flagged>closed",
)
KILN_DRYING_BATCH = declare(
    "timber_forest",
    "kiln_drying_batch",
    "scheduled,drying,reached_target,failed",
    "timber_shipment:ref:timber_shipment:r code:text:r "
    "target_moisture_bp:bp:r starting_moisture_bp:bp duration_hours:count "
    "drying_cents:cents started_on:date",
    transitions="scheduled>drying drying>reached_target drying>failed",
)
TIMBER_GRADING_REPORT = declare(
    "timber_forest",
    "timber_grading_report",
    "drafted,issued,disputed,final",
    "timber_shipment:ref:timber_shipment:r code:text:r "
    "grade:enum:a|b|c|reject:r grader:text:r board_count:count "
    "rejected_count:count fee_cents:cents graded_on:date",
    transitions="drafted>issued drafted>disputed issued>final disputed>final",
)
LOG_YARD_RECEIPT = declare(
    "timber_forest",
    "log_yard_receipt",
    "booked,received,stored,released",
    "timber_shipment:ref:timber_shipment:r reference:text:r yard_name:text:r "
    "received_log_count:count:r moisture_bp:bp received_on:date "
    "storage_cents:cents",
    transitions="booked>received received>stored stored>released",
)

ENTITIES = (
    TIMBER_SHIPMENT,
    HARVEST_PERMIT,
    LOG_SCALING_RECORD,
    FOREST_HEALTH_CERTIFICATE,
    CHAIN_OF_CUSTODY_RECORD,
    KILN_DRYING_BATCH,
    TIMBER_GRADING_REPORT,
    LOG_YARD_RECEIPT,
)
