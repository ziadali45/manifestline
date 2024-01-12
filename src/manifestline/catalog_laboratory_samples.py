"""Catalogue declarations: laboratory_samples."""

from manifestline.declarations import declare

LAB_SAMPLE_CONSIGNMENT = declare(
    "lab_sample_consignment",
    "booked,collected,in_transit,received,archived,cancelled",
    "reference:text:r sample_type:enum:blood|tissue|water|soil|food|pharmaceutical:r "
    "hazard_class:enum:none|biohazard|chemical|radioactive:r vial_count:count "
    "freight_cents:cents dispatch_on:date",
    transitions="booked>collected booked>cancelled collected>in_transit "
    "in_transit>received received>archived",
)
LAB_ACCESSION_RECORD = declare(
    "lab_accession_record",
    "received,checked,accessioned,queried,rejected",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r bench_name:text:r "
    "aliquot_count:count accession_cents:cents accessioned_on:date",
    transitions="received>checked checked>accessioned checked>queried queried>checked "
    "checked>rejected",
)
LAB_ASSAY_RUN = declare(
    "lab_assay_run",
    "queued,prepared,running,reported,failed",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r "
    "assay_type:enum:pcr|elisa|culture|chromatography|spectrometry:r "
    "replicate_count:count assay_cents:cents run_on:date",
    transitions="queued>prepared prepared>running running>reported running>failed failed>queued",
)
LAB_COLD_CHAIN_LOG = declare(
    "lab_cold_chain_log",
    "armed,recording,downloaded,reviewed,breached",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r logger_tag:text:r "
    "excursion_minutes:count cold_chain_cents:cents logged_on:date",
    transitions="armed>recording recording>downloaded recording>breached "
    "breached>downloaded downloaded>reviewed",
)
LAB_REAGENT_LOT = declare(
    "lab_reagent_lot",
    "ordered,received,in_use,depleted,quarantined",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r reagent_name:text:r "
    "lot_grams:grams reagent_cents:cents expires_on:date",
    transitions="ordered>received received>in_use received>quarantined "
    "quarantined>received in_use>depleted",
)
LAB_CUSTODY_HANDOVER = declare(
    "lab_custody_handover",
    "prepared,signed,collected,delivered,disputed",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r courier_name:text:r "
    "seal_count:count handover_cents:cents handed_on:date",
    transitions="prepared>signed signed>collected collected>delivered delivered>disputed",
)
LAB_RETENTION_DISPOSAL = declare(
    "lab_retention_disposal",
    "retained,due,disposed,extended,overdue",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r "
    "disposal_method:enum:incineration|autoclave|chemical_neutralisation|return:r "
    "retained_days:count disposal_cents:cents disposed_on:date",
    transitions="retained>due retained>extended extended>due due>disposed due>overdue "
    "overdue>disposed",
)
LAB_RESULT_REPORT = declare(
    "lab_result_report",
    "drafted,reviewed,authorised,issued,amended",
    "lab_sample_consignment:ref:lab_sample_consignment:r code:text:r "
    "reporting_scientist:text:r finding_count:count report_cents:cents issued_on:date",
    transitions="drafted>reviewed reviewed>authorised authorised>issued issued>amended",
)

ENTITIES = (
    LAB_SAMPLE_CONSIGNMENT,
    LAB_ACCESSION_RECORD,
    LAB_ASSAY_RUN,
    LAB_COLD_CHAIN_LOG,
    LAB_REAGENT_LOT,
    LAB_CUSTODY_HANDOVER,
    LAB_RETENTION_DISPOSAL,
    LAB_RESULT_REPORT,
)
