"""Reports: hospital_equipment, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "hospital-equipment-pipeline": (
            "consignments_by_state=count:hospital_equipment_consignment.state",
            "hospital_maintenance_contract_by_cover_level=count:hospital_maintenance_contract.cover_level",
            "hospital_installation_plan_by_state=count:hospital_installation_plan.state",
        ),
        "hospital-equipment-by-category": (
            "freight_cents_by_equipment_category=totals:hospital_equipment_consignment.equipment_category:freight_cents:!cancelled",
            "freight_total_cents=money:hospital_equipment_consignment.freight_cents:freight_known",
        ),
        "hospital-equipment-contract-costs": (
            "active_hospital_maintenance_contract_totals=field_totals:hospital_maintenance_contract(contract_cents,visit_count):active",
            "installation_cents_by_state=totals:hospital_installation_plan.state:installation_cents",
        ),
    }
)
hospital_equipment_pipeline = REGISTRY["hospital-equipment-pipeline"]
hospital_equipment_by_category = REGISTRY["hospital-equipment-by-category"]
hospital_equipment_contract_costs = REGISTRY["hospital-equipment-contract-costs"]
