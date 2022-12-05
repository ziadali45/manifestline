"""Catalogue declarations: dry_bulk."""

from manifestline.declarations import declare

DRY_BULK_VOYAGE = declare(
    "dry_bulk",
    "dry_bulk_voyage",
    "planned,loading,loaded,sailing,discharging,completed,cancelled",
    "reference:text:r carrier:ref:carrier vessel_name:text:r load_port:text:r "
    "discharge_port:text:r cargo_type:enum:grain|coal|ore|fertiliser|cement:r "
    "freight_cents:cents laycan_on:date",
    transitions="planned>loading planned>cancelled loading>loaded loaded>sailing "
    "sailing>discharging discharging>completed",
)
DRY_BULK_CARGO_LOT = declare(
    "dry_bulk",
    "dry_bulk_cargo_lot",
    "booked,stockpiled,loading,loaded,discharged,short_landed",
    "dry_bulk_voyage:ref:dry_bulk_voyage:r code:text:r commodity:text:r "
    "quantity_grams:grams:r moisture_bp:bp value_cents:cents",
    transitions="booked>stockpiled stockpiled>loading loading>loaded loaded>discharged "
    "loaded>short_landed",
)
DRY_BULK_HOLD_INSPECTION = declare(
    "dry_bulk",
    "dry_bulk_hold_inspection",
    "scheduled,inspecting,passed,failed,closed",
    "dry_bulk_voyage:ref:dry_bulk_voyage:r code:text:r hold_number:count:r "
    "inspector:text:r finding_count:count fee_cents:cents inspected_on:date",
    transitions="scheduled>inspecting inspecting>passed inspecting>failed passed>closed "
    "failed>closed",
)
DRY_BULK_LOADING_RECORD = declare(
    "dry_bulk",
    "dry_bulk_loading_record",
    "scheduled,loading,completed,delayed",
    "dry_bulk_cargo_lot:ref:dry_bulk_cargo_lot:r code:text:r "
    "loader_name:text:r berth:text loaded_grams:grams cost_cents:cents "
    "loaded_on:date",
    transitions="scheduled>loading loading>completed loading>delayed delayed>loading",
)
DRY_BULK_DISCHARGE_RECORD = declare(
    "dry_bulk",
    "dry_bulk_discharge_record",
    "scheduled,discharging,completed,delayed",
    "dry_bulk_cargo_lot:ref:dry_bulk_cargo_lot:r code:text:r receiver:text:r "
    "discharged_grams:grams shortage_bp:bp cost_cents:cents "
    "discharged_on:date",
    transitions="scheduled>discharging discharging>completed discharging>delayed "
    "delayed>discharging",
)
DRY_BULK_DRAFT_READING = declare(
    "dry_bulk",
    "dry_bulk_draft_reading",
    "recorded,calculated,verified,disputed",
    "dry_bulk_voyage:ref:dry_bulk_voyage:r code:text:r draft_forward_mm:mm:r "
    "draft_aft_mm:mm:r displacement_grams:grams surveyor:text read_on:date",
    transitions="recorded>calculated calculated>verified calculated>disputed disputed>calculated",
)
DRY_BULK_STOCKPILE = declare(
    "dry_bulk",
    "dry_bulk_stockpile",
    "registered,building,ready,loading,depleted",
    "dry_bulk_cargo_lot:ref:dry_bulk_cargo_lot:r code:text:r yard_name:text:r "
    "pile_grams:grams:r covered:bool stored_on:date",
    transitions="registered>building building>ready ready>loading loading>depleted",
)
DRY_BULK_SAMPLE_ANALYSIS = declare(
    "dry_bulk",
    "dry_bulk_sample_analysis",
    "sampled,analysing,reported,disputed,closed",
    "dry_bulk_cargo_lot:ref:dry_bulk_cargo_lot:r code:text:r "
    "laboratory:text:r moisture_bp:bp protein_bp:bp fee_cents:cents "
    "sampled_on:date",
    transitions="sampled>analysing analysing>reported reported>disputed reported>closed "
    "disputed>closed",
)

ENTITIES = (
    DRY_BULK_VOYAGE,
    DRY_BULK_CARGO_LOT,
    DRY_BULK_HOLD_INSPECTION,
    DRY_BULK_LOADING_RECORD,
    DRY_BULK_DISCHARGE_RECORD,
    DRY_BULK_DRAFT_READING,
    DRY_BULK_STOCKPILE,
    DRY_BULK_SAMPLE_ANALYSIS,
)
