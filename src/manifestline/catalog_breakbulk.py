"""Catalogue declarations: breakbulk."""

from manifestline.declarations import declare

BREAKBULK_BOOKING = declare(
    "breakbulk",
    "breakbulk_booking",
    "requested,confirmed,loaded,sailed,discharged,cancelled",
    "reference:text:r shipment:ref:shipment carrier:ref:carrier "
    "commodity:text:r pieces:count:r weight_grams:grams "
    "load_port:text:r discharge_port:text:r freight_cents:cents load_on:date",
    transitions=(
        "requested>confirmed requested>cancelled confirmed>loaded "
        "confirmed>cancelled loaded>sailed sailed>discharged"
    ),
)
STOWAGE_PLAN = declare(
    "breakbulk",
    "stowage_plan",
    "draft,approved,executed,superseded",
    "breakbulk_booking:ref:breakbulk_booking:r code:text:r hold_name:text:r "
    "planned_pieces:count planned_weight_grams:grams utilisation_bp:bp "
    "prepared_on:date",
    transitions="draft>approved draft>superseded approved>executed approved>superseded",
)
LIFT_PLAN = declare(
    "breakbulk",
    "lift_plan",
    "planned,rigged,lifted,landed,aborted",
    "breakbulk_booking:ref:breakbulk_booking:r code:text:r "
    "piece_description:text:r weight_grams:grams:r "
    "crane_capacity_grams:grams "
    "rigging_type:enum:sling|spreader|chain|magnet lift_on:date cost_cents:cents",
    transitions="planned>rigged planned>aborted rigged>lifted lifted>landed",
)
DUNNAGE_RECORD = declare(
    "breakbulk",
    "dunnage_record",
    "ordered,delivered,installed,removed,cancelled",
    "breakbulk_booking:ref:breakbulk_booking:r code:text:r "
    "material:enum:timber|steel|airbag|plywood:r quantity:count "
    "cost_cents:cents placed_on:date",
    transitions=("ordered>delivered ordered>cancelled delivered>installed installed>removed"),
)
LASHING_CERTIFICATE = declare(
    "breakbulk",
    "lashing_certificate",
    "drafted,signed,expired,revoked",
    "breakbulk_booking:ref:breakbulk_booking:r reference:text:r "
    "surveyor:text:r lashing_points:count tension_kn:count "
    "issued_on:date:r fee_cents:cents",
    transitions="drafted>signed drafted>revoked signed>expired signed>revoked",
)
BREAKBULK_TALLY = declare(
    "breakbulk",
    "breakbulk_tally",
    "open,reconciled,disputed,closed",
    "breakbulk_booking:ref:breakbulk_booking:r code:text:r tally_clerk:text "
    "counted_pieces:count:r damaged_pieces:count tally_on:date:r",
    transitions="open>reconciled open>disputed reconciled>closed disputed>closed",
)
HOLD_CLEANING_ORDER = declare(
    "breakbulk",
    "hold_cleaning_order",
    "scheduled,in_progress,inspected,completed,cancelled",
    "breakbulk_booking:ref:breakbulk_booking code:text:r hold_name:text:r "
    "cleaning_type:enum:sweep|wash|fumigate|degas:r cost_cents:cents "
    "scheduled_on:date",
    transitions=(
        "scheduled>in_progress scheduled>cancelled in_progress>inspected inspected>completed"
    ),
)
BREAKBULK_CLAIM = declare(
    "breakbulk",
    "breakbulk_claim",
    "filed,investigating,settled,rejected",
    "breakbulk_booking:ref:breakbulk_booking:r reference:text:r "
    "claim_type:enum:shortage|damage|delay|contamination:r "
    "claimed_cents:cents settled_cents:cents filed_on:date",
    transitions=("filed>investigating filed>rejected investigating>settled investigating>rejected"),
)

ENTITIES = (
    BREAKBULK_BOOKING,
    STOWAGE_PLAN,
    LIFT_PLAN,
    DUNNAGE_RECORD,
    LASHING_CERTIFICATE,
    BREAKBULK_TALLY,
    HOLD_CLEANING_ORDER,
    BREAKBULK_CLAIM,
)
