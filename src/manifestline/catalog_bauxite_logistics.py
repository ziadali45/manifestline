"""Catalogue declarations: bauxite_logistics."""

from manifestline.declarations import declare

BAUXITE_CONSIGNMENT = declare(
    "bauxite_consignment",
    "contracted,washed,shipped,delivered,cancelled",
    "reference:text:r "
    "ore_kind:enum:gibbsitic|boehmitic|diasporic|lateritic:r "
    "load_kind:enum:bulk_vessel|barge|unit_train|truck_convoy:r "
    "barge_count:count freight_cents:cents ship_on:date",
    transitions="contracted>washed contracted>cancelled washed>shipped shipped>delivered",
)
BAUXITE_MINE_LOT = declare(
    "bauxite_mine_lot",
    "received,graded,accepted,rejected",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "pit_name:text:r barge_count:count ore_grams:grams ore_cents:cents "
    "received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
BAUXITE_WASHING_RUN = declare(
    "bauxite_washing_run",
    "queued,washing,scrubbed,dewatered,failed",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "washer_name:text:r washer_count:count washed_grams:grams "
    "washing_cents:cents washed_on:date",
    transitions="queued>washing washing>scrubbed scrubbed>dewatered washing>failed failed>queued",
)
BAUXITE_ALUMINA_ASSAY = declare(
    "bauxite_alumina_assay",
    "sampled,assayed,passed,failed,retested",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "available_alumina_bp:bp reactive_silica_bp:bp sample_count:count "
    "assay_cents:cents assayed_on:date",
    transitions=(
        "sampled>assayed assayed>passed assayed>failed failed>retested "
        "retested>passed retested>failed"
    ),
)
BAUXITE_BENEFICIATION_RUN = declare(
    "bauxite_beneficiation_run",
    "planned,beneficiating,classified,ready,failed",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "process_kind:enum:wet_screening|hydrocyclone|attrition_scrubbing|jigging:r "
    "cyclone_count:count beneficiated_grams:grams beneficiation_cents:cents "
    "processed_on:date",
    transitions=(
        "planned>beneficiating beneficiating>classified classified>ready "
        "beneficiating>failed failed>planned"
    ),
)
BAUXITE_EXPORT_CERTIFICATE = declare(
    "bauxite_export_certificate",
    "drafted,declared,verified,rejected",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "certificate_kind:enum:origin|moisture|radiation|quality:r "
    "hold_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BAUXITE_PORT_RECEIPT = declare(
    "bauxite_port_receipt",
    "expected,received,stored,released,contaminated",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "terminal_name:text:r barge_count:count stored_ore_grams:grams "
    "storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released "
        "received>contaminated contaminated>stored"
    ),
)
BAUXITE_BARGE_LOADING_ORDER = declare(
    "bauxite_barge_loading_order",
    "requested,berthed,filled,trimmed,despatched,cancelled",
    "bauxite_consignment:ref:bauxite_consignment:r code:text:r "
    "barge_count:count loaded_ore_grams:grams loading_cents:cents "
    "ordered_on:date",
    transitions=(
        "requested>berthed requested>cancelled berthed>filled filled>trimmed trimmed>despatched"
    ),
)
