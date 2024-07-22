"""Catalogue declarations: oil_spill_response."""

from manifestline.declarations import declare

OIL_SPILL_INCIDENT = declare(
    "oil_spill_incident",
    "reported,contained,recovering,cleaned,closed,cancelled",
    "reference:text:r oil_kind:enum:crude|fuel_oil|diesel|lubricant|bunker:r "
    "source:enum:vessel|terminal|pipeline|offshore_platform:r spill_grams:grams "
    "freight_cents:cents reported_on:date",
    transitions="reported>contained reported>cancelled contained>recovering "
    "recovering>cleaned cleaned>closed",
)
OIL_SPILL_BOOM_DEPLOYMENT = declare(
    "oil_spill_boom_deployment",
    "planned,deployed,anchored,recovered,damaged",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r "
    "boom_kind:enum:harbour|offshore|river|fire_resistant:r boom_length_mm:mm "
    "section_count:count deployment_cents:cents deployed_on:date",
    transitions="planned>deployed deployed>anchored anchored>recovered deployed>damaged "
    "damaged>recovered",
)
OIL_SPILL_SKIMMER_RUN = declare(
    "oil_spill_skimmer_run",
    "scheduled,skimming,offloaded,completed,aborted",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r "
    "skimmer_kind:enum:weir|oleophilic|vacuum|belt:r recovered_grams:grams recovery_bp:bp "
    "run_cents:cents run_on:date",
    transitions="scheduled>skimming skimming>offloaded offloaded>completed skimming>aborted",
)
OIL_SPILL_DISPERSANT_APPLICATION = declare(
    "oil_spill_dispersant_application",
    "approved,sprayed,monitored,closed,rejected",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r product_name:text:r "
    "dispersant_grams:grams coverage_bp:bp sortie_count:count application_cents:cents "
    "applied_on:date",
    transitions="approved>sprayed approved>rejected sprayed>monitored monitored>closed",
)
OIL_SPILL_SHORELINE_SURVEY = declare(
    "oil_spill_shoreline_survey",
    "planned,surveyed,graded,cleared",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r "
    "shoreline_kind:enum:sand|rock|marsh|mangrove|seawall:r oiled_length_mm:mm "
    "sample_count:count survey_cents:cents surveyed_on:date",
    transitions="planned>surveyed surveyed>graded graded>cleared",
)
OIL_SPILL_WILDLIFE_RESCUE = declare(
    "oil_spill_wildlife_rescue",
    "reported,captured,cleaned,released,died",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r "
    "species_group:enum:seabird|marine_mammal|turtle|fish:r animal_count:count "
    "released_count:count rescue_cents:cents rescued_on:date",
    transitions="reported>captured captured>cleaned cleaned>released captured>died",
)
OIL_SPILL_WASTE_DISPOSAL = declare(
    "oil_spill_waste_disposal",
    "collected,manifested,transported,disposed,rejected",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r "
    "waste_kind:enum:oiled_sand|absorbent|liquid_oil|debris:r waste_grams:grams "
    "load_count:count disposal_cents:cents disposed_on:date",
    transitions="collected>manifested manifested>transported transported>disposed "
    "manifested>rejected",
)
OIL_SPILL_CLAIM = declare(
    "oil_spill_claim",
    "filed,assessed,approved,paid,rejected",
    "oil_spill_incident:ref:oil_spill_incident:r code:text:r claimant_name:text:r "
    "claim_kind:enum:cleanup|fisheries|tourism|property|environmental:r "
    "evidence_count:count claimed_cents:cents filed_on:date",
    transitions="filed>assessed assessed>approved assessed>rejected approved>paid",
)
ENTITIES = (
    OIL_SPILL_INCIDENT,
    OIL_SPILL_BOOM_DEPLOYMENT,
    OIL_SPILL_SKIMMER_RUN,
    OIL_SPILL_DISPERSANT_APPLICATION,
    OIL_SPILL_SHORELINE_SURVEY,
    OIL_SPILL_WILDLIFE_RESCUE,
    OIL_SPILL_WASTE_DISPOSAL,
    OIL_SPILL_CLAIM,
)
