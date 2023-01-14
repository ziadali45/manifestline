"""Catalogue declarations: luxury_goods."""

from manifestline.declarations import declare

LUXURY_CONSIGNMENT = declare(
    "luxury_goods",
    "luxury_consignment",
    "booked,authenticated,in_transit,delivered,held,returned",
    "reference:text:r shipment:ref:shipment brand_name:text:r "
    "category:enum:watch|jewellery|handbag|perfume|eyewear:r "
    "piece_count:count:r declared_value_cents:cents freight_cents:cents "
    "dispatch_on:date insured:bool",
    transitions="booked>authenticated booked>held authenticated>in_transit "
    "in_transit>delivered in_transit>held held>authenticated held>returned",
)
AUTHENTICITY_CERTIFICATE = declare(
    "luxury_goods",
    "authenticity_certificate",
    "requested,examining,issued,rejected,revoked",
    "luxury_consignment:ref:luxury_consignment:r code:text:r "
    "brand_name:text:r serial_number:text:r "
    "verdict:enum:genuine|inconclusive|counterfeit:r fee_cents:cents "
    "issued_on:date",
    transitions="requested>examining examining>issued examining>rejected issued>revoked",
)
BOUTIQUE_DELIVERY_APPOINTMENT = declare(
    "luxury_goods",
    "boutique_delivery_appointment",
    "requested,confirmed,completed,missed,cancelled",
    "luxury_consignment:ref:luxury_consignment:r code:text:r "
    "boutique_name:text:r city:text:r piece_count:count window_on:date "
    "fee_cents:cents signature_required:bool",
    transitions="requested>confirmed requested>cancelled confirmed>completed "
    "confirmed>missed missed>confirmed",
)
LUXURY_VAULT_DEPOSIT = declare(
    "luxury_goods",
    "luxury_vault_deposit",
    "reserved,deposited,in_vault,retrieved,overdue",
    "luxury_consignment:ref:luxury_consignment:r code:text:r "
    "vault_name:text:r tray_count:count:r storage_cents:cents "
    "deposited_on:date retrieved_on:date",
    transitions="reserved>deposited deposited>in_vault in_vault>retrieved "
    "in_vault>overdue overdue>retrieved",
)
SERIAL_NUMBER_AUDIT = declare(
    "luxury_goods",
    "serial_number_audit",
    "scheduled,counting,reconciled,discrepancy_open,closed",
    "luxury_consignment:ref:luxury_consignment:r code:text:r auditor:text:r "
    "checked_count:count:r mismatch_count:count fee_cents:cents "
    "audited_on:date",
    transitions="scheduled>counting counting>reconciled counting>discrepancy_open "
    "reconciled>closed discrepancy_open>closed",
)
LUXURY_RETURN_AUTHORISATION = declare(
    "luxury_goods",
    "luxury_return_authorisation",
    "raised,approved,in_transit,received,refused",
    "luxury_consignment:ref:luxury_consignment:r code:text:r "
    "reason:enum:size|defect|exchange|refund:r piece_count:count:r "
    "refund_cents:cents requested_on:date",
    transitions="raised>approved raised>refused approved>in_transit in_transit>received",
)
WHITE_GLOVE_HANDLING_JOB = declare(
    "luxury_goods",
    "white_glove_handling_job",
    "planned,assigned,handling,completed,cancelled",
    "luxury_consignment:ref:luxury_consignment:r code:text:r "
    "handler_name:text:r glove_change_count:count handling_cents:cents "
    "scheduled_on:date fragile_only:bool",
    transitions="planned>assigned planned>cancelled assigned>handling handling>completed",
)
LUXURY_INSURANCE_VALUATION = declare(
    "luxury_goods",
    "luxury_insurance_valuation",
    "requested,appraising,valued,expired,disputed",
    "luxury_consignment:ref:luxury_consignment:r code:text:r valuer:text:r "
    "appraised_value_cents:cents:r premium_cents:cents valued_on:date "
    "valid_until:date",
    transitions="requested>appraising appraising>valued appraising>disputed valued>expired",
)

ENTITIES = (
    LUXURY_CONSIGNMENT,
    AUTHENTICITY_CERTIFICATE,
    BOUTIQUE_DELIVERY_APPOINTMENT,
    LUXURY_VAULT_DEPOSIT,
    SERIAL_NUMBER_AUDIT,
    LUXURY_RETURN_AUTHORISATION,
    WHITE_GLOVE_HANDLING_JOB,
    LUXURY_INSURANCE_VALUATION,
)
