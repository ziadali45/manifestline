"""Catalogue declarations: retail_seasonal."""

from manifestline.declarations import declare

SEASONAL_RETAIL_CONSIGNMENT = declare(
    "seasonal_retail_consignment",
    "planned,produced,shipped,launched,cleared,cancelled",
    "reference:text:r "
    "season:enum:spring|summer|back_to_school|halloween|christmas|easter:r "
    "channel:enum:stores|online|marketplace|wholesale:r carton_count:count "
    "freight_cents:cents launch_on:date",
    transitions="planned>produced planned>cancelled produced>shipped shipped>launched "
    "launched>cleared",
)
SEASONAL_STORE_ALLOCATION = declare(
    "seasonal_store_allocation",
    "drafted,allocated,dispatched,received,returned",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "region_name:text:r allocated_cartons:count allocation_cents:cents allocated_on:date",
    transitions="drafted>allocated allocated>dispatched dispatched>received received>returned",
)
SEASONAL_DISPLAY_UNIT = declare(
    "seasonal_display_unit",
    "designed,approved,installed,removed,stored",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "display_type:enum:gondola_end|window|floor_stand|counter:r store_count:count "
    "display_cents:cents installed_on:date",
    transitions="designed>approved approved>installed installed>removed removed>stored",
)
SEASONAL_MARKDOWN_PLAN = declare(
    "seasonal_markdown_plan",
    "proposed,approved,live,ended,cancelled",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "trigger:enum:sell_through|end_of_season|overstock|damaged:r markdown_bp:bp "
    "markdown_cents:cents starts_on:date",
    transitions="proposed>approved proposed>cancelled approved>live live>ended",
)
SEASONAL_POP_UP_SITE = declare(
    "seasonal_pop_up_site",
    "scouted,leased,fitted,trading,closed",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "site_name:text:r trading_days:count rent_cents:cents opens_on:date",
    transitions="scouted>leased leased>fitted fitted>trading trading>closed",
)
SEASONAL_RETURNS_BATCH = declare(
    "seasonal_returns_batch",
    "booked,received,graded,restocked,liquidated",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "return_reason:enum:unsold|damaged|faulty|customer_return:r returned_units:count "
    "handling_cents:cents returned_on:date",
    transitions="booked>received received>graded graded>restocked graded>liquidated",
)
SEASONAL_STAFFING_ROTA = declare(
    "seasonal_staffing_rota",
    "drafted,published,active,completed,cancelled",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "store_name:text:r seasonal_hires:count training_hours:count rota_cents:cents "
    "starts_on:date",
    transitions="drafted>published drafted>cancelled published>active active>completed",
)
SEASONAL_PACKAGING_RUN = declare(
    "seasonal_packaging_run",
    "briefed,proofed,printing,packed,delivered",
    "seasonal_retail_consignment:ref:seasonal_retail_consignment:r code:text:r "
    "pack_format:enum:gift_set|multipack|sleeve|tin:r pack_count:count "
    "packaging_cents:cents packed_on:date",
    transitions="briefed>proofed proofed>printing printing>packed packed>delivered",
)

ENTITIES = (
    SEASONAL_RETAIL_CONSIGNMENT,
    SEASONAL_STORE_ALLOCATION,
    SEASONAL_DISPLAY_UNIT,
    SEASONAL_MARKDOWN_PLAN,
    SEASONAL_POP_UP_SITE,
    SEASONAL_RETURNS_BATCH,
    SEASONAL_STAFFING_ROTA,
    SEASONAL_PACKAGING_RUN,
)
