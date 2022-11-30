"""Catalogue declarations: fine_art."""

from manifestline.declarations import declare

FINE_ART_SHIPMENT = declare(
    "fine_art",
    "fine_art_shipment",
    "planned,condition_checked,packed,in_transit,delivered,cancelled",
    "reference:text:r shipment:ref:shipment lender:text:r borrower:text:r "
    "piece_count:count:r freight_cents:cents courier_required:bool "
    "dispatch_on:date",
    transitions="planned>condition_checked planned>cancelled condition_checked>packed "
    "packed>in_transit in_transit>delivered",
)
FINE_ART_PIECE = declare(
    "fine_art",
    "fine_art_piece",
    "registered,condition_checked,crated,in_transit,installed,returned",
    "fine_art_shipment:ref:fine_art_shipment:r code:text:r title:text:r "
    "artist:text:r medium:enum:oil|bronze|photograph|textile|mixed_media:r "
    "insured_value_cents:cents width_mm:mm height_mm:mm",
    transitions="registered>condition_checked condition_checked>crated crated>in_transit "
    "in_transit>installed installed>returned",
)
FINE_ART_CONDITION_CHECK = declare(
    "fine_art",
    "fine_art_condition_check",
    "scheduled,examining,reported,disputed,closed",
    "fine_art_piece:ref:fine_art_piece:r code:text:r examiner:text:r "
    "finding_count:count fee_cents:cents examined_on:date",
    transitions="scheduled>examining examining>reported reported>disputed reported>closed "
    "disputed>closed",
)
FINE_ART_CRATE = declare(
    "fine_art",
    "fine_art_crate",
    "designed,built,packed,sealed,opened",
    "fine_art_piece:ref:fine_art_piece:r code:text:r "
    "crate_material:enum:timber|aluminium|foam_core:r internal_width_mm:mm "
    "internal_height_mm:mm build_cost_cents:cents built_on:date",
    transitions="designed>built built>packed packed>sealed sealed>opened",
)
FINE_ART_COURIER_ASSIGNMENT = declare(
    "fine_art",
    "fine_art_courier_assignment",
    "assigned,briefed,travelling,handed_over,closed",
    "fine_art_shipment:ref:fine_art_shipment:r code:text:r "
    "staff_member:ref:staff_member courier_name:text:r "
    "travel_cost_cents:cents fee_cents:cents departs_on:date",
    transitions="assigned>briefed briefed>travelling travelling>handed_over handed_over>closed",
)
FINE_ART_INSURANCE_VALUATION = declare(
    "fine_art",
    "fine_art_insurance_valuation",
    "drafted,valued,bound,expired",
    "fine_art_shipment:ref:fine_art_shipment:r code:text:r "
    "total_value_cents:cents:r premium_bp:bp premium_cents:cents "
    "valued_on:date valid_until:date",
    transitions="drafted>valued valued>bound bound>expired",
)
FINE_ART_LOAN_AGREEMENT = declare(
    "fine_art",
    "fine_art_loan_agreement",
    "drafted,signed,active,returned,overdue",
    "fine_art_shipment:ref:fine_art_shipment:r code:text:r lender:text:r "
    "borrower:text:r loan_fee_cents:cents starts_on:date ends_on:date",
    transitions="drafted>signed signed>active active>returned active>overdue overdue>returned",
)
FINE_ART_INSTALLATION_JOB = declare(
    "fine_art",
    "fine_art_installation_job",
    "scheduled,rigging,installed,inspected,cancelled",
    "fine_art_piece:ref:fine_art_piece:r code:text:r venue:text:r "
    "crew_size:count:r install_fee_cents:cents installed_on:date",
    transitions="scheduled>rigging rigging>installed installed>inspected scheduled>cancelled",
)

ENTITIES = (
    FINE_ART_SHIPMENT,
    FINE_ART_PIECE,
    FINE_ART_CONDITION_CHECK,
    FINE_ART_CRATE,
    FINE_ART_COURIER_ASSIGNMENT,
    FINE_ART_INSURANCE_VALUATION,
    FINE_ART_LOAN_AGREEMENT,
    FINE_ART_INSTALLATION_JOB,
)
