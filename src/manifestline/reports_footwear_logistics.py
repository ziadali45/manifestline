"""Reports: footwear_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "footwear-logistics-pipeline": (
            "consignments_by_state=count:footwear_consignment.state",
            "footwear_store_allocation_by_store_name=count:footwear_store_allocation.store_name",
            "footwear_carton_qc_by_state=count:footwear_carton_qc.state",
        ),
        "footwear-logistics-by-footwear-kind": (
            "freight_cents_by_footwear_kind=totals:"
            "footwear_consignment.footwear_kind:freight_cents:!cancelled",
            "freight_total_cents=money:footwear_consignment.freight_cents:freight_known",
        ),
        "footwear-logistics-allocation-costs": (
            "shipped_footwear_store_allocation_totals=field_totals:"
            "footwear_store_allocation(allocation_cents,allocated_pair_count):shipped",
            "qc_cents_by_state=totals:footwear_carton_qc.state:qc_cents",
        ),
    }
)
footwear_logistics_pipeline = REGISTRY["footwear-logistics-pipeline"]
footwear_logistics_by_footwear_kind = REGISTRY["footwear-logistics-by-footwear-kind"]
footwear_logistics_allocation_costs = REGISTRY["footwear-logistics-allocation-costs"]
