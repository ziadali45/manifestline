"""Catalogue declarations: offshore_wind_logistics."""

from manifestline.declarations import declare

OFFSHORE_WIND_CAMPAIGN = declare(
    "offshore_wind_campaign",
    "booked,mobilised,installing,commissioned,demobilised,cancelled",
    "reference:text:r turbine_model:enum:vestas_v236|siemens_sg14|ge_haliade|mingyang_my18:r "
    "site_zone:enum:north_sea|baltic|atlantic|pacific:r turbine_count:count freight_cents:cents "
    "sail_on:date",
    transitions="booked>mobilised booked>cancelled mobilised>installing "
    "installing>commissioned commissioned>demobilised",
)
OFFSHORE_WIND_BLADE_LIFT = declare(
    "offshore_wind_blade_lift",
    "planned,rigged,lifted,bolted,inspected,aborted",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r "
    "crane_kind:enum:jackup_crane|sheerleg|floating_crane:r blade_length_mm:mm "
    "lift_weight_grams:grams sling_count:count lift_cents:cents lifted_on:date",
    transitions="planned>rigged rigged>lifted lifted>bolted bolted>inspected rigged>aborted",
)
OFFSHORE_WIND_NACELLE_DELIVERY = declare(
    "offshore_wind_nacelle_delivery",
    "loaded,sailed,berthed,offloaded,stored",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r deck_name:text:r "
    "nacelle_weight_grams:grams sea_fastening_count:count delivery_cents:cents berthed_on:date",
    transitions="loaded>sailed sailed>berthed berthed>offloaded offloaded>stored",
)
OFFSHORE_WIND_FOUNDATION_INSTALL = declare(
    "offshore_wind_foundation_install",
    "positioned,piled,grouted,cured,accepted,rejected",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r pile_diameter_mm:mm "
    "grout_grams:grams hammer_blow_count:count install_cents:cents piled_on:date",
    transitions="positioned>piled piled>grouted grouted>cured cured>accepted cured>rejected",
)
OFFSHORE_WIND_CREW_TRANSFER_RUN = declare(
    "offshore_wind_crew_transfer_run",
    "scheduled,boarded,underway,transferred,returned,weather_aborted",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r vessel_name:text:r "
    "passenger_count:count transfer_height_mm:mm run_cents:cents sailed_on:date",
    transitions="scheduled>boarded boarded>underway underway>transferred transferred>returned "
    "underway>weather_aborted",
)
OFFSHORE_WIND_CABLE_PULL_IN = declare(
    "offshore_wind_cable_pull_in",
    "staged,pulled,terminated,tested,energised,failed",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r cable_length_mm:mm "
    "conductor_count:count armour_wire_count:count pull_in_cents:cents pulled_on:date",
    transitions="staged>pulled pulled>terminated terminated>tested tested>energised tested>failed",
)
OFFSHORE_WIND_SCOUR_PROTECTION = declare(
    "offshore_wind_scour_protection",
    "surveyed,rock_dumped,levelled,verified",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r rock_grams:grams "
    "layer_thickness_mm:mm barge_load_count:count placement_cents:cents dumped_on:date",
    transitions="surveyed>rock_dumped rock_dumped>levelled levelled>verified",
)
OFFSHORE_WIND_WEATHER_WINDOW = declare(
    "offshore_wind_weather_window",
    "forecast,confirmed,open,closed,missed",
    "offshore_wind_campaign:ref:offshore_wind_campaign:r code:text:r "
    "limit_kind:enum:wave_height|wind_speed|visibility|current:r wave_limit_mm:mm "
    "window_hour_count:count standby_cents:cents forecast_on:date",
    transitions="forecast>confirmed confirmed>open open>closed confirmed>missed",
)
ENTITIES = (
    OFFSHORE_WIND_CAMPAIGN,
    OFFSHORE_WIND_BLADE_LIFT,
    OFFSHORE_WIND_NACELLE_DELIVERY,
    OFFSHORE_WIND_FOUNDATION_INSTALL,
    OFFSHORE_WIND_CREW_TRANSFER_RUN,
    OFFSHORE_WIND_CABLE_PULL_IN,
    OFFSHORE_WIND_SCOUR_PROTECTION,
    OFFSHORE_WIND_WEATHER_WINDOW,
)
