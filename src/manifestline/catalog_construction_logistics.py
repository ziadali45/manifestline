"""Catalogue declarations: construction_logistics."""

from manifestline.declarations import declare

CONSTRUCTION_LOGISTICS_PLAN = declare(
    "construction_logistics",
    "construction_logistics_plan",
    "drafted,active,paused,completed,cancelled",
    "code:text:r carrier:ref:carrier site_name:text:r "
    "project_type:enum:tower|bridge|hospital|road|industrial:r "
    "budget_cents:cents starts_on:date ends_on:date",
    transitions="drafted>active drafted>cancelled active>paused active>completed paused>active",
)
TOWER_CRANE_DELIVERY = declare(
    "construction_logistics",
    "tower_crane_delivery",
    "planned,permitted,delivered,erected,dismantled",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "code:text:r crane_model:text:r jib_length_mm:mm section_count:count "
    "haulage_cents:cents deliver_on:date",
    transitions="planned>permitted permitted>delivered delivered>erected erected>dismantled",
)
PRECAST_PANEL_DELIVERY = declare(
    "construction_logistics",
    "precast_panel_delivery",
    "planned,cast,cured,delivered,installed,rejected",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "code:text:r panel_count:count:r heaviest_panel_grams:grams "
    "freight_cents:cents deliver_on:date",
    transitions="planned>cast cast>cured cured>delivered delivered>installed delivered>rejected",
)
STRUCTURAL_STEEL_DELIVERY = declare(
    "construction_logistics",
    "structural_steel_delivery",
    "planned,fabricated,shipped,delivered,erected,short",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "reference:text:r tonnes:count:r member_count:count "
    "coating:enum:galvanised|painted|fireproofed:r freight_cents:cents "
    "eta_on:date",
    transitions="planned>fabricated fabricated>shipped shipped>delivered shipped>short "
    "delivered>erected short>delivered",
)
READY_MIX_DELIVERY = declare(
    "construction_logistics",
    "ready_mix_delivery",
    "scheduled,batched,in_transit,poured,rejected",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "code:text:r volume_cbm:count:r truck_count:count slump_mm:mm "
    "concrete_cents:cents pour_on:date",
    transitions="scheduled>batched batched>in_transit in_transit>poured in_transit>rejected",
)
SCAFFOLD_EQUIPMENT_DELIVERY = declare(
    "construction_logistics",
    "scaffold_equipment_delivery",
    "planned,picked,delivered,erected,returned",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "code:text:r frame_count:count:r board_count:count hire_cents:cents "
    "deliver_on:date inspected:bool",
    transitions="planned>picked picked>delivered delivered>erected erected>returned",
)
SITE_MATERIAL_CALLOFF = declare(
    "construction_logistics",
    "site_material_calloff",
    "raised,approved,dispatched,delivered,short",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "reference:text:r material_name:text:r tonnes:count order_cents:cents "
    "needed_on:date",
    transitions="raised>approved approved>dispatched dispatched>delivered "
    "dispatched>short short>delivered",
)
CONSTRUCTION_WASTE_COLLECTION = declare(
    "construction_logistics",
    "construction_waste_collection",
    "booked,collected,hauled,disposed,rejected",
    "construction_logistics_plan:ref:construction_logistics_plan:r "
    "code:text:r skip_count:count:r "
    "waste_type:enum:concrete|timber|mixed|hazardous:r tonnes:count "
    "disposal_cents:cents collect_on:date",
    transitions="booked>collected collected>hauled hauled>disposed hauled>rejected",
)

ENTITIES = (
    CONSTRUCTION_LOGISTICS_PLAN,
    TOWER_CRANE_DELIVERY,
    PRECAST_PANEL_DELIVERY,
    STRUCTURAL_STEEL_DELIVERY,
    READY_MIX_DELIVERY,
    SCAFFOLD_EQUIPMENT_DELIVERY,
    SITE_MATERIAL_CALLOFF,
    CONSTRUCTION_WASTE_COLLECTION,
)
