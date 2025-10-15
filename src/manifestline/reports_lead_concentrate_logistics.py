"""Reports: lead_concentrate_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "lead-concentrate-logistics-pipeline": (
            "consignments_by_state=count:lead_concentrate_consignment.state",
            "lead_concentrate_stockpile_lot_by_terminal_name="
            "count:lead_concentrate_stockpile_lot.terminal_name",
            "lead_concentrate_assay_certificate_by_state="
            "count:lead_concentrate_assay_certificate.state",
        ),
        "lead-concentrate-logistics-by-concentrate-kind": (
            "freight_cents_by_concentrate_kind="
            "totals:lead_concentrate_consignment.concentrate_kind:freight_cents:!cancelled",
            "freight_total_cents=money:lead_concentrate_consignment.freight_cents:freight_known",
        ),
        "lead-concentrate-logistics-stockpile-lot-costs": (
            "loaded_lead_concentrate_stockpile_lot_totals="
            "field_totals:lead_concentrate_stockpile_lot(lot_cents,bag_count):loaded",
            "assay_cents_by_state=totals:lead_concentrate_assay_certificate.state:assay_cents",
        ),
    }
)
lead_concentrate_logistics_pipeline = REGISTRY["lead-concentrate-logistics-pipeline"]
lead_concentrate_logistics_by_concentrate_kind = REGISTRY[
    "lead-concentrate-logistics-by-concentrate-kind"
]
lead_concentrate_logistics_stockpile_lot_costs = REGISTRY[
    "lead-concentrate-logistics-stockpile-lot-costs"
]
