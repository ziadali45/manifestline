"""Catalogue declarations: general_average_adjustment."""

from manifestline.declarations import declare

GENERAL_AVERAGE_CASE = declare(
    "general_average_case",
    "declared,adjusting,apportioned,settled,cancelled",
    "reference:text:r "
    "casualty_kind:enum:fire|grounding|engine_failure|cargo_jettison|port_of_refuge:r "
    "vessel_name:text:r bill_count:count freight_cents:cents declared_on:date",
    transitions="declared>adjusting declared>cancelled adjusting>apportioned apportioned>settled",
)
GENERAL_AVERAGE_BOND = declare(
    "general_average_bond",
    "requested,received,verified,released,rejected",
    "general_average_case:ref:general_average_case:r code:text:r "
    "bond_kind:enum:cargo_bond|insurer_guarantee|cash_deposit:r "
    "contributory_value_cents:cents bond_cents:cents received_on:date",
    transitions="requested>received requested>rejected received>verified verified>released "
    "verified>rejected",
)
GENERAL_AVERAGE_EXPENDITURE = declare(
    "general_average_expenditure",
    "claimed,examined,passed,failed,allowed",
    "general_average_case:ref:general_average_case:r code:text:r "
    "expense_kind:enum:salvage|port_charges|crew_wages|repairs|cargo_handling:r "
    "claimed_cents:cents allowed_cents:cents claimed_on:date",
    transitions="claimed>examined examined>passed examined>failed passed>allowed",
)
GENERAL_AVERAGE_CONTRIBUTION = declare(
    "general_average_contribution",
    "assessed,invoiced,paid,overdue,written_off",
    "general_average_case:ref:general_average_case:r code:text:r "
    "contributor_kind:enum:ship|cargo|freight|bunkers:r contribution_bp:bp "
    "contribution_cents:cents assessed_on:date",
    transitions="assessed>invoiced invoiced>paid invoiced>overdue overdue>paid overdue>written_off",
)
GENERAL_AVERAGE_SALVAGE_AWARD = declare(
    "general_average_salvage_award",
    "claimed,arbitrated,awarded,paid,rejected",
    "general_average_case:ref:general_average_case:r code:text:r salvor_name:text:r "
    "salved_value_cents:cents award_cents:cents awarded_on:date",
    transitions="claimed>arbitrated claimed>rejected arbitrated>awarded awarded>paid",
)
GENERAL_AVERAGE_CARGO_VALUATION = declare(
    "general_average_cargo_valuation",
    "requested,valued,passed,failed,revalued",
    "general_average_case:ref:general_average_case:r code:text:r invoice_count:count "
    "valued_cents:cents valuation_cents:cents valued_on:date",
    transitions="requested>valued valued>passed valued>failed failed>revalued revalued>passed",
)
GENERAL_AVERAGE_ADJUSTMENT_STATEMENT = declare(
    "general_average_adjustment_statement",
    "drafted,reviewed,issued,superseded",
    "general_average_case:ref:general_average_case:r code:text:r adjuster_name:text:r "
    "page_count:count statement_cents:cents issued_on:date",
    transitions="drafted>reviewed reviewed>issued issued>superseded",
)
GENERAL_AVERAGE_CASH_DEPOSIT = declare(
    "general_average_cash_deposit",
    "requested,received,held,refunded,applied",
    "general_average_case:ref:general_average_case:r code:text:r deposit_cents:cents "
    "interest_bp:bp handling_cents:cents received_on:date",
    transitions="requested>received received>held held>refunded held>applied",
)
ENTITIES = (
    GENERAL_AVERAGE_CASE,
    GENERAL_AVERAGE_BOND,
    GENERAL_AVERAGE_EXPENDITURE,
    GENERAL_AVERAGE_CONTRIBUTION,
    GENERAL_AVERAGE_SALVAGE_AWARD,
    GENERAL_AVERAGE_CARGO_VALUATION,
    GENERAL_AVERAGE_ADJUSTMENT_STATEMENT,
    GENERAL_AVERAGE_CASH_DEPOSIT,
)
