"""Catalogue declarations: coffee_cocoa."""

from manifestline.declarations import declare

COFFEE_COCOA_SHIPMENT = declare(
    "coffee_cocoa",
    "coffee_cocoa_shipment",
    "booked,graded,in_transit,delivered,held,rejected",
    "reference:text:r shipment:ref:shipment commodity:enum:coffee|cocoa:r "
    "origin_country:text:r bag_count:count:r net_weight_grams:grams "
    "freight_cents:cents harvest_on:date ship_on:date",
    transitions="booked>graded booked>rejected graded>in_transit in_transit>delivered "
    "in_transit>held held>graded",
)
COFFEE_CUPPING_SESSION = declare(
    "coffee_cocoa",
    "coffee_cupping_session",
    "scheduled,cupping,scored,disputed,closed",
    "coffee_cocoa_shipment:ref:coffee_cocoa_shipment:r code:text:r "
    "lab_name:text:r sample_count:count:r score_bp:bp fee_cents:cents "
    "cupped_on:date",
    transitions="scheduled>cupping cupping>scored cupping>disputed scored>closed disputed>closed",
)
COCOA_FERMENTATION_LOT = declare(
    "coffee_cocoa",
    "cocoa_fermentation_lot",
    "fermenting,drying,graded,export_ready,rejected",
    "code:text:r farm_name:text:r box_count:count:r turned_count:count "
    "moisture_bp:bp cost_cents:cents started_on:date",
    transitions="fermenting>drying drying>graded drying>rejected graded>export_ready",
)
COFFEE_BAG_MARKING_JOB = declare(
    "coffee_cocoa",
    "coffee_bag_marking_job",
    "planned,marking,checked,completed,rework",
    "coffee_cocoa_shipment:ref:coffee_cocoa_shipment:r code:text:r "
    "stencil_text:text:r bag_count:count:r marking_cents:cents marked_on:date "
    "food_safe_ink:bool",
    transitions="planned>marking marking>checked checked>completed checked>rework rework>marking",
)
COCOA_QUALITY_CLAIM = declare(
    "coffee_cocoa",
    "cocoa_quality_claim",
    "raised,inspecting,accepted,settled,refused",
    "coffee_cocoa_shipment:ref:coffee_cocoa_shipment:r code:text:r "
    "defect:enum:mould|slaty|insect|moisture:r affected_bag_count:count:r "
    "claim_cents:cents raised_on:date",
    transitions="raised>inspecting inspecting>accepted inspecting>refused accepted>settled",
)
COFFEE_STOCK_RECEIPT = declare(
    "coffee_cocoa",
    "coffee_stock_receipt",
    "expected,received,stored,released,short",
    "coffee_cocoa_shipment:ref:coffee_cocoa_shipment:r code:text:r "
    "warehouse_name:text:r bag_count:count:r weight_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored received>short stored>released short>received",
)
BEAN_MOISTURE_TEST = declare(
    "coffee_cocoa",
    "bean_moisture_test",
    "requested,testing,reported,failed,closed",
    "coffee_cocoa_shipment:ref:coffee_cocoa_shipment:r code:text:r "
    "lab_name:text:r moisture_bp:bp:r sample_grams:grams fee_cents:cents "
    "tested_on:date passed:bool",
    transitions="requested>testing testing>reported testing>failed reported>closed failed>closed",
)
EXPORT_CONTRACT_LOT = declare(
    "coffee_cocoa",
    "export_contract_lot",
    "drafted,signed,shipping,fulfilled,defaulted",
    "code:text:r buyer_name:text:r commodity:enum:coffee|cocoa:r "
    "contract_bag_count:count:r price_cents:cents signed_on:date "
    "shipment_window_on:date",
    transitions="drafted>signed signed>shipping signed>defaulted shipping>fulfilled",
)

ENTITIES = (
    COFFEE_COCOA_SHIPMENT,
    COFFEE_CUPPING_SESSION,
    COCOA_FERMENTATION_LOT,
    COFFEE_BAG_MARKING_JOB,
    COCOA_QUALITY_CLAIM,
    COFFEE_STOCK_RECEIPT,
    BEAN_MOISTURE_TEST,
    EXPORT_CONTRACT_LOT,
)
