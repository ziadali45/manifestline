"""Catalogue declarations: organ_transport_logistics."""

from manifestline.declarations import declare

ORGAN_TRANSPORT_CONSIGNMENT = declare(
    "organ_transport_consignment",
    "allocated,packed,shipped,delivered,cancelled",
    "reference:text:r organ_kind:enum:kidney|liver|heart|lung|pancreas:r "
    "pack_kind:enum:perfusion_device|cold_storage_box|hypothermic_shipper|organ_transport_case:r "
    "case_count:count freight_cents:cents ship_on:date",
    transitions="allocated>packed allocated>cancelled packed>shipped shipped>delivered",
)
ORGAN_TRANSPORT_DONOR_REFERRAL_LOT = declare(
    "organ_transport_donor_referral_lot",
    "referred,assessed,accepted,rejected",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r hospital_name:text:r case_count:count organ_grams:grams "
    "referral_cents:cents referred_on:date",
    transitions="referred>assessed referred>rejected assessed>accepted accepted>rejected",
)
ORGAN_TRANSPORT_PERFUSION_RUN = declare(
    "organ_transport_perfusion_run",
    "primed,perfusing,stabilised,completed,failed",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r device_name:text:r pump_count:count perfusate_grams:grams "
    "flow_bp:bp perfusion_cents:cents started_on:date",
    transitions="primed>perfusing perfusing>stabilised stabilised>completed "
    "perfusing>failed failed>primed",
)
ORGAN_TRANSPORT_VIABILITY_ASSAY = declare(
    "organ_transport_viability_assay",
    "sampled,analysed,passed,failed,retested",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r viability_bp:bp lactate_bp:bp sample_count:count "
    "assay_cents:cents assayed_on:date",
    transitions="sampled>analysed analysed>passed analysed>failed "
    "failed>retested retested>passed retested>failed",
)
ORGAN_TRANSPORT_PRESERVATION_RUN = declare(
    "organ_transport_preservation_run",
    "queued,flushing,cooling,sealing,failed",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r "
    "preservation_kind:enum:static_cold|hypothermic_perfusion|"
    "normothermic_perfusion|oxygenated_perfusion:r "
    "circuit_count:count preserved_grams:grams preservation_cents:cents "
    "preserved_on:date",
    transitions="queued>flushing flushing>cooling cooling>sealing flushing>failed failed>queued",
)
ORGAN_TRANSPORT_TRANSPLANT_CERTIFICATE = declare(
    "organ_transport_transplant_certificate",
    "drafted,declared,verified,rejected",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r "
    "certificate_kind:enum:donor_consent|allocation|import_permit|traceability:r "
    "hospital_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
ORGAN_TRANSPORT_THEATRE_RECEIPT = declare(
    "organ_transport_theatre_receipt",
    "expected,received,stored,released,compromised",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r theatre_name:text:r case_count:count stored_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>compromised",
)
ORGAN_TRANSPORT_CASE_PACKING_ORDER = declare(
    "organ_transport_case_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "organ_transport_consignment:ref:organ_transport_consignment:r "
    "code:text:r case_count:count packed_grams:grams packing_cents:cents "
    "ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
