"""Catalogue declarations: bonded_operations."""

from manifestline.declarations import declare

BONDED_WAREHOUSE = declare(
    "bonded_operations",
    "bonded_warehouse",
    "applying,licensed,active,suspended,closed",
    "code:text:r name:text:r location:text:r capacity_pallets:count "
    "licence_ref:text customs_approved:bool opened_on:date",
    transitions=(
        "applying>licensed applying>closed licensed>active active>suspended "
        "suspended>active active>closed"
    ),
)
BONDED_STOCK_LOT = declare(
    "bonded_operations",
    "bonded_stock_lot",
    "received,in_bond,part_released,released,seized",
    "bonded_warehouse:ref:bonded_warehouse:r shipment:ref:shipment "
    "reference:text:r commodity:text:r quantity:count:r weight_grams:grams "
    "duty_suspended_cents:cents received_on:date",
    transitions=(
        "received>in_bond received>seized in_bond>part_released "
        "in_bond>released in_bond>seized part_released>released"
    ),
)
BONDED_RELEASE_ORDER = declare(
    "bonded_operations",
    "bonded_release_order",
    "requested,approved,released,cancelled",
    "bonded_stock_lot:ref:bonded_stock_lot:r consignee:ref:consignee "
    "reference:text:r release_quantity:count:r duty_paid_cents:cents "
    "release_on:date",
    transitions="requested>approved requested>cancelled approved>released",
)
BOND_GUARANTEE_RECORD = declare(
    "bonded_operations",
    "bond_guarantee_record",
    "lodged,active,called,expired,released",
    "bonded_warehouse:ref:bonded_warehouse:r reference:text:r "
    "guarantor:text:r guarantee_cents:cents:r expiry_on:date",
    transitions=("lodged>active lodged>released active>called active>expired active>released"),
)
BONDED_STOCK_COUNT = declare(
    "bonded_operations",
    "bonded_stock_count",
    "scheduled,counting,reconciled,disputed,closed",
    "bonded_warehouse:ref:bonded_warehouse:r code:text:r counted_on:date:r "
    "counter:text:r counted_pallets:count variance_pallets:count "
    "fee_cents:cents",
    transitions=(
        "scheduled>counting scheduled>closed counting>reconciled "
        "counting>disputed reconciled>closed disputed>closed"
    ),
)
DUTY_SUSPENSION_ENTRY = declare(
    "bonded_operations",
    "duty_suspension_entry",
    "lodged,accepted,acquitted,breached",
    "bonded_stock_lot:ref:bonded_stock_lot:r reference:text:r "
    "entry_type:enum:warehousing|inward_processing|temporary_admission|transit:r "
    "suspended_cents:cents:r declared_on:date",
    transitions=("lodged>accepted lodged>breached accepted>acquitted accepted>breached"),
)
BONDED_TRANSFER = declare(
    "bonded_operations",
    "bonded_transfer",
    "requested,approved,in_transit,received,cancelled",
    "bonded_stock_lot:ref:bonded_stock_lot:r "
    "destination_warehouse:ref:bonded_warehouse reference:text:r "
    "quantity:count transfer_cents:cents moved_on:date",
    transitions=("requested>approved requested>cancelled approved>in_transit in_transit>received"),
)
BONDED_COMPLIANCE_AUDIT = declare(
    "bonded_operations",
    "bonded_compliance_audit",
    "scheduled,in_progress,findings_raised,closed",
    "bonded_warehouse:ref:bonded_warehouse:r code:text:r auditor:text:r "
    "finding_count:count penalty_cents:cents audited_on:date",
    transitions=(
        "scheduled>in_progress scheduled>closed in_progress>findings_raised findings_raised>closed"
    ),
)

ENTITIES = (
    BONDED_WAREHOUSE,
    BONDED_STOCK_LOT,
    BONDED_RELEASE_ORDER,
    BOND_GUARANTEE_RECORD,
    BONDED_STOCK_COUNT,
    DUTY_SUSPENSION_ENTRY,
    BONDED_TRANSFER,
    BONDED_COMPLIANCE_AUDIT,
)
