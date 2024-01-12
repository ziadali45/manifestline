"""Catalogue declarations: hospital_equipment."""

from manifestline.declarations import declare

HOSPITAL_EQUIPMENT_CONSIGNMENT = declare(
    "hospital_equipment_consignment",
    "booked,dispatched,in_transit,delivered,installed,cancelled",
    "reference:text:r "
    "equipment_category:enum:imaging|surgical|sterilisation|beds|monitoring|dialysis:r "
    "priority:enum:routine|urgent|critical:r unit_count:count freight_cents:cents "
    "delivery_on:date",
    transitions="booked>dispatched booked>cancelled dispatched>in_transit "
    "in_transit>delivered delivered>installed",
)
HOSPITAL_INSTALLATION_PLAN = declare(
    "hospital_installation_plan",
    "planned,scheduled,installing,commissioned,postponed",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "ward_name:text:r engineer_count:count installation_cents:cents install_on:date",
    transitions="planned>scheduled planned>postponed postponed>scheduled "
    "scheduled>installing installing>commissioned",
)
HOSPITAL_STERILISATION_CYCLE = declare(
    "hospital_sterilisation_cycle",
    "queued,running,passed,failed",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "method:enum:autoclave|ethylene_oxide|plasma|chemical:r load_count:count "
    "sterilisation_cents:cents cycle_on:date",
    transitions="queued>running running>passed running>failed failed>queued",
)
HOSPITAL_CALIBRATION_RECORD = declare(
    "hospital_calibration_record",
    "due,in_progress,calibrated,failed,withdrawn",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "device_tag:text:r tolerance_bp:bp calibration_cents:cents calibrated_on:date",
    transitions="due>in_progress in_progress>calibrated in_progress>failed failed>withdrawn",
)
HOSPITAL_MAINTENANCE_CONTRACT = declare(
    "hospital_maintenance_contract",
    "drafted,signed,active,expired,terminated",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "provider_name:text:r cover_level:enum:basic|standard|comprehensive:r "
    "visit_count:count contract_cents:cents starts_on:date",
    transitions="drafted>signed drafted>terminated signed>active active>expired active>terminated",
)
HOSPITAL_LOAN_UNIT = declare(
    "hospital_loan_unit",
    "requested,approved,on_loan,returned,overdue",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "borrowing_ward:text:r loan_days:count deposit_cents:cents loaned_on:date",
    transitions="requested>approved approved>on_loan on_loan>returned on_loan>overdue "
    "overdue>returned",
)
HOSPITAL_DECOMMISSIONING = declare(
    "hospital_decommissioning",
    "flagged,assessed,removed,disposed,held",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "disposal_route:enum:resale|scrap|donation|hazardous_waste:r asset_count:count "
    "recovered_cents:cents removed_on:date",
    transitions="flagged>assessed assessed>removed assessed>held held>assessed removed>disposed",
)
HOSPITAL_ACCEPTANCE_TEST = declare(
    "hospital_acceptance_test",
    "scheduled,testing,accepted,rejected,retesting",
    "hospital_equipment_consignment:ref:hospital_equipment_consignment:r code:text:r "
    "test_standard:enum:iec60601|manufacturer|in_house:r fault_count:count "
    "test_cents:cents tested_on:date",
    transitions="scheduled>testing testing>accepted testing>rejected rejected>retesting "
    "retesting>testing",
)

ENTITIES = (
    HOSPITAL_EQUIPMENT_CONSIGNMENT,
    HOSPITAL_INSTALLATION_PLAN,
    HOSPITAL_STERILISATION_CYCLE,
    HOSPITAL_CALIBRATION_RECORD,
    HOSPITAL_MAINTENANCE_CONTRACT,
    HOSPITAL_LOAN_UNIT,
    HOSPITAL_DECOMMISSIONING,
    HOSPITAL_ACCEPTANCE_TEST,
)
