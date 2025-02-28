"""Reports: ammonia_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "ammonia-logistics-pipeline": (
            "consignments_by_state=count:ammonia_consignment.state",
            "ammonia_refrigerated_lot_by_plant_name=count:ammonia_refrigerated_lot.plant_name",
            "ammonia_purity_assay_by_state=count:ammonia_purity_assay.state",
        ),
        "ammonia-logistics-by-ammonia-kind": (
            (
                "freight_cents_by_ammonia_kind="
                "totals:ammonia_consignment.ammonia_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:ammonia_consignment.freight_cents:freight_known",
        ),
        "ammonia-logistics-ammonia-refrigerated-lot-costs": (
            (
                "shipped_ammonia_refrigerated_lot_totals="
                "field_totals:ammonia_refrigerated_lot(lot_cents,tank_count):shipped"
            ),
            "test_cents_by_state=totals:ammonia_purity_assay.state:test_cents",
        ),
    }
)
ammonia_logistics_pipeline = REGISTRY["ammonia-logistics-pipeline"]
ammonia_logistics_by_ammonia_kind = REGISTRY["ammonia-logistics-by-ammonia-kind"]
ammonia_logistics_ammonia_refrigerated_lot_costs = REGISTRY[
    "ammonia-logistics-ammonia-refrigerated-lot-costs"
]
