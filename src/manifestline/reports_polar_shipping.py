"""Reports: polar_shipping, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "polar-shipping-pipeline": (
            "voyages_by_state=count:polar_voyage.state",
            "polar_cold_weather_kit_by_kit_kind=count:polar_cold_weather_kit.kit_kind",
            "polar_fuel_cache_by_state=count:polar_fuel_cache.state",
        ),
        "polar-shipping-by-vessel-class": (
            (
                "freight_cents_by_vessel_class=totals:polar_voyage.vessel_class:"
                "freight_cents:!cancelled"
            ),
            "freight_total_cents=money:polar_voyage.freight_cents:freight_known",
        ),
        "polar-shipping-kit-costs": (
            (
                "deployed_polar_cold_weather_kit_totals=field_totals:"
                "polar_cold_weather_kit(kit_cents,suit_count):deployed"
            ),
            "cache_cents_by_state=totals:polar_fuel_cache.state:cache_cents",
        ),
    }
)
polar_shipping_pipeline = REGISTRY["polar-shipping-pipeline"]
polar_shipping_by_vessel_class = REGISTRY["polar-shipping-by-vessel-class"]
polar_shipping_kit_costs = REGISTRY["polar-shipping-kit-costs"]
