"""Reports: livestock_shipping, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "livestock-shipping-pipeline": (
            "consignments_by_state=count:livestock_consignment.state",
            "livestock_feed_reserve_by_feed_kind=count:livestock_feed_reserve.feed_kind",
            "livestock_welfare_inspection_by_state=count:livestock_welfare_inspection.state",
        ),
        "livestock-shipping-by-species": (
            (
                "freight_cents_by_species="
                "totals:livestock_consignment.species:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:livestock_consignment.freight_cents:freight_known",
        ),
        "livestock-shipping-deck-costs": (
            (
                "loaded_livestock_deck_plan_totals="
                "field_totals:livestock_deck_plan(fitting_cents,pen_count):loaded"
            ),
            "inspection_cents_by_state=totals:livestock_welfare_inspection.state:inspection_cents",
        ),
    }
)
livestock_shipping_pipeline = REGISTRY["livestock-shipping-pipeline"]
livestock_shipping_by_species = REGISTRY["livestock-shipping-by-species"]
livestock_shipping_deck_costs = REGISTRY["livestock-shipping-deck-costs"]
