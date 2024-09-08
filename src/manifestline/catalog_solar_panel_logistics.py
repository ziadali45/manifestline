"""Catalogue declarations: solar_panel_logistics."""

from manifestline.declarations import declare

SOLAR_PANEL_CONSIGNMENT = declare(
    "solar_panel_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r module_kind:enum:monocrystalline|polycrystalline|thin_film|bifacial:r "
    "pallet_count:count module_count:count freight_cents:cents ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
SOLAR_PANEL_PALLET_LOT = declare(
    "solar_panel_pallet_lot",
    "stacked,strapped,wrapped,shipped,rejected",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r module_count:count "
    "lot_weight_grams:grams corner_protected:bool lot_cents:cents packed_on:date",
    transitions="stacked>strapped stacked>rejected strapped>wrapped wrapped>shipped "
    "wrapped>rejected",
)
SOLAR_PANEL_FLASH_TEST = declare(
    "solar_panel_flash_test",
    "queued,tested,passed,failed,retested",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r rated_watts:count "
    "measured_watts:count sample_count:count test_cents:cents tested_on:date",
    transitions="queued>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
SOLAR_PANEL_MICROCRACK_INSPECTION = declare(
    "solar_panel_microcrack_inspection",
    "scheduled,imaged,passed,failed,quarantined",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r imaged_count:count "
    "cracked_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>imaged imaged>passed imaged>failed failed>quarantined",
)
SOLAR_INVERTER_CRATE = declare(
    "solar_inverter_crate",
    "packed,crated,despatched,delivered,cancelled",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r "
    "inverter_kind:enum:string|central|micro|hybrid:r unit_count:count "
    "crate_weight_grams:grams crating_cents:cents packed_on:date",
    transitions="packed>crated packed>cancelled crated>despatched despatched>delivered",
)
SOLAR_MOUNTING_STRUCTURE_BUNDLE = declare(
    "solar_mounting_structure_bundle",
    "galvanised,bundled,despatched,delivered,rejected",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r "
    "structure_kind:enum:fixed_tilt|single_axis_tracker|rooftop_rail|carport:r "
    "bundle_count:count bundle_weight_grams:grams bundle_cents:cents bundled_on:date",
    transitions="galvanised>bundled galvanised>rejected bundled>despatched despatched>delivered",
)
SOLAR_PANEL_WAREHOUSE_RECEIPT = declare(
    "solar_panel_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SOLAR_PANEL_WARRANTY_REGISTRATION = declare(
    "solar_panel_warranty_registration",
    "drafted,registered,confirmed,rejected",
    "solar_panel_consignment:ref:solar_panel_consignment:r code:text:r serial_count:count "
    "warranty_years:count registration_cents:cents registered_on:date",
    transitions="drafted>registered registered>confirmed registered>rejected",
)
ENTITIES = (
    SOLAR_PANEL_CONSIGNMENT,
    SOLAR_PANEL_PALLET_LOT,
    SOLAR_PANEL_FLASH_TEST,
    SOLAR_PANEL_MICROCRACK_INSPECTION,
    SOLAR_INVERTER_CRATE,
    SOLAR_MOUNTING_STRUCTURE_BUNDLE,
    SOLAR_PANEL_WAREHOUSE_RECEIPT,
    SOLAR_PANEL_WARRANTY_REGISTRATION,
)
