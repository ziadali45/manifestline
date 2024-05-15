"""Catalogue declarations: aluminium_logistics."""

from manifestline.declarations import declare

ALUMINIUM_CONSIGNMENT = declare(
    "aluminium_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r product_form:enum:ingot|billet|sheet|coil|extrusion|scrap:r "
    "alloy_series:enum:series_1000|series_3000|series_5000|series_6000|series_7000:r "
    "bundle_count:count freight_cents:cents ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
ALUMINIUM_INGOT_BUNDLE = declare(
    "aluminium_ingot_bundle",
    "assembled,strapped,weighed,shipped,rejected",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r "
    "temper:enum:annealed|hardened|solution_treated|aged:r ingot_count:count "
    "bundle_weight_grams:grams strap_count:count bundle_cents:cents packed_on:date",
    transitions="assembled>strapped assembled>rejected strapped>weighed weighed>shipped "
    "weighed>rejected",
)
ALUMINIUM_COIL_INSPECTION = declare(
    "aluminium_coil_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r gauge_mm:mm coil_width_mm:mm "
    "defect_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
ALUMINIUM_EXTRUSION_PACK = declare(
    "aluminium_extrusion_pack",
    "planned,packed,despatched,delivered,cancelled",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r profile_name:text:r "
    "profile_length_mm:mm pack_count:count pack_weight_grams:grams packing_cents:cents "
    "packed_on:date",
    transitions="planned>packed planned>cancelled packed>despatched despatched>delivered",
)
ALUMINIUM_SCRAP_BALE = declare(
    "aluminium_scrap_bale",
    "collected,sorted,baled,shipped,rejected",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r "
    "scrap_grade:enum:prompt|cast|mixed|dross:r bale_weight_grams:grams contamination_bp:bp "
    "bale_count:count bale_cents:cents baled_on:date",
    transitions="collected>sorted collected>rejected sorted>baled baled>shipped",
)
ALUMINIUM_ANODISING_BATCH = declare(
    "aluminium_anodising_batch",
    "queued,anodised,sealed,certified,failed",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r "
    "finish:enum:clear|bronze|black|champagne:r rack_count:count batch_weight_grams:grams "
    "colour_fast:bool anodising_cents:cents treated_on:date",
    transitions="queued>anodised anodised>sealed sealed>certified anodised>failed failed>queued",
)
ALUMINIUM_WAREHOUSE_RECEIPT = declare(
    "aluminium_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
ALUMINIUM_MILL_CERTIFICATE = declare(
    "aluminium_mill_certificate",
    "sampled,analysed,certified,rejected",
    "aluminium_consignment:ref:aluminium_consignment:r code:text:r "
    "test_kind:enum:tensile|chemical|hardness|conductivity:r sample_count:count "
    "elongation_bp:bp certificate_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>certified analysed>rejected",
)
ENTITIES = (
    ALUMINIUM_CONSIGNMENT,
    ALUMINIUM_INGOT_BUNDLE,
    ALUMINIUM_COIL_INSPECTION,
    ALUMINIUM_EXTRUSION_PACK,
    ALUMINIUM_SCRAP_BALE,
    ALUMINIUM_ANODISING_BATCH,
    ALUMINIUM_WAREHOUSE_RECEIPT,
    ALUMINIUM_MILL_CERTIFICATE,
)
