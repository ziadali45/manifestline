"""Catalogue declarations: satellite_freight."""

from manifestline.declarations import declare

SATELLITE_CONSIGNMENT = declare(
    "satellite_consignment",
    "booked,cleanroom_packed,shipped,at_launch_site,launched,cancelled",
    "reference:text:r mission_class:enum:leo|meo|geo|deep_space:r "
    "payload_kind:enum:satellite|adapter|propellant|ground_support|spare_bus:r "
    "module_count:count freight_cents:cents ship_on:date",
    transitions="booked>cleanroom_packed booked>cancelled cleanroom_packed>shipped "
    "shipped>at_launch_site at_launch_site>launched",
)
SATELLITE_CLEANROOM_PACK = declare(
    "satellite_cleanroom_pack",
    "prepared,purged,sealed,opened",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "cleanliness:enum:iso5|iso6|iso7|iso8:r bag_count:count humidity_bp:bp "
    "pack_cents:cents sealed_on:date",
    transitions="prepared>purged purged>sealed sealed>opened",
)
SATELLITE_SHOCK_LOGGER = declare(
    "satellite_shock_logger",
    "armed,recording,downloaded,reviewed,archived",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "logger_position:text:r sample_count:count alarm_count:count logger_cents:cents "
    "armed_on:date",
    transitions="armed>recording recording>downloaded downloaded>reviewed reviewed>archived",
)
SATELLITE_PROPELLANT_DRUM = declare(
    "satellite_propellant_drum",
    "ordered,filled,certified,delivered,returned",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "propellant:enum:hydrazine|xenon|krypton|helium|nitrogen:r drum_count:count "
    "drum_weight_grams:grams propellant_cents:cents certified_on:date",
    transitions="ordered>filled filled>certified certified>delivered delivered>returned",
)
SATELLITE_GROUND_KIT = declare(
    "satellite_ground_kit",
    "staged,tested,shipped,installed,commissioned",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "kit_kind:enum:antenna|modem|telemetry|power|rack:r antenna_diameter_mm:mm "
    "crate_count:count kit_cents:cents installed_on:date",
    transitions="staged>tested tested>shipped shipped>installed installed>commissioned",
)
SATELLITE_LAUNCH_SLOT = declare(
    "satellite_launch_slot",
    "requested,confirmed,manifested,flown,released",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "vehicle:enum:small_lift|medium_lift|heavy_lift|rideshare:r mass_grams:grams "
    "fairing_diameter_mm:mm slot_cents:cents launch_on:date",
    transitions="requested>confirmed confirmed>manifested manifested>flown flown>released",
)
SATELLITE_THERMAL_COVER = declare(
    "satellite_thermal_cover",
    "cut,fitted,inspected,removed,stored",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "material:enum:mli|kapton|beta_cloth|foam:r panel_count:count thickness_mm:mm "
    "cover_cents:cents fitted_on:date",
    transitions="cut>fitted fitted>inspected inspected>removed removed>stored",
)
SATELLITE_RECOVERY_PLAN = declare(
    "satellite_recovery_plan",
    "drafted,approved,exercised,closed",
    "satellite_consignment:ref:satellite_consignment:r code:text:r "
    "scenario:enum:launch_abort|pad_incident|transport_accident|weather_delay:r "
    "crew_count:count response_minutes:count plan_cents:cents exercised_on:date",
    transitions="drafted>approved approved>exercised exercised>closed",
)
ENTITIES = (
    SATELLITE_CONSIGNMENT,
    SATELLITE_CLEANROOM_PACK,
    SATELLITE_SHOCK_LOGGER,
    SATELLITE_PROPELLANT_DRUM,
    SATELLITE_GROUND_KIT,
    SATELLITE_LAUNCH_SLOT,
    SATELLITE_THERMAL_COVER,
    SATELLITE_RECOVERY_PLAN,
)
