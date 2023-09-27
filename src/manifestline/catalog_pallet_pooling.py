"""Catalogue declarations: pallet_pooling."""

from manifestline.declarations import declare

PALLET_POOL_ACCOUNT = declare(
    "pallet_pool_account",
    "opened,active,suspended,closed",
    "reference:text:r customer_name:text:r "
    "pallet_kind:enum:euro|chep_style|plastic|half:r balance_count:count "
    "deposit_cents:cents opened_on:date booking:ref:booking",
    transitions="opened>active active>suspended active>closed suspended>active suspended>closed",
)
PALLET_ISSUE = declare(
    "pallet_issue",
    "requested,issued,in_transit,delivered,cancelled",
    "pallet_pool_account:ref:pallet_pool_account:r code:text:r "
    "issued_count:count:r issue_on:date issue_cents:cents depot_name:text",
    transitions="requested>issued requested>cancelled issued>in_transit in_transit>delivered",
)
PALLET_RETURN = declare(
    "pallet_return",
    "notified,collected,inspected,credited,rejected",
    "pallet_pool_account:ref:pallet_pool_account:r reference:text:r "
    "returned_count:count:r damaged_count:count return_on:date "
    "credit_cents:cents",
    transitions="notified>collected collected>inspected inspected>credited inspected>rejected",
)
PALLET_REPAIR_BATCH = declare(
    "pallet_repair_batch",
    "queued,repairing,graded,returned_to_pool",
    "pallet_pool_account:ref:pallet_pool_account:r code:text:r "
    "repair_count:count:r board_count:count repaired_on:date "
    "repair_cents:cents",
    transitions="queued>repairing repairing>graded graded>returned_to_pool",
)
PALLET_LOSS_CLAIM = declare(
    "pallet_loss_claim",
    "raised,investigating,settled,written_off",
    "pallet_pool_account:ref:pallet_pool_account:r reference:text:r "
    "lost_count:count:r claim_cents:cents raised_on:date evidence:text",
    transitions="raised>investigating investigating>settled investigating>written_off",
)
PALLET_STOCKTAKE = declare(
    "pallet_stocktake",
    "scheduled,counting,reconciled,closed",
    "pallet_pool_account:ref:pallet_pool_account:r code:text:r "
    "depot_name:text:r counted_count:count:r variance_count:count "
    "counted_on:date stocktake_cents:cents",
    transitions="scheduled>counting counting>reconciled reconciled>closed",
)
PALLET_HIRE_INVOICE_LINE = declare(
    "pallet_hire_invoice_line",
    "drafted,issued,disputed,paid",
    "pallet_pool_account:ref:pallet_pool_account:r reference:text:r "
    "pallet_count:count:r hire_days:count:r amount_cents:cents:r "
    "issued_on:date",
    transitions="drafted>issued issued>disputed issued>paid disputed>issued",
)
PALLET_QUALITY_GRADE = declare(
    "pallet_quality_grade",
    "sampled,graded,quarantined,released",
    "pallet_pool_account:ref:pallet_pool_account:r code:text:r "
    "grade_kind:enum:a_grade|b_grade|scrap:r sample_count:count "
    "graded_on:date grading_cents:cents",
    transitions="sampled>graded graded>quarantined graded>released quarantined>released",
)

ENTITIES = (
    PALLET_POOL_ACCOUNT,
    PALLET_ISSUE,
    PALLET_RETURN,
    PALLET_REPAIR_BATCH,
    PALLET_LOSS_CLAIM,
    PALLET_STOCKTAKE,
    PALLET_HIRE_INVOICE_LINE,
    PALLET_QUALITY_GRADE,
)
