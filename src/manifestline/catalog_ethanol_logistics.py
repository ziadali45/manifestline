"""Catalogue declarations: ethanol_logistics."""

from manifestline.declarations import declare

ETHANOL_CONSIGNMENT = declare(
    "ethanol_consignment",
    "contracted,denatured,shipped,delivered,cancelled",
    "reference:text:r "
    "grade_kind:enum:fuel_grade|denatured|hydrous|anhydrous|beverage_grade:r "
    "pack_kind:enum:bulk_tanker|iso_tank|drum|ibc:r tank_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>denatured contracted>cancelled denatured>shipped shipped>delivered",
)
ETHANOL_DISTILLERY_LOT = declare(
    "ethanol_distillery_lot",
    "received,graded,accepted,rejected",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "distillery_name:text:r tank_count:count ethanol_grams:grams "
    "lot_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted graded>rejected",
)
ETHANOL_DEHYDRATION_RUN = declare(
    "ethanol_dehydration_run",
    "queued,dehydrating,polished,ready,failed",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "sieve_name:text:r sieve_count:count dehydrated_grams:grams "
    "dehydration_cents:cents dehydrated_on:date",
    transitions=(
        "queued>dehydrating dehydrating>polished polished>ready dehydrating>failed failed>queued"
    ),
)
ETHANOL_PURITY_ASSAY = declare(
    "ethanol_purity_assay",
    "sampled,assayed,passed,failed,retested",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "ethanol_purity_bp:bp water_bp:bp sample_count:count assay_cents:cents "
    "assayed_on:date",
    transitions=(
        "sampled>assayed assayed>passed assayed>failed failed>retested "
        "retested>passed retested>failed"
    ),
)
ETHANOL_DENATURING_RUN = declare(
    "ethanol_denaturing_run",
    "planned,denaturing,blended,verified,failed",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "denaturant_kind:enum:petrol|methanol|bitrex|isopropanol:r "
    "blender_count:count denatured_grams:grams denaturing_cents:cents "
    "denatured_on:date",
    transitions=(
        "planned>denaturing denaturing>blended blended>verified denaturing>failed failed>planned"
    ),
)
ETHANOL_EXCISE_CERTIFICATE = declare(
    "ethanol_excise_certificate",
    "drafted,declared,verified,rejected",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "certificate_kind:enum:excise|denaturing|purity|origin:r "
    "bond_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
ETHANOL_TANK_FARM_RECEIPT = declare(
    "ethanol_tank_farm_receipt",
    "expected,received,stored,released,contaminated",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "tank_farm_name:text:r tank_count:count stored_ethanol_grams:grams "
    "storage_cents:cents received_on:date",
    transitions=(
        "expected>received received>stored stored>released "
        "received>contaminated contaminated>stored"
    ),
)
ETHANOL_TANK_LOADING_ORDER = declare(
    "ethanol_tank_loading_order",
    "requested,berthed,filled,sealed,despatched,cancelled",
    "ethanol_consignment:ref:ethanol_consignment:r code:text:r "
    "tank_count:count loaded_ethanol_grams:grams loading_cents:cents "
    "ordered_on:date",
    transitions=(
        "requested>berthed requested>cancelled berthed>filled filled>sealed sealed>despatched"
    ),
)
