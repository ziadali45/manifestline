"""Catalogue declarations: salt_bulk_logistics."""

from manifestline.declarations import declare

SALT_BULK_CONSIGNMENT = declare(
    "salt_bulk_consignment",
    "contracted,stockpiled,shipped,delivered,cancelled",
    "reference:text:r salt_kind:enum:solar_salt|rock_salt|vacuum_salt|deicing_salt:r "
    "grade_kind:enum:industrial|food_grade|chlor_alkali|water_softening:r "
    "hold_count:count freight_cents:cents ship_on:date",
    transitions="contracted>stockpiled contracted>cancelled stockpiled>shipped shipped>delivered",
)
SALT_STOCKPILE_LOT = declare(
    "salt_stockpile_lot",
    "harvested,washed,stockpiled,loaded,rejected",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r salt_pan_name:text:r "
    "pile_count:count lot_weight_grams:grams lot_cents:cents harvested_on:date",
    transitions="harvested>washed harvested>rejected washed>stockpiled stockpiled>loaded",
)
SALT_PURITY_ASSAY = declare(
    "salt_purity_assay",
    "sampled,tested,passed,failed,retested",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r sodium_chloride_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
SALT_WASHING_RUN = declare(
    "salt_washing_run",
    "queued,washing,draining,dried,failed",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r brine_grams:grams "
    "washed_grams:grams washing_cents:cents run_on:date",
    transitions="queued>washing washing>draining draining>dried washing>failed failed>queued",
)
SALT_IODISATION_BATCH = declare(
    "salt_iodisation_batch",
    "planned,dosing,mixing,bagged,failed",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r dosage_bp:bp "
    "bag_count:count batch_grams:grams iodisation_cents:cents batched_on:date",
    transitions="planned>dosing dosing>mixing mixing>bagged dosing>failed failed>planned",
)
SALT_FOOD_SAFETY_DECLARATION = declare(
    "salt_food_safety_declaration",
    "drafted,declared,verified,rejected",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r "
    "standard_kind:enum:food_grade|feed_grade|industrial_only|pharma_grade:r "
    "certificate_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SALT_SILO_RECEIPT = declare(
    "salt_silo_receipt",
    "expected,received,stored,released,caked",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r silo_name:text:r "
    "cell_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>caked caked>stored",
)
SALT_DEICING_DELIVERY = declare(
    "salt_deicing_delivery",
    "scheduled,loaded,despatched,delivered,cancelled",
    "salt_bulk_consignment:ref:salt_bulk_consignment:r code:text:r depot_name:text:r "
    "truck_count:count delivery_grams:grams delivery_cents:cents delivered_on:date",
    transitions="scheduled>loaded scheduled>cancelled loaded>despatched despatched>delivered",
)
