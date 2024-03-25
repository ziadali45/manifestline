"""Reports: equine_transport, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "equine-transport-pipeline": (
            "consignments_by_state=count:equine_consignment.state",
            "equine_vet_check_by_check_kind=count:equine_vet_check.check_kind",
            "equine_passport_check_by_state=count:equine_passport_check.state",
        ),
        "equine-transport-by-horse-class": (
            "freight_cents_by_horse_class=totals:equine_consignment.horse_class:"
            "freight_cents:!cancelled",
            "freight_total_cents=money:equine_consignment.freight_cents:freight_known",
        ),
        "equine-transport-vet-check-costs": (
            "passed_equine_vet_check_totals=field_totals:"
            "equine_vet_check(check_cents,examined_count):passed",
            "verification_cents_by_state=totals:equine_passport_check.state:verification_cents",
        ),
    }
)
equine_transport_pipeline = REGISTRY["equine-transport-pipeline"]
equine_transport_by_horse_class = REGISTRY["equine-transport-by-horse-class"]
equine_transport_vet_check_costs = REGISTRY["equine-transport-vet-check-costs"]
