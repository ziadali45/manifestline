"""Catalogue declarations: fertilizer_logistics."""

from manifestline.declarations import declare

FERTILIZER_CONSIGNMENT = declare(
    "fertilizer_consignment",
    "booked,blended,bagged,in_transit,delivered,cancelled",
    "reference:text:r product_kind:enum:urea|dap|npk|potash|phosphate:r "
    "form:enum:granular|prilled|liquid|powder:r load_grams:grams freight_cents:cents "
    "ship_on:date",
    transitions="booked>blended booked>cancelled blended>bagged bagged>in_transit "
    "in_transit>delivered",
)
FERTILIZER_BLENDING_RUN = declare(
    "fertilizer_blending_run",
    "queued,blended,tested,released,rejected",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r nutrient_bp:bp "
    "batch_grams:grams blending_cents:cents blended_on:date",
    transitions="queued>blended blended>tested tested>released tested>rejected",
)
FERTILIZER_BAGGING_LINE = declare(
    "fertilizer_bagging_line",
    "planned,running,paused,completed",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r bag_count:count "
    "bag_weight_grams:grams seal_failure_bp:bp bagging_cents:cents bagged_on:date",
    transitions="planned>running running>paused paused>running running>completed",
)
FERTILIZER_SILO_ALLOCATION = declare(
    "fertilizer_silo_allocation",
    "reserved,filling,stored,discharging,emptied",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r silo_name:text:r "
    "allocated_grams:grams moisture_bp:bp allocation_cents:cents allocated_on:date",
    transitions="reserved>filling filling>stored stored>discharging discharging>emptied",
)
FERTILIZER_NUTRIENT_ASSAY = declare(
    "fertilizer_nutrient_assay",
    "sampled,analysed,certified,rejected",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r "
    "method:enum:titration|spectroscopy|chromatography:r nitrogen_bp:bp sample_count:count "
    "assay_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>certified analysed>rejected",
)
FERTILIZER_CAKING_TREATMENT = declare(
    "fertilizer_caking_treatment",
    "planned,sprayed,cured,verified,failed",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r "
    "coating_kind:enum:oil|amine|polymer|wax:r dosage_bp:bp treated_grams:grams "
    "treatment_cents:cents treated_on:date",
    transitions="planned>sprayed sprayed>cured cured>verified cured>failed failed>sprayed",
)
FERTILIZER_HAZARD_LABEL_BATCH = declare(
    "fertilizer_hazard_label_batch",
    "drafted,printed,applied,verified",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r "
    "hazard_class:enum:oxidiser|corrosive|environmental|none:r label_count:count "
    "language_count:count ghs_compliant:bool label_cents:cents printed_on:date",
    transitions="drafted>printed printed>applied applied>verified",
)
FERTILIZER_SPREADER_DELIVERY = declare(
    "fertilizer_spreader_delivery",
    "planned,routed,delivered,calibrated,invoiced",
    "fertilizer_consignment:ref:fertilizer_consignment:r code:text:r farm_name:text:r "
    "delivered_grams:grams spread_width_mm:mm delivery_cents:cents delivered_on:date",
    transitions="planned>routed routed>delivered delivered>calibrated calibrated>invoiced",
)
ENTITIES = (
    FERTILIZER_CONSIGNMENT,
    FERTILIZER_BLENDING_RUN,
    FERTILIZER_BAGGING_LINE,
    FERTILIZER_SILO_ALLOCATION,
    FERTILIZER_NUTRIENT_ASSAY,
    FERTILIZER_CAKING_TREATMENT,
    FERTILIZER_HAZARD_LABEL_BATCH,
    FERTILIZER_SPREADER_DELIVERY,
)
