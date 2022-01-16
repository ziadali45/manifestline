"""Catalogue declarations: reefer."""

from manifestline.declarations import declare

REEFER_BOOKING = declare(
    "reefer",
    "reefer_booking",
    "requested,confirmed,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "commodity:text:r setpoint_celsius:text:r ventilation_cbm_per_hour:count "
    "humidity_bp:bp freight_cents:cents load_on:date",
    transitions=(
        ("requested", "confirmed"),
        ("requested", "cancelled"),
        ("confirmed", "in_transit"),
        ("confirmed", "cancelled"),
        ("in_transit", "delivered"),
    ),
)
TEMPERATURE_LOG = declare(
    "reefer",
    "temperature_log",
    "recorded,reviewed,flagged,closed",
    "reefer_booking:ref:reefer_booking:r recorded_on:date:r "
    "supply_celsius:text:r return_celsius:text deviation_tenths:count "
    "probe_count:count",
    transitions=(
        ("recorded", "reviewed"),
        ("recorded", "flagged"),
        ("reviewed", "closed"),
        ("flagged", "closed"),
    ),
)
PRECOOL_RECORD = declare(
    "reefer",
    "precool_record",
    "scheduled,cooling,reached_target,failed",
    "reefer_booking:ref:reefer_booking:r code:text:r target_celsius:text:r "
    "started_on:date duration_minutes:count energy_kwh:count cost_cents:cents",
    transitions=(
        ("scheduled", "cooling"),
        ("cooling", "reached_target"),
        ("cooling", "failed"),
    ),
)
REEFER_ALARM = declare(
    "reefer",
    "reefer_alarm",
    "raised,acknowledged,escalated,cleared",
    "reefer_booking:ref:reefer_booking:r code:text:r "
    "alarm_type:enum:high_temp|low_temp|power_loss|door_open|sensor_fault:r "
    "severity:enum:minor|major|critical:r raised_on:date "
    "response_minutes:count repair_cents:cents",
    transitions=(
        ("raised", "acknowledged"),
        ("raised", "escalated"),
        ("acknowledged", "cleared"),
        ("escalated", "cleared"),
    ),
)
SETPOINT_CHANGE = declare(
    "reefer",
    "setpoint_change",
    "requested,approved,rejected,applied",
    "reefer_booking:ref:reefer_booking:r reference:text:r "
    "old_setpoint_celsius:text:r new_setpoint_celsius:text:r reason:text "
    "requested_on:date handling_cents:cents",
    transitions=(
        ("requested", "approved"),
        ("requested", "rejected"),
        ("approved", "applied"),
    ),
)
COLD_CHAIN_BREACH = declare(
    "reefer",
    "cold_chain_breach",
    "detected,investigating,claim_raised,closed,dismissed",
    "reefer_booking:ref:reefer_booking:r reference:text:r "
    "excursion_minutes:count:r max_deviation_tenths:count "
    "affected_pallets:count cargo_value_cents:cents detected_on:date",
    transitions=(
        ("detected", "investigating"),
        ("detected", "dismissed"),
        ("investigating", "claim_raised"),
        ("investigating", "closed"),
        ("claim_raised", "closed"),
    ),
)
REEFER_INSPECTION = declare(
    "reefer",
    "reefer_inspection",
    "scheduled,passed,failed,rectified",
    "reefer_booking:ref:reefer_booking container:ref:container code:text:r "
    "inspected_on:date:r inspector:text:r defect_count:count fee_cents:cents "
    "next_due_on:date",
    transitions=(
        ("scheduled", "passed"),
        ("scheduled", "failed"),
        ("failed", "rectified"),
        ("rectified", "passed"),
    ),
)
GENSET_ASSIGNMENT = declare(
    "reefer",
    "genset_assignment",
    "reserved,mounted,running,returned,cancelled",
    "reefer_booking:ref:reefer_booking:r code:text:r genset_serial:text:r "
    "fuel_litres:count hire_cents:cents mounted_on:date returned_on:date",
    transitions=(
        ("reserved", "mounted"),
        ("reserved", "cancelled"),
        ("mounted", "running"),
        ("running", "returned"),
    ),
)

ENTITIES = (
    REEFER_BOOKING,
    TEMPERATURE_LOG,
    PRECOOL_RECORD,
    REEFER_ALARM,
    SETPOINT_CHANGE,
    COLD_CHAIN_BREACH,
    REEFER_INSPECTION,
    GENSET_ASSIGNMENT,
)
