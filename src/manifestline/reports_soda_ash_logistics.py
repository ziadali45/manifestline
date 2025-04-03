"""Reports: soda_ash_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "soda-ash-logistics-pipeline": (
            "consignments_by_state=count:soda_ash_consignment.state",
            "silo_lot_by_plant_name=count:soda_ash_silo_lot.plant_name",
            "assays_by_state=count:soda_ash_assay_certificate.state",
        ),
        "soda-ash-logistics-by-soda-kind": (
            "freight_cents_by_soda_kind=totals:soda_ash_consignment.soda_kind:freight_cents:!cancelled",
            "freight_total_cents=money:soda_ash_consignment.freight_cents:freight_known",
        ),
        "soda-ash-logistics-silo-lot-costs": (
            "loaded_silo_lot_totals=field_totals:soda_ash_silo_lot(lot_cents,bag_count):loaded",
            "assay_cents_by_state=totals:soda_ash_assay_certificate.state:assay_cents",
        ),
    }
)
soda_ash_logistics_pipeline = REGISTRY["soda-ash-logistics-pipeline"]
soda_ash_logistics_by_soda_kind = REGISTRY["soda-ash-logistics-by-soda-kind"]
soda_ash_logistics_silo_lot_costs = REGISTRY["soda-ash-logistics-silo-lot-costs"]
