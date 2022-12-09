"""Catalogue declarations: gas_cargo."""

from manifestline.declarations import declare

GAS_CARGO_SHIPMENT = declare(
    "gas_cargo",
    "gas_cargo_shipment",
    "planned,loaded,in_transit,held,discharged,cancelled",
    "reference:text:r shipment:ref:shipment gas_name:text:r "
    "cargo_form:enum:lng|lpg|compressed|refrigerated:r "
    "cylinder_count:count:r freight_cents:cents load_on:date "
    "discharge_on:date",
    transitions="planned>loaded planned>cancelled loaded>in_transit in_transit>discharged "
    "in_transit>held held>discharged held>cancelled",
)
GAS_CYLINDER_BATCH = declare(
    "gas_cargo",
    "gas_cylinder_batch",
    "registered,filled,dispatched,returned,retired",
    "gas_cargo_shipment:ref:gas_cargo_shipment:r code:text:r "
    "cylinder_count:count:r test_pressure_bar:count fill_bp:bp "
    "value_cents:cents filled_on:date",
    transitions="registered>filled filled>dispatched dispatched>returned returned>filled "
    "filled>retired",
)
GAS_PURITY_ASSAY = declare(
    "gas_cargo",
    "gas_purity_assay",
    "sampled,analysing,certified,failed",
    "gas_cargo_shipment:ref:gas_cargo_shipment:r code:text:r "
    "methane_bp:bp:r moisture_ppm:count lab_name:text fee_cents:cents "
    "sampled_on:date",
    transitions="sampled>analysing analysing>certified analysing>failed",
)
BOIL_OFF_RECORD = declare(
    "gas_cargo",
    "boil_off_record",
    "open,assessed,claimed,closed",
    "gas_cargo_shipment:ref:gas_cargo_shipment:r code:text:r "
    "loss_grams:grams:r loss_bp:bp cargo_value_cents:cents "
    "recorded_on:date",
    transitions="open>assessed assessed>claimed assessed>closed claimed>closed",
)
GAS_TERMINAL_SLOT = declare(
    "gas_cargo",
    "gas_terminal_slot",
    "requested,confirmed,used,released,cancelled",
    "code:text:r terminal_name:text:r berth:text window_hours:count:r fee_cents:cents slot_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>used "
    "confirmed>cancelled used>released",
)
CRYOGENIC_TANK_INSPECTION = declare(
    "gas_cargo",
    "cryogenic_tank_inspection",
    "scheduled,inspecting,passed,failed",
    "code:text:r tank_serial:text:r insulation_mm:mm vacuum_bp:bp "
    "fee_cents:cents inspected_on:date next_due_on:date",
    transitions="scheduled>inspecting inspecting>passed inspecting>failed",
)
GAS_ODORISATION_RECORD = declare(
    "gas_cargo",
    "gas_odorisation_record",
    "planned,dosed,verified,rejected",
    "gas_cargo_shipment:ref:gas_cargo_shipment:r code:text:r "
    "odorant_name:text:r dose_grams:grams cost_cents:cents dosed_on:date",
    transitions="planned>dosed dosed>verified dosed>rejected",
)
GAS_SUPPLY_NOMINATION = declare(
    "gas_cargo",
    "gas_supply_nomination",
    "nominated,confirmed,delivered,short,cancelled",
    "shipper:ref:shipper code:text:r nominated_grams:grams:r "
    "tolerance_bp:bp contract_value_cents:cents delivery_on:date",
    transitions="nominated>confirmed nominated>cancelled confirmed>delivered confirmed>short",
)

ENTITIES = (
    GAS_CARGO_SHIPMENT,
    GAS_CYLINDER_BATCH,
    GAS_PURITY_ASSAY,
    BOIL_OFF_RECORD,
    GAS_TERMINAL_SLOT,
    CRYOGENIC_TANK_INSPECTION,
    GAS_ODORISATION_RECORD,
    GAS_SUPPLY_NOMINATION,
)
