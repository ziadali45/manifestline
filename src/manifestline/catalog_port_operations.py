"""Catalogue declarations: port_operations."""

from manifestline.declarations import declare

TERMINAL_CALL = declare(
    "port_operations",
    "terminal_call",
    "scheduled,berthed,working,departed,cancelled",
    "reference:text:r carrier:ref:carrier vessel_name:text:r terminal:text:r "
    "eta_on:date etd_on:date moves:count call_cents:cents",
    transitions=(
        ("scheduled", "berthed"),
        ("scheduled", "cancelled"),
        ("berthed", "working"),
        ("working", "departed"),
    ),
)
BERTH_WINDOW = declare(
    "port_operations",
    "berth_window",
    "requested,allocated,occupied,released,cancelled",
    "terminal_call:ref:terminal_call:r code:text:r berth_name:text:r "
    "window_on:date:r length_mm:mm fee_cents:cents",
    transitions=(
        ("requested", "allocated"),
        ("requested", "cancelled"),
        ("allocated", "occupied"),
        ("occupied", "released"),
    ),
)
STEVEDORE_ORDER = declare(
    "port_operations",
    "stevedore_order",
    "ordered,gang_assigned,working,completed,cancelled",
    "terminal_call:ref:terminal_call:r reference:text:r gang_size:count:r "
    "shift:enum:day|night|weekend:r moves:count labour_cents:cents "
    "ordered_on:date",
    transitions=(
        ("ordered", "gang_assigned"),
        ("ordered", "cancelled"),
        ("gang_assigned", "working"),
        ("working", "completed"),
    ),
)
TERMINAL_CHARGE = declare(
    "port_operations",
    "terminal_charge",
    "raised,invoiced,paid,disputed",
    "terminal_call:ref:terminal_call:r reference:text:r "
    "charge_type:enum:thc|storage|reefer_plug|shifting|lashing:r "
    "amount_cents:cents:r units:count charged_on:date",
    transitions=(
        ("raised", "invoiced"),
        ("invoiced", "paid"),
        ("invoiced", "disputed"),
        ("disputed", "paid"),
    ),
)
GATE_PASS = declare(
    "port_operations",
    "gate_pass",
    "issued,used,expired,revoked",
    "reference:text:r container:ref:container terminal:text:r "
    "driver_name:text valid_on:date:r visits:count fee_cents:cents",
    transitions=(
        ("issued", "used"),
        ("issued", "expired"),
        ("issued", "revoked"),
    ),
)
VESSEL_ARRIVAL = declare(
    "port_operations",
    "vessel_arrival",
    "expected,arrived,berthed,departed,diverted",
    "reference:text:r vessel_name:text:r voyage_number:text:r terminal:text:r "
    "arrived_on:date draft_mm:mm pilot_cents:cents",
    transitions=(
        ("expected", "arrived"),
        ("expected", "diverted"),
        ("arrived", "berthed"),
        ("berthed", "departed"),
    ),
)
DISCHARGE_LIST = declare(
    "port_operations",
    "discharge_list",
    "draft,confirmed,discharging,completed,short_landed",
    "terminal_call:ref:terminal_call:r reference:text:r containers:count:r "
    "gross_grams:grams handling_cents:cents discharge_on:date",
    transitions=(
        ("draft", "confirmed"),
        ("confirmed", "discharging"),
        ("discharging", "completed"),
        ("discharging", "short_landed"),
    ),
)
LOAD_LIST = declare(
    "port_operations",
    "load_list",
    "draft,confirmed,loading,completed,rolled",
    "terminal_call:ref:terminal_call:r reference:text:r containers:count:r "
    "gross_grams:grams handling_cents:cents rolled_count:count load_on:date",
    transitions=(
        ("draft", "confirmed"),
        ("confirmed", "loading"),
        ("loading", "completed"),
        ("loading", "rolled"),
        ("rolled", "confirmed"),
    ),
)

ENTITIES = (
    TERMINAL_CALL,
    BERTH_WINDOW,
    STEVEDORE_ORDER,
    TERMINAL_CHARGE,
    GATE_PASS,
    VESSEL_ARRIVAL,
    DISCHARGE_LIST,
    LOAD_LIST,
)
