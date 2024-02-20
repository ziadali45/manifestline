"""Catalogue declarations: subsea_cable_logistics."""

from manifestline.declarations import declare

SUBSEA_CABLE_PROJECT = declare(
    "subsea_cable_project",
    "booked,surveyed,laying,landed,commissioned,cancelled",
    "reference:text:r cable_kind:enum:fibre_optic|hvdc|hvac|umbilical:r "
    "route_zone:enum:atlantic|pacific|mediterranean|north_sea|arctic:r segment_count:count "
    "freight_cents:cents sail_on:date",
    transitions="booked>surveyed booked>cancelled surveyed>laying laying>landed "
    "landed>commissioned",
)
SUBSEA_CABLE_ROUTE_SURVEY = declare(
    "subsea_cable_route_survey",
    "planned,sailing,surveyed,processed,approved,rejected",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r survey_vessel:text:r "
    "track_length_mm:mm sample_count:count survey_cents:cents surveyed_on:date",
    transitions="planned>sailing sailing>surveyed surveyed>processed processed>approved "
    "processed>rejected",
)
SUBSEA_CABLE_DRUM_LOAD = declare(
    "subsea_cable_drum_load",
    "staged,spooled,secured,loaded,shipped",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r "
    "drum_kind:enum:steel_drum|timber_drum|carousel:r cable_length_mm:mm drum_count:count "
    "loading_cents:cents loaded_on:date",
    transitions="staged>spooled spooled>secured secured>loaded loaded>shipped",
)
SUBSEA_CABLE_LAY_OPERATION = declare(
    "subsea_cable_lay_operation",
    "positioned,paying_out,buried,inspected,completed,aborted",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r burial_depth_mm:mm "
    "cable_weight_grams:grams joint_count:count lay_cents:cents laid_on:date",
    transitions="positioned>paying_out paying_out>buried buried>inspected inspected>completed "
    "paying_out>aborted",
)
SUBSEA_CABLE_JOINTING = declare(
    "subsea_cable_jointing",
    "prepared,stripped,spliced,tested,passed,failed",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r "
    "joint_kind:enum:factory|field|repair:r fibre_count:count splice_loss_bp:bp "
    "jointing_cents:cents jointed_on:date",
    transitions="prepared>stripped stripped>spliced spliced>tested tested>passed tested>failed",
)
SUBSEA_CABLE_SHORE_LANDING = declare(
    "subsea_cable_shore_landing",
    "prepared,pulled,anchored,terminated,accepted",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r beach_name:text:r "
    "duct_count:count pull_length_mm:mm landing_cents:cents landed_on:date",
    transitions="prepared>pulled pulled>anchored anchored>terminated terminated>accepted",
)
SUBSEA_CABLE_REPAIR_MOBILISATION = declare(
    "subsea_cable_repair_mobilisation",
    "alerted,mobilised,searching,recovered,spliced,stood_down",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r grapnel_count:count "
    "recovered_length_mm:mm repair_cents:cents mobilised_on:date",
    transitions="alerted>mobilised mobilised>searching searching>recovered recovered>spliced "
    "mobilised>stood_down",
)
SUBSEA_CABLE_ARMOUR_INSPECTION = declare(
    "subsea_cable_armour_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "subsea_cable_project:ref:subsea_cable_project:r code:text:r wire_count:count corrosion_bp:bp "
    "inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
ENTITIES = (
    SUBSEA_CABLE_PROJECT,
    SUBSEA_CABLE_ROUTE_SURVEY,
    SUBSEA_CABLE_DRUM_LOAD,
    SUBSEA_CABLE_LAY_OPERATION,
    SUBSEA_CABLE_JOINTING,
    SUBSEA_CABLE_SHORE_LANDING,
    SUBSEA_CABLE_REPAIR_MOBILISATION,
    SUBSEA_CABLE_ARMOUR_INSPECTION,
)
