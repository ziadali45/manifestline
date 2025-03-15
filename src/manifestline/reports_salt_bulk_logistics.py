"""Reports: salt_bulk_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "salt-bulk-logistics-pipeline": (
            "consignments_by_state=count:salt_bulk_consignment.state",
            "stockpile_lot_by_salt_pan_name=count:salt_stockpile_lot.salt_pan_name",
            "purity_assays_by_state=count:salt_purity_assay.state",
        ),
        "salt-bulk-logistics-by-salt-kind": (
            "freight_cents_by_salt_kind=totals:salt_bulk_consignment.salt_kind:freight_cents:!cancelled",
            "freight_total_cents=money:salt_bulk_consignment.freight_cents:freight_known",
        ),
        "salt-bulk-logistics-stockpile-lot-costs": (
            "loaded_stockpile_lot_totals=field_totals:salt_stockpile_lot(lot_cents,pile_count):loaded",
            "assay_cents_by_state=totals:salt_purity_assay.state:assay_cents",
        ),
    }
)
salt_bulk_logistics_pipeline = REGISTRY["salt-bulk-logistics-pipeline"]
salt_bulk_logistics_by_salt_kind = REGISTRY["salt-bulk-logistics-by-salt-kind"]
salt_bulk_logistics_stockpile_lot_costs = REGISTRY["salt-bulk-logistics-stockpile-lot-costs"]
