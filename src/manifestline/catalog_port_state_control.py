"""Catalogue declarations: port_state_control."""

from manifestline.declarations import declare

PORT_STATE_INSPECTION = declare(
    "port_state_inspection",
    "scheduled,boarded,inspected,cleared,detained,cancelled",
    "reference:text:r regime:enum:paris_mou|tokyo_mou|uscg|indian_ocean|black_sea:r "
    "vessel_kind:enum:bulk_carrier|tanker|container|general_cargo|passenger:r "
    "inspector_count:count freight_cents:cents inspected_on:date",
    transitions="scheduled>boarded scheduled>cancelled boarded>inspected inspected>cleared "
    "inspected>detained detained>inspected",
)
PORT_STATE_DEFICIENCY = declare(
    "port_state_deficiency",
    "recorded,notified,rectified,verified,waived",
    "port_state_inspection:ref:port_state_inspection:r code:text:r "
    "category:enum:hull|machinery|navigation|fire_safety|pollution|crew:r detainable:bool "
    "item_count:count rectification_cents:cents found_on:date",
    transitions="recorded>notified notified>rectified rectified>verified notified>waived",
)
PORT_STATE_DETENTION_ORDER = declare(
    "port_state_detention_order",
    "issued,served,appealed,upheld,lifted",
    "port_state_inspection:ref:port_state_inspection:r code:text:r "
    "ground:enum:hull_integrity|fire_safety|pollution|crew_welfare|navigation:r "
    "berth_name:text:r detention_days:count detention_cents:cents issued_on:date",
    transitions="issued>served served>appealed served>lifted appealed>upheld appealed>lifted "
    "upheld>lifted",
)
PORT_STATE_RECTIFICATION = declare(
    "port_state_rectification",
    "planned,in_progress,completed,verified,rejected",
    "port_state_inspection:ref:port_state_inspection:r code:text:r contractor_name:text:r "
    "crew_count:count parts_grams:grams repair_cents:cents completed_on:date",
    transitions="planned>in_progress in_progress>completed completed>verified "
    "completed>rejected rejected>in_progress",
)
PORT_STATE_REINSPECTION = declare(
    "port_state_reinspection",
    "scheduled,attended,passed,failed",
    "port_state_inspection:ref:port_state_inspection:r code:text:r "
    "scope:enum:full|partial|detention_followup:r check_count:count fee_cents:cents "
    "reinspected_on:date",
    transitions="scheduled>attended attended>passed attended>failed failed>scheduled",
)
PORT_STATE_APPEAL = declare(
    "port_state_appeal",
    "filed,heard,upheld,dismissed,withdrawn",
    "port_state_inspection:ref:port_state_inspection:r code:text:r appellant_name:text:r "
    "grounds:enum:procedural|technical|proportionality:r hearing_count:count "
    "legal_cents:cents filed_on:date",
    transitions="filed>heard filed>withdrawn heard>upheld heard>dismissed",
)
PORT_STATE_TARGETING_PROFILE = declare(
    "port_state_targeting_profile",
    "drafted,scored,published,expired",
    "port_state_inspection:ref:port_state_inspection:r code:text:r "
    "risk:enum:low|standard|high:r targeting_score_bp:bp prior_deficiency_count:count "
    "assessment_cents:cents assessed_on:date",
    transitions="drafted>scored scored>published published>expired",
)
PORT_STATE_CERTIFICATE_CHECK = declare(
    "port_state_certificate_check",
    "requested,checked,accepted,rejected",
    "port_state_inspection:ref:port_state_inspection:r code:text:r "
    "certificate_kind:enum:safety_management|load_line|marpol|crew_competency|radio:r "
    "page_count:count certificate_valid:bool check_cents:cents checked_on:date",
    transitions="requested>checked checked>accepted checked>rejected",
)
ENTITIES = (
    PORT_STATE_INSPECTION,
    PORT_STATE_DEFICIENCY,
    PORT_STATE_DETENTION_ORDER,
    PORT_STATE_RECTIFICATION,
    PORT_STATE_REINSPECTION,
    PORT_STATE_APPEAL,
    PORT_STATE_TARGETING_PROFILE,
    PORT_STATE_CERTIFICATE_CHECK,
)
