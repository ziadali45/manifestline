"""Reports: frozen_meat_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "frozen-meat-logistics-pipeline": (
            "consignments_by_state=count:frozen_meat_consignment.state",
            "frozen_meat_carton_lot_by_lot_form=count:frozen_meat_carton_lot.lot_form",
            (
                "frozen_meat_veterinary_certificate_by_state="
                "count:frozen_meat_veterinary_certificate.state"
            ),
        ),
        "frozen-meat-logistics-by-meat-kind": (
            (
                "freight_cents_by_meat_kind="
                "totals:frozen_meat_consignment.meat_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:frozen_meat_consignment.freight_cents:freight_known",
        ),
        "frozen-meat-logistics-lot-costs": (
            (
                "shipped_frozen_meat_carton_lot_totals="
                "field_totals:frozen_meat_carton_lot(lot_cents,carton_count):shipped"
            ),
            (
                "certificate_cents_by_state="
                "totals:frozen_meat_veterinary_certificate.state:certificate_cents"
            ),
        ),
    }
)
frozen_meat_logistics_pipeline = REGISTRY["frozen-meat-logistics-pipeline"]
frozen_meat_logistics_by_meat_kind = REGISTRY["frozen-meat-logistics-by-meat-kind"]
frozen_meat_logistics_lot_costs = REGISTRY["frozen-meat-logistics-lot-costs"]
