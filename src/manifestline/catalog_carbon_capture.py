"""Catalogue declarations: carbon_capture."""

from manifestline.declarations import declare

CO2_CAPTURE_CONSIGNMENT = declare(
    "co2_capture_consignment",
    "booked,loaded,in_transit,delivered,injected,cancelled",
    "reference:text:r "
    "source_type:enum:post_combustion|pre_combustion|oxy_fuel|direct_air:r "
    "capture_medium:enum:amine|membrane|solid_sorbent|cryogenic:r shipment_grams:grams "
    "freight_cents:cents load_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered "
    "delivered>injected",
)
CO2_PIPELINE_BOOKING = declare(
    "co2_pipeline_booking",
    "reserved,confirmed,flowing,completed,cancelled",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r "
    "pipeline_name:text:r inlet_purity_bp:bp booked_grams:grams booking_cents:cents "
    "window_on:date",
    transitions="reserved>confirmed reserved>cancelled confirmed>flowing flowing>completed",
)
CO2_PURITY_ASSAY = declare(
    "co2_purity_assay",
    "sampled,analysed,certified,rejected",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r "
    "assay_method:enum:chromatography|spectroscopy|titration:r impurity_count:count "
    "assay_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>certified analysed>rejected rejected>sampled",
)
CO2_STORAGE_INJECTION = declare(
    "co2_storage_injection",
    "scheduled,pressurised,injecting,sealed,aborted",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r well_name:text:r "
    "well_depth_mm:mm injected_grams:grams injection_cents:cents injected_on:date",
    transitions="scheduled>pressurised scheduled>aborted pressurised>injecting injecting>sealed",
)
CO2_MONITORING_SURVEY = declare(
    "co2_monitoring_survey",
    "proposed,approved,fieldwork,reported",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r "
    "survey_type:enum:seismic|gravity|soil_gas|groundwater:r sensor_count:count "
    "plume_radius_mm:mm survey_cents:cents surveyed_on:date",
    transitions="proposed>approved approved>fieldwork fieldwork>reported",
)
CO2_CREDIT_ISSUANCE = declare(
    "co2_credit_issuance",
    "applied,verified,issued,retired,refused",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r "
    "registry_name:text:r credit_count:count vintage_year:count issuance_cents:cents "
    "issued_on:date",
    transitions="applied>verified verified>issued verified>refused issued>retired",
)
CO2_LEAK_RESPONSE = declare(
    "co2_leak_response",
    "detected,contained,remediated,closed,escalated",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r "
    "severity:enum:minor|major|critical:r vented_grams:grams response_cents:cents "
    "detected_on:date",
    transitions="detected>contained detected>escalated escalated>contained "
    "contained>remediated remediated>closed",
)
CO2_COMPRESSOR_SERVICE = declare(
    "co2_compressor_service",
    "scheduled,in_progress,tested,returned,overdue",
    "co2_capture_consignment:ref:co2_capture_consignment:r code:text:r "
    "compressor_tag:text:r downtime_hours:count seal_kit_count:count service_cents:cents "
    "serviced_on:date",
    transitions="scheduled>in_progress scheduled>overdue overdue>in_progress "
    "in_progress>tested tested>returned",
)

ENTITIES = (
    CO2_CAPTURE_CONSIGNMENT,
    CO2_PIPELINE_BOOKING,
    CO2_PURITY_ASSAY,
    CO2_STORAGE_INJECTION,
    CO2_MONITORING_SURVEY,
    CO2_CREDIT_ISSUANCE,
    CO2_LEAK_RESPONSE,
    CO2_COMPRESSOR_SERVICE,
)
