"""Catalogue declarations: graphite_logistics."""

from manifestline.declarations import declare

GRAPHITE_CONSIGNMENT = declare(
    "graphite_consignment",
    "booked,bagged,shipped,delivered,cancelled",
    "reference:text:r graphite_kind:enum:flake|amorphous|synthetic|vein:r "
    "mesh_class:enum:coarse|medium|fine|micronised:r bag_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>bagged booked>cancelled bagged>shipped shipped>delivered",
)
GRAPHITE_FLAKE_LOT = declare(
    "graphite_flake_lot",
    "screened,bagged,palletised,shipped,rejected",
    "graphite_consignment:ref:graphite_consignment:r code:text:r mine_name:text:r "
    "bag_count:count lot_weight_grams:grams lot_cents:cents packed_on:date",
    transitions="screened>bagged screened>rejected bagged>palletised palletised>shipped "
    "palletised>rejected",
)
GRAPHITE_CARBON_ASSAY = declare(
    "graphite_carbon_assay",
    "sampled,tested,passed,failed,retested",
    "graphite_consignment:ref:graphite_consignment:r code:text:r carbon_bp:bp ash_bp:bp "
    "sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
GRAPHITE_SPHERONISATION_RUN = declare(
    "graphite_spheronisation_run",
    "queued,milling,coated,classified,failed",
    "graphite_consignment:ref:graphite_consignment:r code:text:r plant_name:text:r "
    "feed_grams:grams spherical_grams:grams processing_cents:cents run_on:date",
    transitions="queued>milling milling>coated coated>classified milling>failed failed>queued",
)
GRAPHITE_EXPORT_CONTROL_DECLARATION = declare(
    "graphite_export_control_declaration",
    "drafted,submitted,approved,rejected",
    "graphite_consignment:ref:graphite_consignment:r code:text:r "
    "control_kind:enum:dual_use|battery_grade|standard|restricted:r licence_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>submitted submitted>approved submitted>rejected",
)
GRAPHITE_WAREHOUSE_RECEIPT = declare(
    "graphite_warehouse_receipt",
    "expected,received,stored,released,damp",
    "graphite_consignment:ref:graphite_consignment:r code:text:r warehouse_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damp damp>stored",
)
GRAPHITE_ANODE_MATERIAL_BATCH = declare(
    "graphite_anode_material_batch",
    "blended,granulated,coated,qualified,scrapped",
    "graphite_consignment:ref:graphite_consignment:r code:text:r "
    "anode_kind:enum:natural|synthetic|blend:r "
    "coating_kind:enum:pitch|petroleum_coke|uncoated:r batch_count:count material_grams:grams "
    "material_cents:cents blended_on:date",
    transitions="blended>granulated granulated>coated coated>qualified granulated>scrapped "
    "scrapped>blended",
)
GRAPHITE_BULK_BAG_FILLING_ORDER = declare(
    "graphite_bulk_bag_filling_order",
    "requested,filled,sewn,despatched,cancelled",
    "graphite_consignment:ref:graphite_consignment:r code:text:r bag_count:count "
    "filled_grams:grams filling_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sewn sewn>despatched",
)
