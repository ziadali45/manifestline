"""Reports: coir_fibre_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "coir-fibre-logistics-pipeline": (
            "consignments_by_state=count:coir_consignment.state",
            "coir_husk_lot_by_grove_name=count:coir_husk_lot.grove_name",
            "coir_salt_assay_by_state=count:coir_salt_assay.state",
        ),
        "coir-fibre-logistics-by-coir-kind": (
            "freight_cents_by_coir_kind=totals:coir_consignment.coir_kind:freight_cents:!cancelled",
            "freight_total_cents=money:coir_consignment.freight_cents:freight_known",
        ),
        "coir-fibre-logistics-husk-lot-costs": (
            "defibred_coir_husk_lot_totals="
            "field_totals:coir_husk_lot(husk_cents,bale_count):defibred",
            "salt_testing_cents_by_state=totals:coir_salt_assay.state:salt_testing_cents",
        ),
    }
)
coir_fibre_logistics_pipeline = REGISTRY["coir-fibre-logistics-pipeline"]
coir_fibre_logistics_by_coir_kind = REGISTRY["coir-fibre-logistics-by-coir-kind"]
coir_fibre_logistics_husk_lot_costs = REGISTRY["coir-fibre-logistics-husk-lot-costs"]
