"""Reports: retail_seasonal, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "retail-seasonal-pipeline": (
            "consignments_by_state=count:seasonal_retail_consignment.state",
            "seasonal_display_unit_by_display_type=count:seasonal_display_unit.display_type",
            "seasonal_store_allocation_by_state=count:seasonal_store_allocation.state",
        ),
        "retail-seasonal-by-season": (
            "freight_cents_by_season=totals:seasonal_retail_consignment.season:freight_cents:!cancelled",
            "freight_total_cents=money:seasonal_retail_consignment.freight_cents:freight_known",
        ),
        "retail-seasonal-display-costs": (
            "installed_seasonal_display_unit_totals=field_totals:seasonal_display_unit(display_cents,store_count):installed",
            "allocation_cents_by_state=totals:seasonal_store_allocation.state:allocation_cents",
        ),
    }
)
retail_seasonal_pipeline = REGISTRY["retail-seasonal-pipeline"]
retail_seasonal_by_season = REGISTRY["retail-seasonal-by-season"]
retail_seasonal_display_costs = REGISTRY["retail-seasonal-display-costs"]
