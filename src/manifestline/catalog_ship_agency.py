"""Catalogue declarations: ship_agency."""

from manifestline.declarations import declare

AGENCY_PORT_CALL = declare(
    "agency_port_call",
    "nominated,pre_arrival,berthed,sailed,cancelled",
    "reference:text:r booking:ref:booking vessel_name:text:r port_name:text:r "
    "principal_name:text:r crew_count:count agency_fee_cents:cents eta_on:date",
    transitions="nominated>pre_arrival nominated>cancelled pre_arrival>berthed berthed>sailed",
)
DISBURSEMENT_ACCOUNT = declare(
    "disbursement_account",
    "estimated,submitted,queried,approved,settled",
    "agency_port_call:ref:agency_port_call:r code:text:r currency_code:text:r "
    "voucher_count:count estimated_cents:cents final_cents:cents submitted_on:date",
    transitions="estimated>submitted submitted>queried submitted>approved queried>submitted "
    "approved>settled",
)
CREW_CHANGE_ORDER = declare(
    "crew_change_order",
    "requested,arranged,completed,cancelled",
    "agency_port_call:ref:agency_port_call:r code:text:r agent_name:text:r "
    "joining_count:count leaving_count:count change_on:date service_cents:cents",
    transitions="requested>arranged requested>cancelled arranged>completed",
)
HUSBANDRY_SERVICE = declare(
    "husbandry_service",
    "ordered,delivered,invoiced,closed",
    "agency_port_call:ref:agency_port_call:r code:text:r "
    "service_type:enum:provisions|repairs|medical|stores|waste:r supplier_name:text:r "
    "quantity_count:count ordered_on:date cost_cents:cents",
    transitions="ordered>delivered delivered>invoiced invoiced>closed",
)
PORT_CLEARANCE_FILING = declare(
    "port_clearance_filing",
    "drafted,filed,cleared,rejected",
    "agency_port_call:ref:agency_port_call:r code:text:r authority_name:text:r "
    "filing_type:enum:arrival|departure|health|customs:r document_count:count filed_on:date "
    "fee_cents:cents",
    transitions="drafted>filed filed>cleared filed>rejected rejected>filed",
)
ADVANCE_FUNDING_REQUEST = declare(
    "advance_funding_request",
    "requested,approved,funded,reconciled",
    "agency_port_call:ref:agency_port_call:r code:text:r bank_reference:text "
    "tranche_count:count requested_cents:cents received_cents:cents requested_on:date",
    transitions="requested>approved approved>funded funded>reconciled",
)
STATEMENT_OF_FACTS = declare(
    "statement_of_facts",
    "drafted,shared,signed,disputed",
    "agency_port_call:ref:agency_port_call:r code:text:r prepared_by:text:r "
    "events_count:count delay_minutes:count signed_on:date fee_cents:cents",
    transitions="drafted>shared shared>signed shared>disputed disputed>shared",
)
AGENCY_APPOINTMENT = declare(
    "agency_appointment",
    "proposed,accepted,active,terminated",
    "agency_port_call:ref:agency_port_call:r code:text:r principal_name:text:r "
    "scope:enum:full|husbandry|protecting|owners:r appointed_on:date expires_on:date "
    "retainer_cents:cents",
    transitions="proposed>accepted accepted>active active>terminated",
)

ENTITIES = (
    AGENCY_PORT_CALL,
    DISBURSEMENT_ACCOUNT,
    CREW_CHANGE_ORDER,
    HUSBANDRY_SERVICE,
    PORT_CLEARANCE_FILING,
    ADVANCE_FUNDING_REQUEST,
    STATEMENT_OF_FACTS,
    AGENCY_APPOINTMENT,
)
