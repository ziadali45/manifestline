"""Catalogue declarations: wine_spirits."""

from manifestline.declarations import declare

WINE_SHIPMENT = declare(
    "wine_spirits",
    "wine_shipment",
    "planned,packed,in_transit,delivered,held,cancelled",
    "reference:text:r shipment:ref:shipment producer_name:text:r "
    "beverage_type:enum:wine|spirits|fortified|champagne:r case_count:count:r "
    "bottle_count:count freight_cents:cents dispatch_on:date delivery_on:date",
    transitions="planned>packed planned>cancelled packed>in_transit in_transit>delivered "
    "in_transit>held held>delivered held>cancelled",
)
WINE_CASE_LOT = declare(
    "wine_spirits",
    "wine_case_lot",
    "received,stored,picked,dispatched,damaged",
    "wine_shipment:ref:wine_shipment:r code:text:r wine_name:text:r "
    "vintage_year:count case_count:count:r bottle_count:count "
    "value_cents:cents received_on:date",
    transitions="received>stored stored>picked stored>damaged picked>dispatched",
)
SPIRITS_EXCISE_RECORD = declare(
    "wine_spirits",
    "spirits_excise_record",
    "drafted,submitted,approved,rejected,closed",
    "wine_shipment:ref:wine_shipment:r code:text:r excise_office:text:r "
    "duty_cents:cents bottle_count:count:r submitted_on:date",
    transitions="drafted>submitted submitted>approved submitted>rejected approved>closed",
)
WINE_CELLAR_TEMPERATURE_CHECK = declare(
    "wine_spirits",
    "wine_cellar_temperature_check",
    "scheduled,checking,passed,failed,closed",
    "wine_shipment:ref:wine_shipment:r code:text:r cellar_name:text:r "
    "sensor_count:count:r average_celsius:text fee_cents:cents "
    "checked_on:date",
    transitions="scheduled>checking checking>passed checking>failed passed>closed failed>closed",
)
BOTTLE_BREAKAGE_CLAIM = declare(
    "wine_spirits",
    "bottle_breakage_claim",
    "raised,assessing,approved,rejected,settled",
    "wine_shipment:ref:wine_shipment:r code:text:r broken_count:count:r "
    "claim_cents:cents raised_on:date",
    transitions="raised>assessing assessing>approved assessing>rejected approved>settled",
)
WINE_LABEL_APPROVAL = declare(
    "wine_spirits",
    "wine_label_approval",
    "drafted,submitted,approved,rejected,expired",
    "wine_shipment:ref:wine_shipment:r code:text:r label_name:text:r "
    "market_country:text fee_cents:cents submitted_on:date valid_until:date",
    transitions="drafted>submitted submitted>approved submitted>rejected approved>expired",
)
SPIRITS_DUTY_STAMP_RECORD = declare(
    "wine_spirits",
    "spirits_duty_stamp_record",
    "ordered,printed,applied,verified,cancelled",
    "wine_shipment:ref:wine_shipment:r code:text:r stamp_series:text:r "
    "stamp_count:count:r cost_cents:cents ordered_on:date",
    transitions="ordered>printed ordered>cancelled printed>applied applied>verified",
)
WINE_DISTRIBUTION_ORDER = declare(
    "wine_spirits",
    "wine_distribution_order",
    "drafted,allocated,dispatched,delivered,cancelled",
    "wine_shipment:ref:wine_shipment:r code:text:r customer_name:text:r "
    "case_count:count:r order_value_cents:cents dispatch_on:date",
    transitions="drafted>allocated drafted>cancelled allocated>dispatched dispatched>delivered",
)

ENTITIES = (
    WINE_SHIPMENT,
    WINE_CASE_LOT,
    SPIRITS_EXCISE_RECORD,
    WINE_CELLAR_TEMPERATURE_CHECK,
    BOTTLE_BREAKAGE_CLAIM,
    WINE_LABEL_APPROVAL,
    SPIRITS_DUTY_STAMP_RECORD,
    WINE_DISTRIBUTION_ORDER,
)
