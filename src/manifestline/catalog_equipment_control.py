"""Catalogue declarations: equipment_control."""

from manifestline.declarations import declare

# NOTE: "equipment_pool" already exists in catalog_carriers, so the pool
# entity here is named depot_equipment_pool to avoid a catalogue collision.
DEPOT_EQUIPMENT_POOL = declare(
    "equipment_control",
    "depot_equipment_pool",
    "active,full,closed",
    "code:text:r name:text:r location_code:text:r "
    "equipment_type:enum:20gp|40gp|40hc|reefer|flat_rack:r "
    "capacity_units:count:r available_units:count daily_storage_cents:cents "
    "carrier:ref:carrier",
    transitions=(
        ("active", "full"),
        ("active", "closed"),
        ("full", "active"),
        ("full", "closed"),
    ),
)
EQUIPMENT_MOVE = declare(
    "equipment_control",
    "equipment_move",
    "planned,dispatched,completed,cancelled",
    "reference:text:r depot_equipment_pool:ref:depot_equipment_pool "
    "container:ref:container container_number:text "
    "move_kind:enum:gate_out|gate_in|depot_transfer|repair_transfer:r "
    "from_location:text:r to_location:text:r planned_on:date cost_cents:cents",
    transitions=(
        ("planned", "dispatched"),
        ("planned", "cancelled"),
        ("dispatched", "completed"),
        ("dispatched", "cancelled"),
    ),
)
EMPTY_REPOSITION = declare(
    "equipment_control",
    "empty_reposition",
    "requested,approved,in_transit,arrived,cancelled",
    "reference:text:r carrier:ref:carrier "
    "equipment_type:enum:20gp|40gp|40hc|reefer|flat_rack:r quantity:count:r "
    "origin_code:text:r destination_code:text:r needed_on:date "
    "estimated_cost_cents:cents",
    transitions=(
        ("requested", "approved"),
        ("requested", "cancelled"),
        ("approved", "in_transit"),
        ("approved", "cancelled"),
        ("in_transit", "arrived"),
    ),
)
EQUIPMENT_HOLD = declare(
    "equipment_control",
    "equipment_hold",
    "placed,under_review,released,expired",
    "reference:text:r container:ref:container container_number:text:r "
    "hold_kind:enum:customs|damage|documentation|commercial:r placed_on:date:r "
    "release_due_on:date storage_cents:cents",
    transitions=(
        ("placed", "under_review"),
        ("placed", "released"),
        ("under_review", "released"),
        ("under_review", "expired"),
    ),
)
INTERCHANGE_OUT = declare(
    "equipment_control",
    "interchange_out",
    "drafted,inspected,released,rejected",
    "reference:text:r depot_equipment_pool:ref:depot_equipment_pool "
    "container:ref:container container_number:text:r booking:ref:booking "
    "released_to:text:r condition:enum:sound|damaged|dirty|reefer_fault:r "
    "out_on:date damage_cents:cents",
    transitions=(
        ("drafted", "inspected"),
        ("drafted", "rejected"),
        ("inspected", "released"),
        ("inspected", "rejected"),
    ),
)
EQUIPMENT_COUNT = declare(
    "equipment_control",
    "equipment_count",
    "scheduled,counted,reconciled,disputed",
    "reference:text:r depot_equipment_pool:ref:depot_equipment_pool:r "
    "count_on:date:r expected_units:count:r counted_units:count "
    "variance_units:count counter_name:text",
    transitions=(
        ("scheduled", "counted"),
        ("counted", "reconciled"),
        ("counted", "disputed"),
        ("disputed", "reconciled"),
    ),
)
MAINTENANCE_ORDER = declare(
    "equipment_control",
    "maintenance_order",
    "raised,approved,in_workshop,completed,cancelled",
    "reference:text:r container:ref:container container_number:text:r "
    "work_kind:enum:structural|reefer_service|cleaning|painting|floor_repair:r "
    "estimated_cents:cents:r actual_cents:cents workshop_code:text due_on:date",
    transitions=(
        ("raised", "approved"),
        ("raised", "cancelled"),
        ("approved", "in_workshop"),
        ("approved", "cancelled"),
        ("in_workshop", "completed"),
    ),
)
EQUIPMENT_RELEASE = declare(
    "equipment_control",
    "equipment_release",
    "requested,authorised,collected,expired,cancelled",
    "reference:text:r booking:ref:booking "
    "depot_equipment_pool:ref:depot_equipment_pool "
    "equipment_type:enum:20gp|40gp|40hc|reefer|flat_rack:r quantity:count:r "
    "pickup_code:text valid_until:date deposit_cents:cents",
    transitions=(
        ("requested", "authorised"),
        ("requested", "cancelled"),
        ("authorised", "collected"),
        ("authorised", "expired"),
        ("authorised", "cancelled"),
    ),
)

ENTITIES = (
    DEPOT_EQUIPMENT_POOL,
    EQUIPMENT_MOVE,
    EMPTY_REPOSITION,
    EQUIPMENT_HOLD,
    INTERCHANGE_OUT,
    EQUIPMENT_COUNT,
    MAINTENANCE_ORDER,
    EQUIPMENT_RELEASE,
)
