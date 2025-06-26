"""Reports: lithium_brine_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "lithium-brine-logistics-pipeline": (
            "consignments_by_state=count:lithium_brine_consignment.state",
            "lithium_carbonate_lot_by_plant_name=count:lithium_carbonate_lot.plant_name",
            "lithium_brine_assay_certificate_by_state=count:lithium_brine_assay_certificate.state",
        ),
        "lithium-brine-logistics-by-brine-kind": (
            (
                "freight_cents_by_brine_kind="
                "totals:lithium_brine_consignment.brine_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:lithium_brine_consignment.freight_cents:freight_known",
        ),
        "lithium-brine-logistics-lithium-carbonate-lot-costs": (
            (
                "shipped_lithium_carbonate_lot_totals="
                "field_totals:lithium_carbonate_lot(lot_cents,bag_count):shipped"
            ),
            "test_cents_by_state=totals:lithium_brine_assay_certificate.state:test_cents",
        ),
    }
)
lithium_brine_logistics_pipeline = REGISTRY["lithium-brine-logistics-pipeline"]
lithium_brine_logistics_by_brine_kind = REGISTRY["lithium-brine-logistics-by-brine-kind"]
lithium_brine_logistics_lithium_carbonate_lot_costs = REGISTRY[
    "lithium-brine-logistics-lithium-carbonate-lot-costs"
]
