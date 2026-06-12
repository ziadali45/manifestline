"""Catalogue declarations: sulphur_logistics."""

from manifestline.declarations import declare

SULPHUR_CONSIGNMENT = declare(
    "sulphur_consignment",
    "contracted,formed,shipped,delivered,cancelled",
    "reference:text:r "
    "form_kind:enum:prilled|granular|molten|block|pastille:r "
    "pack_kind:enum:bulk|big_bag|tanker|hopper_wagon:r hopper_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>formed contracted>cancelled formed>shipped shipped>delivered",
)
SULPHUR_RECOVERY_LOT = declare(
    "sulphur_recovery_lot",
    "received,graded,accepted,rejected",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "recovery_unit_name:text:r hopper_count:count sulphur_grams:grams "
    "lot_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted graded>rejected",
)
SULPHUR_FORMING_RUN = declare(
    "sulphur_forming_run",
    "queued,forming,prilled,cooled,failed",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "former_name:text:r former_count:count formed_grams:grams "
    "forming_cents:cents formed_on:date",
    transitions="queued>forming forming>prilled prilled>cooled forming>failed failed>queued",
)
SULPHUR_PURITY_ASSAY = declare(
    "sulphur_purity_assay",
    "sampled,assayed,passed,failed,retested",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "sulphur_purity_bp:bp ash_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions=(
        "sampled>assayed assayed>passed assayed>failed failed>retested "
        "retested>passed retested>failed"
    ),
)
SULPHUR_DEGASSING_RUN = declare(
    "sulphur_degassing_run",
    "planned,degassing,tested,cleared,failed",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "degassing_kind:enum:air_sparge|nitrogen_sparge|vacuum|steam:r "
    "sparger_count:count degassed_grams:grams degassing_cents:cents "
    "degassed_on:date",
    transitions="planned>degassing degassing>tested tested>cleared degassing>failed failed>planned",
)
SULPHUR_HAZARD_CERTIFICATE = declare(
    "sulphur_hazard_certificate",
    "drafted,declared,verified,rejected",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "certificate_kind:enum:purity|hydrogen_sulphide|moisture|origin:r "
    "pit_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SULPHUR_YARD_RECEIPT = declare(
    "sulphur_yard_receipt",
    "expected,received,stored,released,contaminated",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "yard_name:text:r hopper_count:count stored_sulphur_grams:grams "
    "storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released "
        "received>contaminated contaminated>stored"
    ),
)
SULPHUR_HOPPER_LOADING_ORDER = declare(
    "sulphur_hopper_loading_order",
    "requested,spotted,filled,sealed,despatched,cancelled",
    "sulphur_consignment:ref:sulphur_consignment:r code:text:r "
    "hopper_count:count loaded_sulphur_grams:grams loading_cents:cents "
    "ordered_on:date",
    transitions=(
        "requested>spotted requested>cancelled spotted>filled filled>sealed sealed>despatched"
    ),
)
