"""Catalogue declarations: bitumen_logistics."""

from manifestline.declarations import declare

BITUMEN_CONSIGNMENT = declare(
    "bitumen_consignment",
    "contracted,heated,shipped,delivered,cancelled",
    "reference:text:r "
    "grade_kind:enum:penetration_60_70|penetration_80_100|polymer_modified|oxidised|cutback:r "
    "pack_kind:enum:bulk_tanker|drum|bitutainer|flexibag:r drum_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>heated contracted>cancelled heated>shipped shipped>delivered",
)
BITUMEN_REFINERY_LOT = declare(
    "bitumen_refinery_lot",
    "received,graded,accepted,rejected",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "refinery_name:text:r drum_count:count bitumen_grams:grams "
    "lot_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
BITUMEN_HEATING_RUN = declare(
    "bitumen_heating_run",
    "queued,heating,held,ready,failed",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "heater_name:text:r heater_count:count heated_grams:grams "
    "heating_cents:cents heated_on:date",
    transitions="queued>heating heating>held held>ready heating>failed failed>queued",
)
BITUMEN_PENETRATION_ASSAY = declare(
    "bitumen_penetration_assay",
    "sampled,assayed,passed,failed,retested",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "penetration_index_bp:bp polymer_content_bp:bp sample_count:count "
    "assay_cents:cents assayed_on:date",
    transitions=(
        "sampled>assayed assayed>passed assayed>failed failed>retested "
        "retested>passed retested>failed"
    ),
)
BITUMEN_MODIFICATION_RUN = declare(
    "bitumen_modification_run",
    "planned,modifying,milled,stabilised,failed",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "modifier_kind:enum:sbs|eva|crumb_rubber|wax:r mixer_count:count "
    "modified_grams:grams modification_cents:cents modified_on:date",
    transitions=(
        "planned>modifying modifying>milled milled>stabilised modifying>failed failed>planned"
    ),
)
BITUMEN_QUALITY_CERTIFICATE = declare(
    "bitumen_quality_certificate",
    "drafted,declared,verified,rejected",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "certificate_kind:enum:penetration|softening_point|flash_point|origin:r "
    "tank_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BITUMEN_TANK_RECEIPT = declare(
    "bitumen_tank_receipt",
    "expected,received,stored,released,contaminated",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "tank_farm_name:text:r drum_count:count stored_bitumen_grams:grams "
    "storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released "
        "received>contaminated contaminated>stored"
    ),
)
BITUMEN_DRUM_FILLING_ORDER = declare(
    "bitumen_drum_filling_order",
    "requested,staged,filled,sealed,despatched,cancelled",
    "bitumen_consignment:ref:bitumen_consignment:r code:text:r "
    "drum_count:count packed_bitumen_grams:grams filling_cents:cents "
    "ordered_on:date",
    transitions="requested>staged requested>cancelled staged>filled filled>sealed "
    "sealed>despatched",
)
