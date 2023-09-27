"""Catalogue declarations: free_trade_zone."""

from manifestline.declarations import declare

FTZ_ADMISSION = declare(
    "ftz_admission",
    "notified,admitted,stored,withdrawn,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "zone_name:text:r goods_description:text:r package_count:count "
    "customs_value_cents:cents storage_cents:cents admitted_on:date",
    transitions="notified>admitted notified>cancelled admitted>stored "
    "admitted>cancelled stored>withdrawn",
)
FTZ_MANIPULATION_PERMIT = declare(
    "ftz_manipulation_permit",
    "applied,approved,in_progress,completed,refused",
    "ftz_admission:ref:ftz_admission:r code:text:r "
    "operation:enum:repacking|relabelling|sorting|repair|sampling:r "
    "worker_count:count permit_cents:cents starts_on:date",
    transitions="applied>approved applied>refused approved>in_progress in_progress>completed",
)
FTZ_INVENTORY_COUNT = declare(
    "ftz_inventory_count",
    "scheduled,counting,reconciled,discrepancy",
    "ftz_admission:ref:ftz_admission:r code:text:r counted_packages:count "
    "variance_packages:count count_fee_cents:cents counted_on:date",
    transitions="scheduled>counting counting>reconciled counting>discrepancy "
    "discrepancy>reconciled",
)
FTZ_WITHDRAWAL_ORDER = declare(
    "ftz_withdrawal_order",
    "requested,declared,released,exported,cancelled",
    "ftz_admission:ref:ftz_admission:r code:text:r "
    "destination:enum:domestic|re_export|another_zone|destruction:r "
    "package_count:count duty_cents:cents withdrawal_on:date",
    transitions="requested>declared requested>cancelled declared>released released>exported",
)
FTZ_ZONE_TRANSFER = declare(
    "ftz_zone_transfer",
    "requested,approved,in_transit,received",
    "ftz_admission:ref:ftz_admission:r code:text:r receiving_zone:text:r "
    "vehicle_count:count transfer_cents:cents transfer_on:date",
    transitions="requested>approved approved>in_transit in_transit>received",
)
FTZ_OPERATOR_LICENCE = declare(
    "ftz_operator_licence",
    "applied,granted,suspended,renewed,revoked",
    "ftz_admission:ref:ftz_admission:r code:text:r operator_name:text:r "
    "warehouse_sqm:count licence_cents:cents granted_on:date expires_on:date",
    transitions="applied>granted granted>suspended granted>renewed suspended>renewed "
    "granted>revoked",
)
FTZ_DESTRUCTION_RECORD = declare(
    "ftz_destruction_record",
    "requested,authorised,destroyed,certified",
    "ftz_admission:ref:ftz_admission:r code:text:r "
    "method:enum:incineration|shredding|crushing|chemical:r package_count:count "
    "destruction_cents:cents destroyed_on:date",
    transitions="requested>authorised authorised>destroyed destroyed>certified",
)
FTZ_GATE_PASS = declare(
    "ftz_gate_pass",
    "issued,used,returned,expired",
    "ftz_admission:ref:ftz_admission:r container:ref:container code:text:r "
    "vehicle_plate:text:r gate_fee_cents:cents pass_on:date",
    transitions="issued>used used>returned issued>expired",
)

ENTITIES = (
    FTZ_ADMISSION,
    FTZ_MANIPULATION_PERMIT,
    FTZ_INVENTORY_COUNT,
    FTZ_WITHDRAWAL_ORDER,
    FTZ_ZONE_TRANSFER,
    FTZ_OPERATOR_LICENCE,
    FTZ_DESTRUCTION_RECORD,
    FTZ_GATE_PASS,
)
