"""Reports: currency_shipment_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "currency-shipment-logistics-pipeline": (
            "consignments_by_state=count:currency_shipment_consignment.state",
            "currency_shipment_vault_lot_by_vault_name="
            "count:currency_shipment_vault_lot.vault_name",
            "currency_shipment_authenticity_assay_by_state="
            "count:currency_shipment_authenticity_assay.state",
        ),
        "currency-shipment-logistics-by-currency-kind": (
            "freight_cents_by_currency_kind=totals:currency_shipment_consignment."
            "currency_kind:freight_cents:!cancelled",
            "freight_total_cents=money:currency_shipment_consignment.freight_cents:freight_known",
        ),
        "currency-shipment-logistics-vault-lot-costs": (
            "verified_currency_shipment_vault_lot_totals="
            "field_totals:currency_shipment_vault_lot(counting_cents,cassette_count):verified",
            "assay_cents_by_state=totals:currency_shipment_authenticity_assay.state:assay_cents",
        ),
    }
)
currency_shipment_logistics_pipeline = REGISTRY["currency-shipment-logistics-pipeline"]
currency_shipment_logistics_by_currency_kind = REGISTRY[
    "currency-shipment-logistics-by-currency-kind"
]
currency_shipment_logistics_vault_lot_costs = REGISTRY[
    "currency-shipment-logistics-vault-lot-costs"
]
