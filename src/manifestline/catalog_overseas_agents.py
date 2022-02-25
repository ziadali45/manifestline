"""Catalogue declarations: overseas agents."""

from manifestline.declarations import declare

AGENT_AGREEMENT = declare(
    "overseas_agents",
    "agent_agreement",
    "draft,signed,active,suspended,terminated",
    "code:text:r agent_name:text:r country:text:r territory:text "
    "commission_bp:bp:r profit_share_bp:bp signed_on:date expires_on:date",
    transitions=(
        ("draft", "signed"),
        ("draft", "terminated"),
        ("signed", "active"),
        ("active", "suspended"),
        ("suspended", "active"),
        ("active", "terminated"),
        ("suspended", "terminated"),
    ),
)
AGENT_COMMISSION = declare(
    "overseas_agents",
    "agent_commission",
    "accrued,statemented,payable,paid,forfeited",
    "reference:text:r agent_agreement:ref:agent_agreement:r "
    "shipment:ref:shipment basis_cents:cents:r rate_bp:bp:r "
    "amount_cents:cents:r earned_on:date",
    transitions=(
        ("accrued", "statemented"),
        ("accrued", "forfeited"),
        ("statemented", "payable"),
        ("payable", "paid"),
    ),
)
PROFIT_SHARE = declare(
    "overseas_agents",
    "profit_share",
    "calculated,agreed,invoiced,settled,disputed",
    "reference:text:r agent_agreement:ref:agent_agreement:r period:text:r "
    "gross_profit_cents:cents:r share_bp:bp:r share_cents:cents:r "
    "shipments_count:count",
    transitions=(
        ("calculated", "agreed"),
        ("calculated", "disputed"),
        ("agreed", "invoiced"),
        ("invoiced", "settled"),
        ("invoiced", "disputed"),
        ("disputed", "agreed"),
    ),
)
AGENT_STATEMENT = declare(
    "overseas_agents",
    "agent_statement",
    "draft,issued,acknowledged,settled,overdue",
    "number:text:r agent_agreement:ref:agent_agreement:r period:text:r "
    "opening_cents:cents closing_cents:cents:r due_on:date lines_count:count",
    transitions=(
        ("draft", "issued"),
        ("issued", "acknowledged"),
        ("issued", "overdue"),
        ("acknowledged", "settled"),
        ("overdue", "settled"),
    ),
)
AGENT_VISIT = declare(
    "overseas_agents",
    "agent_visit",
    "planned,completed,cancelled,reported",
    "reference:text:r agent_agreement:ref:agent_agreement:r visited_on:date:r "
    "visitor:text:r purpose:enum:audit|training|sales|compliance:r "
    "travel_cost_cents:cents findings_count:count",
    transitions=(
        ("planned", "completed"),
        ("planned", "cancelled"),
        ("completed", "reported"),
    ),
)
SERVICE_LEVEL_REVIEW = declare(
    "overseas_agents",
    "service_level_review",
    "scheduled,in_review,passed,failed,action_plan",
    "reference:text:r agent_agreement:ref:agent_agreement:r period:text:r "
    "on_time_bp:bp:r documentation_bp:bp response_hours:count score_bp:bp",
    transitions=(
        ("scheduled", "in_review"),
        ("in_review", "passed"),
        ("in_review", "failed"),
        ("failed", "action_plan"),
        ("action_plan", "in_review"),
    ),
)
AGENT_DISPUTE = declare(
    "overseas_agents",
    "agent_dispute",
    "raised,negotiating,escalated,resolved,written_off",
    "reference:text:r agent_agreement:ref:agent_agreement:r "
    "dispute_kind:enum:commission|profit_share|damage|service:r "
    "amount_cents:cents:r raised_on:date",
    transitions=(
        ("raised", "negotiating"),
        ("raised", "written_off"),
        ("negotiating", "escalated"),
        ("negotiating", "resolved"),
        ("escalated", "resolved"),
        ("escalated", "written_off"),
    ),
)
REMITTANCE = declare(
    "overseas_agents",
    "remittance",
    "instructed,sent,received,reconciled,returned",
    "reference:text:r agent_statement:ref:agent_statement:r "
    "amount_cents:cents:r currency:text:r fx_rate_bp:bp sent_on:date "
    "bank_charges_cents:cents",
    transitions=(
        ("instructed", "sent"),
        ("instructed", "returned"),
        ("sent", "received"),
        ("sent", "returned"),
        ("received", "reconciled"),
    ),
)

ENTITIES = (
    AGENT_AGREEMENT,
    AGENT_COMMISSION,
    PROFIT_SHARE,
    AGENT_STATEMENT,
    AGENT_VISIT,
    SERVICE_LEVEL_REVIEW,
    AGENT_DISPUTE,
    REMITTANCE,
)
