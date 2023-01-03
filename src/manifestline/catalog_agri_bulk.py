"""Catalogue declarations: agri_bulk."""

from manifestline.declarations import declare

AGRI_BULK_SHIPMENT = declare(
    "agri_bulk",
    "agri_bulk_shipment",
    "planned,loading,in_transit,discharging,delivered,cancelled",
    "reference:text:r shipment:ref:shipment commodity:text:r "
    "cargo_type:enum:grain|oilseed|fertilizer|feed|sugar:r "
    "quantity_grams:grams:r freight_cents:cents load_on:date "
    "discharge_on:date",
    transitions="planned>loading planned>cancelled loading>in_transit "
    "in_transit>discharging discharging>delivered",
)
GRAIN_SILO_LOT = declare(
    "agri_bulk",
    "grain_silo_lot",
    "received,stored,blended,dispatched,depleted",
    "agri_bulk_shipment:ref:agri_bulk_shipment:r code:text:r silo_name:text:r "
    "quantity_grams:grams:r moisture_bp:bp storage_cents:cents "
    "received_on:date",
    transitions="received>stored stored>blended stored>dispatched blended>dispatched "
    "dispatched>depleted",
)
AGRI_LOAD_SURVEY = declare(
    "agri_bulk",
    "agri_load_survey",
    "instructed,surveying,reported,accepted,disputed",
    "agri_bulk_shipment:ref:agri_bulk_shipment:r code:text:r surveyor:text "
    "loaded_grams:grams:r draft_mm:mm fee_cents:cents surveyed_on:date",
    transitions="instructed>surveying surveying>reported reported>accepted reported>disputed",
)
GRAIN_MOISTURE_TEST = declare(
    "agri_bulk",
    "grain_moisture_test",
    "requested,testing,passed,failed,reported",
    "grain_silo_lot:ref:grain_silo_lot:r code:text:r lab_name:text "
    "moisture_bp:bp:r protein_bp:bp fee_cents:cents tested_on:date",
    transitions="requested>testing testing>passed testing>failed passed>reported failed>reported",
)
AGRI_HOLD_INSPECTION = declare(
    "agri_bulk",
    "agri_hold_inspection",
    "scheduled,inspecting,passed,failed,closed",
    "agri_bulk_shipment:ref:agri_bulk_shipment:r code:text:r "
    "vessel_name:text:r hold_count:count:r inspector:text fee_cents:cents "
    "inspected_on:date",
    transitions="scheduled>inspecting inspecting>passed inspecting>failed passed>closed "
    "failed>closed",
)
FERTILIZER_BULK_LOT = declare(
    "agri_bulk",
    "fertilizer_bulk_lot",
    "received,stored,bagged,dispatched,rejected",
    "agri_bulk_shipment:ref:agri_bulk_shipment:r code:text:r "
    "product_name:text:r quantity_grams:grams:r bag_count:count "
    "value_cents:cents received_on:date",
    transitions="received>stored received>rejected stored>bagged stored>dispatched "
    "bagged>dispatched",
)
GRAIN_FUMIGATION_RECORD = declare(
    "agri_bulk",
    "grain_fumigation_record",
    "planned,treating,aerating,cleared,failed",
    "grain_silo_lot:ref:grain_silo_lot:r code:text:r treatment_name:text:r "
    "dose_grams:grams cost_cents:cents treated_on:date clearance_on:date",
    transitions="planned>treating treating>aerating treating>failed aerating>cleared",
)
BULK_DISCHARGE_RECORD = declare(
    "agri_bulk",
    "bulk_discharge_record",
    "planned,discharging,completed,short_landed,closed",
    "agri_bulk_shipment:ref:agri_bulk_shipment:r code:text:r "
    "terminal_name:text:r discharged_grams:grams:r shortfall_bp:bp "
    "discharge_cents:cents discharged_on:date",
    transitions="planned>discharging discharging>completed discharging>short_landed "
    "completed>closed short_landed>closed",
)

ENTITIES = (
    AGRI_BULK_SHIPMENT,
    GRAIN_SILO_LOT,
    AGRI_LOAD_SURVEY,
    GRAIN_MOISTURE_TEST,
    AGRI_HOLD_INSPECTION,
    FERTILIZER_BULK_LOT,
    GRAIN_FUMIGATION_RECORD,
    BULK_DISCHARGE_RECORD,
)
