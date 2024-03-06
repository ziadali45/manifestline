"""Catalogue declarations: sugar_bulk_trade."""

from manifestline.declarations import declare

SUGAR_CONSIGNMENT = declare(
    "sugar_consignment",
    "contracted,loaded,in_transit,discharged,delivered,cancelled",
    "reference:text:r grade:enum:raw|refined|white|brown|speciality:r "
    "packing:enum:bulk|bags|big_bags|containers:r load_grams:grams freight_cents:cents "
    "sail_on:date",
    transitions="contracted>loaded contracted>cancelled loaded>in_transit in_transit>discharged "
    "discharged>delivered",
)
SUGAR_POLARISATION_TEST = declare(
    "sugar_polarisation_test",
    "sampled,tested,certified,rejected",
    "sugar_consignment:ref:sugar_consignment:r code:text:r "
    "method:enum:polarimetry|refractometry|hplc:r polarisation_bp:bp sample_count:count "
    "test_cents:cents tested_on:date",
    transitions="sampled>tested tested>certified tested>rejected",
)
SUGAR_HOLD_INSPECTION = declare(
    "sugar_hold_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "sugar_consignment:ref:sugar_consignment:r code:text:r hold_count:count residue_bp:bp "
    "defect_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
SUGAR_MOISTURE_ASSAY = declare(
    "sugar_moisture_assay",
    "sampled,dried,measured,certified,rejected",
    "sugar_consignment:ref:sugar_consignment:r code:text:r "
    "method:enum:oven|karl_fischer|near_infrared:r moisture_bp:bp sample_count:count "
    "assay_cents:cents assayed_on:date",
    transitions="sampled>dried dried>measured measured>certified measured>rejected",
)
SUGAR_WAREHOUSE_RECEIPT = declare(
    "sugar_warehouse_receipt",
    "issued,stored,pledged,released",
    "sugar_consignment:ref:sugar_consignment:r code:text:r warehouse_name:text:r "
    "stored_grams:grams stack_count:count bonded:bool storage_cents:cents issued_on:date",
    transitions="issued>stored stored>pledged pledged>released stored>released",
)
SUGAR_REFINERY_INTAKE = declare(
    "sugar_refinery_intake",
    "booked,received,melted,processed",
    "sugar_consignment:ref:sugar_consignment:r code:text:r refinery_name:text:r "
    "intake_grams:grams melt_loss_bp:bp intake_cents:cents received_on:date",
    transitions="booked>received received>melted melted>processed",
)
SUGAR_SAMPLING_SURVEY = declare(
    "sugar_sampling_survey",
    "planned,sampled,weighed,reported,disputed",
    "sugar_consignment:ref:sugar_consignment:r code:text:r surveyor_name:text:r "
    "sample_count:count shortage_bp:bp survey_cents:cents surveyed_on:date",
    transitions="planned>sampled sampled>weighed weighed>reported weighed>disputed "
    "disputed>reported",
)
SUGAR_BAGGING_CONTRACT = declare(
    "sugar_bagging_contract",
    "drafted,signed,bagging,completed,terminated",
    "sugar_consignment:ref:sugar_consignment:r code:text:r bag_count:count "
    "bag_weight_grams:grams stitch_failure_bp:bp contract_cents:cents signed_on:date",
    transitions="drafted>signed signed>bagging bagging>completed signed>terminated",
)
ENTITIES = (
    SUGAR_CONSIGNMENT,
    SUGAR_POLARISATION_TEST,
    SUGAR_HOLD_INSPECTION,
    SUGAR_MOISTURE_ASSAY,
    SUGAR_WAREHOUSE_RECEIPT,
    SUGAR_REFINERY_INTAKE,
    SUGAR_SAMPLING_SURVEY,
    SUGAR_BAGGING_CONTRACT,
)
