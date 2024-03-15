"""Catalogue declarations: footwear_logistics."""

from manifestline.declarations import declare

FOOTWEAR_CONSIGNMENT = declare(
    "footwear_consignment",
    "booked,sorted,paired,in_transit,delivered,cancelled",
    "reference:text:r footwear_kind:enum:running|boots|sandals|formal|work:r "
    "season:enum:spring|summer|autumn|winter:r pair_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>sorted booked>cancelled sorted>paired paired>in_transit "
    "in_transit>delivered",
)
FOOTWEAR_SIZE_RUN_PLAN = declare(
    "footwear_size_run_plan",
    "drafted,balanced,approved,short,closed",
    "footwear_consignment:ref:footwear_consignment:r code:text:r size_count:count "
    "target_pair_count:count shortage_bp:bp planning_cents:cents planned_on:date",
    transitions="drafted>balanced balanced>approved balanced>short approved>closed short>closed",
)
FOOTWEAR_CARTON_QC = declare(
    "footwear_carton_qc",
    "scheduled,inspected,passed,failed,repacked",
    "footwear_consignment:ref:footwear_consignment:r code:text:r "
    "factory_name:text:r carton_count:count defect_count:count qc_cents:cents "
    "inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>repacked "
    "repacked>inspected",
)
FOOTWEAR_MOISTURE_TEST = declare(
    "footwear_moisture_test",
    "prepared,tested,passed,failed,dried",
    "footwear_consignment:ref:footwear_consignment:r code:text:r "
    "method:enum:probe|oven|sensor:r sample_count:count moisture_bp:bp "
    "test_cents:cents tested_on:date",
    transitions="prepared>tested tested>passed tested>failed failed>dried dried>tested",
)
FOOTWEAR_STORE_ALLOCATION = declare(
    "footwear_store_allocation",
    "proposed,allocated,picked,shipped,delivered",
    "footwear_consignment:ref:footwear_consignment:r code:text:r "
    "store_name:text:r allocated_pair_count:count allocation_cents:cents "
    "allocated_on:date",
    transitions="proposed>allocated allocated>picked picked>shipped shipped>delivered",
)
FOOTWEAR_PAIRING_CHECK = declare(
    "footwear_pairing_check",
    "queued,checked,matched,mismatched,corrected",
    "footwear_consignment:ref:footwear_consignment:r code:text:r "
    "checked_pair_count:count mismatch_count:count checking_cents:cents "
    "checked_on:date",
    transitions="queued>checked checked>matched checked>mismatched mismatched>corrected "
    "corrected>matched",
)
FOOTWEAR_RETURN_GRADING = declare(
    "footwear_return_grading",
    "received,graded,resalable,refurbished,disposed",
    "footwear_consignment:ref:footwear_consignment:r code:text:r "
    "resale_grade:enum:a|b|c:r returned_pair_count:count grading_cents:cents "
    "received_on:date",
    transitions="received>graded graded>resalable graded>refurbished graded>disposed",
)
FOOTWEAR_LEATHER_TREATMENT = declare(
    "footwear_leather_treatment",
    "scheduled,treated,cured,inspected,rejected",
    "footwear_consignment:ref:footwear_consignment:r code:text:r "
    "treatment_kind:enum:waterproof|conditioning|antimould:r upper_count:count "
    "treatment_cents:cents treated_on:date",
    transitions="scheduled>treated treated>cured cured>inspected inspected>rejected",
)
ENTITIES = (
    FOOTWEAR_CONSIGNMENT,
    FOOTWEAR_SIZE_RUN_PLAN,
    FOOTWEAR_CARTON_QC,
    FOOTWEAR_MOISTURE_TEST,
    FOOTWEAR_STORE_ALLOCATION,
    FOOTWEAR_PAIRING_CHECK,
    FOOTWEAR_RETURN_GRADING,
    FOOTWEAR_LEATHER_TREATMENT,
)
