"""Catalogue declarations: pilotage."""

from manifestline.declarations import declare

PILOTAGE_ASSIGNMENT = declare(
    "pilotage_assignment",
    "requested,confirmed,boarded,piloting,disembarked,cancelled",
    "reference:text:r vessel_name:text:r pilot_name:text:r "
    "port_name:text:r draught_mm:mm pilotage_cents:cents pilot_on:date "
    "booking:ref:booking",
    transitions="requested>confirmed requested>cancelled "
    "confirmed>boarded confirmed>cancelled boarded>piloting "
    "piloting>disembarked",
)
PILOT_BOARDING = declare(
    "pilot_boarding",
    "scheduled,launched,alongside,boarded,aborted",
    "pilotage_assignment:ref:pilotage_assignment:r code:text:r "
    "launch_name:text:r boarding_minutes:count boarding_on:date "
    "launch_cents:cents",
    transitions="scheduled>launched scheduled>aborted launched>alongside "
    "alongside>boarded launched>aborted",
)
PILOT_EXEMPTION_CERTIFICATE = declare(
    "pilot_exemption_certificate",
    "applied,examined,granted,refused,expired",
    "pilotage_assignment:ref:pilotage_assignment:r reference:text:r "
    "master_name:text:r exam_score_bp:bp granted_on:date fee_cents:cents",
    transitions="applied>examined examined>granted examined>refused granted>expired",
)
PILOTAGE_DELAY = declare(
    "pilotage_delay",
    "reported,investigating,accepted,rejected",
    "pilotage_assignment:ref:pilotage_assignment:r reference:text:r "
    "delay_minutes:count:r "
    "cause:enum:fog|traffic|launch_breakdown|berth_not_ready:r "
    "reported_on:date charge_cents:cents",
    transitions="reported>investigating investigating>accepted investigating>rejected",
)
VESSEL_TRAFFIC_CLEARANCE = declare(
    "vessel_traffic_clearance",
    "requested,cleared,held,expired",
    "pilotage_assignment:ref:pilotage_assignment:r code:text:r "
    "channel:text:r clearance_minutes:count cleared_on:date "
    "fee_cents:cents",
    transitions="requested>cleared requested>held held>cleared cleared>expired",
)
PILOT_ROSTER_SHIFT = declare(
    "pilot_roster_shift",
    "rostered,on_call,called_out,rested",
    "pilotage_assignment:ref:pilotage_assignment:r code:text:r "
    "pilot_name:text:r shift_hours:count shift_on:date "
    "allowance_cents:cents",
    transitions="rostered>on_call on_call>called_out called_out>rested on_call>rested",
)
PILOTAGE_TARIFF_LINE = declare(
    "pilotage_tariff_line",
    "drafted,published,superseded,withdrawn",
    "pilotage_assignment:ref:pilotage_assignment:r reference:text:r "
    "vessel_class:text:r rate_cents:cents:r effective_on:date "
    "gross_tonnage_count:count",
    transitions="drafted>published published>superseded published>withdrawn",
)
PILOT_INCIDENT_REPORT = declare(
    "pilot_incident_report",
    "filed,reviewing,closed,escalated",
    "pilotage_assignment:ref:pilotage_assignment:r reference:text:r "
    "incident_kind:enum:near_miss|grounding|contact|speeding:r "
    "filed_on:date damage_cents:cents witness_count:count",
    transitions="filed>reviewing reviewing>closed reviewing>escalated escalated>closed",
)

ENTITIES = (
    PILOTAGE_ASSIGNMENT,
    PILOT_BOARDING,
    PILOT_EXEMPTION_CERTIFICATE,
    PILOTAGE_DELAY,
    VESSEL_TRAFFIC_CLEARANCE,
    PILOT_ROSTER_SHIFT,
    PILOTAGE_TARIFF_LINE,
    PILOT_INCIDENT_REPORT,
)
