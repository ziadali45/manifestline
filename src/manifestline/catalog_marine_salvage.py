"""Catalogue declarations: marine_salvage."""

from manifestline.declarations import declare

SALVAGE_CASE = declare(
    "salvage_case",
    "reported,contracted,mobilised,refloated,settled,cancelled",
    "reference:text:r vessel_name:text:r "
    "casualty_kind:enum:grounding|collision|fire|flooding|machinery:r "
    "location:text:r salved_value_cents:cents award_bp:bp "
    "reported_on:date booking:ref:booking",
    transitions="reported>contracted reported>cancelled "
    "contracted>mobilised contracted>cancelled "
    "mobilised>refloated refloated>settled",
)
SALVAGE_TUG_DEPLOYMENT = declare(
    "salvage_tug_deployment",
    "ordered,sailing,on_station,demobilised,cancelled",
    "salvage_case:ref:salvage_case:r code:text:r tug_name:text:r "
    "bollard_pull_tonnes:count day_rate_cents:cents deployed_on:date",
    transitions="ordered>sailing ordered>cancelled sailing>on_station on_station>demobilised",
)
WRECK_SURVEY = declare(
    "wreck_survey",
    "commissioned,diving,reported,accepted",
    "salvage_case:ref:salvage_case:r code:text:r surveyor:text:r "
    "depth_mm:mm visibility_mm:mm surveyed_on:date fee_cents:cents",
    transitions="commissioned>diving diving>reported reported>accepted",
)
REFLOAT_PLAN = declare(
    "refloat_plan",
    "drafted,approved,rejected,executed",
    "salvage_case:ref:salvage_case:r reference:text:r "
    "method:enum:lightering|patching|tide_window|crane_lift:r "
    "tide_window_hours:count planned_on:date estimated_cents:cents",
    transitions="drafted>approved drafted>rejected approved>executed",
)
SALVAGE_SECURITY = declare(
    "salvage_security",
    "demanded,posted,verified,released,forfeited",
    "salvage_case:ref:salvage_case:r reference:text:r "
    "security_kind:enum:bank_guarantee|cash_deposit|club_letter:r "
    "amount_cents:cents:r posted_on:date expires_on:date",
    transitions="demanded>posted posted>verified verified>released verified>forfeited",
)
POLLUTION_CONTAINMENT = declare(
    "pollution_containment",
    "deployed,booming,skimming,stood_down",
    "salvage_case:ref:salvage_case:r code:text:r boom_length_mm:mm "
    "recovered_grams:grams deployed_on:date cost_cents:cents",
    transitions="deployed>booming booming>skimming skimming>stood_down",
)
SALVAGE_AWARD_ASSESSMENT = declare(
    "salvage_award_assessment",
    "filed,heard,awarded,appealed,final",
    "salvage_case:ref:salvage_case:r reference:text:r claimed_cents:cents "
    "awarded_cents:cents hearing_on:date arbitrator:text",
    transitions="filed>heard heard>awarded awarded>appealed awarded>final appealed>final",
)
CASUALTY_CARGO_DISCHARGE = declare(
    "casualty_cargo_discharge",
    "planned,stripping,ashore,cleared",
    "salvage_case:ref:salvage_case:r container:ref:container code:text:r "
    "packages_count:count:r discharged_on:date handling_cents:cents",
    transitions="planned>stripping stripping>ashore ashore>cleared",
)

ENTITIES = (
    SALVAGE_CASE,
    SALVAGE_TUG_DEPLOYMENT,
    WRECK_SURVEY,
    REFLOAT_PLAN,
    SALVAGE_SECURITY,
    POLLUTION_CONTAINMENT,
    SALVAGE_AWARD_ASSESSMENT,
    CASUALTY_CARGO_DISCHARGE,
)
