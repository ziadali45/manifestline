"""Reports: barley_malt_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "barley-malt-logistics-pipeline": (
            "shipments_by_state=count:barley_malt_shipment.state",
            "lots_by_malthouse_name=count:barley_malting_lot.malthouse_name",
            "assays_by_state=count:barley_malt_analysis_certificate.state",
        ),
        "barley-malt-logistics-by-malt-kind": (
            "by_malt_kind=totals:barley_malt_shipment.malt_kind:freight_cents:!cancelled",
            "freight_total_cents=money:barley_malt_shipment.freight_cents:freight_known",
        ),
        "barley-malt-logistics-lot-costs": (
            "lot_totals=field_totals:barley_malting_lot(malting_cents,bag_count):bagged",
            "assay_cents_by_state=totals:barley_malt_analysis_certificate.state:analysis_cents",
        ),
    }
)
barley_malt_logistics_pipeline = REGISTRY["barley-malt-logistics-pipeline"]
barley_malt_logistics_by_malt_kind = REGISTRY["barley-malt-logistics-by-malt-kind"]
barley_malt_logistics_lot_costs = REGISTRY["barley-malt-logistics-lot-costs"]
