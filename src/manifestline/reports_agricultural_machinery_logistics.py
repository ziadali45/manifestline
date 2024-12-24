"""Reports: agricultural_machinery_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "agricultural-machinery-logistics-pipeline": (
            "consignments_by_state=count:farm_machinery_consignment.state",
            (
                "farm_machinery_spare_parts_kit_by_kit_kind="
                "count:farm_machinery_spare_parts_kit.kit_kind"
            ),
            (
                "farm_machinery_plant_health_inspection_by_state="
                "count:farm_machinery_plant_health_inspection.state"
            ),
        ),
        "agricultural-machinery-logistics-by-machine-kind": (
            (
                "freight_cents_by_machine_kind="
                "totals:farm_machinery_consignment.machine_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:farm_machinery_consignment.freight_cents:freight_known",
        ),
        "agricultural-machinery-logistics-spare-parts-kit-costs": (
            (
                "delivered_farm_machinery_spare_parts_kit_totals="
                "field_totals:farm_machinery_spare_parts_kit(kit_cents,kit_count):delivered"
            ),
            (
                "inspection_cents_by_state="
                "totals:farm_machinery_plant_health_inspection.state:inspection_cents"
            ),
        ),
    }
)
agricultural_machinery_logistics_pipeline = REGISTRY["agricultural-machinery-logistics-pipeline"]
agricultural_machinery_logistics_by_machine_kind = REGISTRY[
    "agricultural-machinery-logistics-by-machine-kind"
]
agricultural_machinery_logistics_spare_parts_kit_costs = REGISTRY[
    "agricultural-machinery-logistics-spare-parts-kit-costs"
]
