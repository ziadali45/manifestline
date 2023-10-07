"""Reports: orchestra_touring, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "orchestra-touring-pipeline": (
            "consignments_by_state=count:orchestra_tour_consignment.state",
            "rehearsal_bookings_by_session=count:orchestra_rehearsal_booking.session",
            "musician_transfers_by_state=count:orchestra_musician_transfer.state",
        ),
        "orchestra-touring-by-ensemble": (
            "freight_by_ensemble=totals:orchestra_tour_consignment.ensemble:freight_cents:!cancelled",
            "freight_total_cents=money:orchestra_tour_consignment.freight_cents:freight_known",
        ),
        "orchestra-touring-instrument-costs": (
            (
                "loaded_instrument_totals=field_totals:orchestra_instrument_case("
                "handling_cents,case_weight_grams):loaded"
            ),
            "transfer_cents_by_state=totals:orchestra_musician_transfer.state:transfer_cents",
        ),
    }
)
orchestra_touring_pipeline = REGISTRY["orchestra-touring-pipeline"]
orchestra_touring_by_ensemble = REGISTRY["orchestra-touring-by-ensemble"]
orchestra_touring_instrument_costs = REGISTRY["orchestra-touring-instrument-costs"]
