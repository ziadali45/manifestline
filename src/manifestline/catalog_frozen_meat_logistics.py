"""Catalogue declarations: frozen_meat_logistics."""

from manifestline.declarations import declare

FROZEN_MEAT_CONSIGNMENT = declare(
    "frozen_meat_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r meat_kind:enum:beef|pork|lamb|poultry|buffalo:r "
    "cut_form:enum:carcass|primal|boxed_cuts|trim|offal:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
FROZEN_MEAT_CARTON_LOT = declare(
    "frozen_meat_carton_lot",
    "packed,frozen,palletised,shipped,rejected",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r "
    "lot_form:enum:vacuum_pack|bulk_liner|retail_tray:r carton_count:count "
    "lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="packed>frozen packed>rejected frozen>palletised palletised>shipped "
    "palletised>rejected",
)
FROZEN_MEAT_VETERINARY_CERTIFICATE = declare(
    "frozen_meat_veterinary_certificate",
    "applied,inspected,passed,failed,issued",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r abattoir_name:text:r "
    "establishment_count:count certificate_cents:cents inspected_on:date",
    transitions="applied>inspected inspected>passed inspected>failed passed>issued",
)
FROZEN_MEAT_BLAST_FREEZING_RUN = declare(
    "frozen_meat_blast_freezing_run",
    "queued,freezing,core_reached,released,failed",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r tunnel_name:text:r "
    "carton_count:count run_hours:count freezing_cents:cents run_on:date",
    transitions="queued>freezing freezing>core_reached core_reached>released freezing>failed "
    "failed>queued",
)
FROZEN_MEAT_COLD_STORE_RECEIPT = declare(
    "frozen_meat_cold_store_receipt",
    "expected,received,stored,released,thaw_damaged",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r "
    "cold_store_name:text:r pallet_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>thaw_damaged "
    "thaw_damaged>stored",
)
FROZEN_MEAT_TEMPERATURE_EXCURSION = declare(
    "frozen_meat_temperature_excursion",
    "detected,assessed,passed,failed,condemned",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r peak_temp_c:count "
    "excursion_hours:count affected_cartons:count assessment_cents:cents detected_on:date",
    transitions="detected>assessed assessed>passed assessed>failed failed>condemned",
)
FROZEN_MEAT_HALAL_CERTIFICATION = declare(
    "frozen_meat_halal_certification",
    "applied,audited,certified,rejected",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r certifier_name:text:r "
    "slaughter_day_count:count certification_cents:cents audited_on:date",
    transitions="applied>audited audited>certified audited>rejected",
)
FROZEN_MEAT_QUOTA_LICENCE = declare(
    "frozen_meat_quota_licence",
    "applied,allocated,used,expired",
    "frozen_meat_consignment:ref:frozen_meat_consignment:r code:text:r "
    "quota_kind:enum:tariff_rate|bilateral|autonomous:r quota_grams:grams "
    "in_quota_duty_bp:bp licence_cents:cents issued_on:date",
    transitions="applied>allocated allocated>used allocated>expired",
)
ENTITIES = (
    FROZEN_MEAT_CONSIGNMENT,
    FROZEN_MEAT_CARTON_LOT,
    FROZEN_MEAT_VETERINARY_CERTIFICATE,
    FROZEN_MEAT_BLAST_FREEZING_RUN,
    FROZEN_MEAT_COLD_STORE_RECEIPT,
    FROZEN_MEAT_TEMPERATURE_EXCURSION,
    FROZEN_MEAT_HALAL_CERTIFICATION,
    FROZEN_MEAT_QUOTA_LICENCE,
)
