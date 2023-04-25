"""Catalogue declarations: bunkering."""

from manifestline.declarations import declare

BUNKER_DELIVERY = declare(
    "bunker_delivery",
    "nominated,confirmed,delivering,completed,cancelled",
    "reference:text:r booking:ref:booking vessel_name:text:r port_name:text:r "
    "fuel_grade:enum:vlsfo|mgo|ulsfo|biofuel|lng:r quantity_tonnes:count total_cents:cents "
    "delivery_on:date",
    transitions="nominated>confirmed nominated>cancelled confirmed>delivering delivering>completed",
)
BUNKER_QUANTITY_SURVEY = declare(
    "bunker_quantity_survey",
    "scheduled,measured,reported,disputed,closed",
    "bunker_delivery:ref:bunker_delivery:r code:text:r surveyor_name:text:r "
    "measured_tonnes:count variance_tonnes:count surveyed_on:date fee_cents:cents",
    transitions="scheduled>measured measured>reported reported>closed reported>disputed "
    "disputed>closed",
)
FUEL_SAMPLE_RECORD = declare(
    "fuel_sample_record",
    "taken,sealed,sent_to_lab,reported",
    "bunker_delivery:ref:bunker_delivery:r code:text:r sample_seal:text:r lab_name:text:r "
    "sulphur_bp:bp taken_on:date test_cents:cents",
    transitions="taken>sealed sealed>sent_to_lab sent_to_lab>reported",
)
BUNKER_DELIVERY_NOTE = declare(
    "bunker_delivery_note",
    "drafted,issued,signed,archived",
    "bunker_delivery:ref:bunker_delivery:r code:text:r supplier_name:text:r "
    "signed_by:text:r copies_count:count issued_on:date fee_cents:cents",
    transitions="drafted>issued issued>signed signed>archived",
)
FUEL_QUALITY_CLAIM = declare(
    "fuel_quality_claim",
    "filed,investigating,accepted,rejected,settled",
    "bunker_delivery:ref:bunker_delivery:r code:text:r "
    "claim_type:enum:off_spec|short_delivery|contamination|density:r evidence_count:count "
    "lab_reference:text claimed_cents:cents filed_on:date",
    transitions="filed>investigating investigating>accepted investigating>rejected "
    "accepted>settled",
)
BARGE_BUNKERING_OPERATION = declare(
    "barge_bunkering_operation",
    "planned,moored,pumping,completed",
    "bunker_delivery:ref:bunker_delivery:r code:text:r bunker_barge:text:r "
    "pumping_hours:count hose_count:count started_on:date service_cents:cents",
    transitions="planned>moored moored>pumping pumping>completed",
)
BUNKER_PRICE_FIXING = declare(
    "bunker_price_fixing",
    "quoted,fixed,confirmed,expired",
    "bunker_delivery:ref:bunker_delivery:r code:text:r "
    "pricing_basis:enum:spot|contract|index_linked:r price_per_tonne_cents:cents "
    "valid_days:count fixed_on:date hedge_cents:cents",
    transitions="quoted>fixed fixed>confirmed confirmed>expired",
)
SLUDGE_REMOVAL_ORDER = declare(
    "sludge_removal_order",
    "ordered,scheduled,removed,certified",
    "bunker_delivery:ref:bunker_delivery:r code:text:r contractor_name:text:r "
    "sludge_tonnes:count certificate_number:text removed_on:date cost_cents:cents",
    transitions="ordered>scheduled scheduled>removed removed>certified",
)

ENTITIES = (
    BUNKER_DELIVERY,
    BUNKER_QUANTITY_SURVEY,
    FUEL_SAMPLE_RECORD,
    BUNKER_DELIVERY_NOTE,
    FUEL_QUALITY_CLAIM,
    BARGE_BUNKERING_OPERATION,
    BUNKER_PRICE_FIXING,
    SLUDGE_REMOVAL_ORDER,
)
