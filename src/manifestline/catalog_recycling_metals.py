"""Catalogue declarations: recycling_metals."""

from manifestline.declarations import declare

RECYCLED_METAL_SHIPMENT = declare(
    "recycling_metals",
    "recycled_metal_shipment",
    "booked,assayed,in_transit,delivered,held,rejected",
    "reference:text:r shipment:ref:shipment "
    "metal:enum:copper|aluminium|steel|brass|lead:r grade_name:text:r "
    "bale_count:count:r net_weight_grams:grams freight_cents:cents "
    "dispatch_on:date",
    transitions="booked>assayed booked>rejected assayed>in_transit in_transit>delivered "
    "in_transit>held held>assayed",
)
METAL_ASSAY_CERTIFICATE = declare(
    "recycling_metals",
    "metal_assay_certificate",
    "requested,assaying,certified,disputed,expired",
    "recycled_metal_shipment:ref:recycled_metal_shipment:r code:text:r "
    "lab_name:text:r purity_bp:bp:r sample_grams:grams fee_cents:cents "
    "assayed_on:date",
    transitions="requested>assaying assaying>certified assaying>disputed certified>expired",
)
SCRAP_BALE_INSPECTION = declare(
    "recycling_metals",
    "scrap_bale_inspection",
    "scheduled,inspecting,passed,quarantined,closed",
    "recycled_metal_shipment:ref:recycled_metal_shipment:r code:text:r "
    "inspector:text:r bale_count:count:r contaminated_count:count "
    "fee_cents:cents inspected_on:date radiation_checked:bool",
    transitions="scheduled>inspecting inspecting>passed inspecting>quarantined "
    "passed>closed quarantined>closed",
)
METAL_SORTING_BATCH = declare(
    "recycling_metals",
    "metal_sorting_batch",
    "received,sorting,sorted,dispatched,rejected",
    "code:text:r yard_name:text:r input_weight_grams:grams:r recovered_bp:bp "
    "sorting_cents:cents sorted_on:date",
    transitions="received>sorting sorting>sorted sorting>rejected sorted>dispatched",
)
METAL_PURCHASE_AGREEMENT = declare(
    "recycling_metals",
    "metal_purchase_agreement",
    "drafted,signed,delivering,fulfilled,defaulted",
    "code:text:r seller_name:text:r "
    "metal:enum:copper|aluminium|steel|brass|lead:r contracted_grams:grams "
    "price_cents:cents signed_on:date delivery_by_on:date",
    transitions="drafted>signed signed>delivering signed>defaulted delivering>fulfilled",
)
METAL_CONTAMINATION_CLAIM = declare(
    "recycling_metals",
    "metal_contamination_claim",
    "raised,investigating,accepted,settled,refused",
    "recycled_metal_shipment:ref:recycled_metal_shipment:r code:text:r "
    "contaminant:enum:plastic|oil|radioactive|mixed_waste:r "
    "affected_bale_count:count:r claim_cents:cents raised_on:date",
    transitions="raised>investigating investigating>accepted investigating>refused "
    "accepted>settled",
)
BALE_WEIGHBRIDGE_TICKET = declare(
    "recycling_metals",
    "bale_weighbridge_ticket",
    "issued,weighed,verified,disputed,void",
    "recycled_metal_shipment:ref:recycled_metal_shipment:r code:text:r "
    "weighbridge_name:text:r gross_weight_grams:grams:r "
    "tare_weight_grams:grams fee_cents:cents weighed_on:date",
    transitions="issued>weighed issued>void weighed>verified weighed>disputed verified>disputed",
)
METAL_EXPORT_LICENCE_CHECK = declare(
    "recycling_metals",
    "metal_export_licence_check",
    "requested,checking,cleared,blocked,expired",
    "recycled_metal_shipment:ref:recycled_metal_shipment:r code:text:r "
    "authority:text:r licence_number:text:r fee_cents:cents checked_on:date "
    "valid_until:date approved:bool",
    transitions="requested>checking checking>cleared checking>blocked cleared>expired "
    "blocked>checking",
)

ENTITIES = (
    RECYCLED_METAL_SHIPMENT,
    METAL_ASSAY_CERTIFICATE,
    SCRAP_BALE_INSPECTION,
    METAL_SORTING_BATCH,
    METAL_PURCHASE_AGREEMENT,
    METAL_CONTAMINATION_CLAIM,
    BALE_WEIGHBRIDGE_TICKET,
    METAL_EXPORT_LICENCE_CHECK,
)
