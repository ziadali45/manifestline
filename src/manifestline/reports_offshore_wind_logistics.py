"""Reports: offshore_wind_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "offshore-wind-logistics-pipeline": (
            "campaigns_by_state=count:offshore_wind_campaign.state",
            "offshore_wind_blade_lift_by_crane_kind=count:offshore_wind_blade_lift.crane_kind",
            (
                "offshore_wind_foundation_install_by_state=count:"
                "offshore_wind_foundation_install.state"
            ),
        ),
        "offshore-wind-logistics-by-turbine-model": (
            (
                "freight_cents_by_turbine_model=totals:"
                "offshore_wind_campaign.turbine_model:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:offshore_wind_campaign.freight_cents:freight_known",
        ),
        "offshore-wind-logistics-blade-lift-costs": (
            (
                "inspected_offshore_wind_blade_lift_totals=field_totals:"
                "offshore_wind_blade_lift(lift_cents,sling_count):inspected"
            ),
            "install_cents_by_state=totals:offshore_wind_foundation_install.state:install_cents",
        ),
    }
)
offshore_wind_logistics_pipeline = REGISTRY["offshore-wind-logistics-pipeline"]
offshore_wind_logistics_by_turbine_model = REGISTRY["offshore-wind-logistics-by-turbine-model"]
offshore_wind_logistics_blade_lift_costs = REGISTRY["offshore-wind-logistics-blade-lift-costs"]
