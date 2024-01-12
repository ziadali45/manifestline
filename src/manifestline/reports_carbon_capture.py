"""Reports: carbon_capture, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "carbon-capture-pipeline": (
            "consignments_by_state=count:co2_capture_consignment.state",
            "co2_purity_assay_by_assay_method=count:co2_purity_assay.assay_method",
            "co2_pipeline_booking_by_state=count:co2_pipeline_booking.state",
        ),
        "carbon-capture-by-source": (
            "freight_cents_by_source_type=totals:co2_capture_consignment.source_type:freight_cents:!cancelled",
            "freight_total_cents=money:co2_capture_consignment.freight_cents:freight_known",
        ),
        "carbon-capture-injection-costs": (
            "certified_co2_purity_assay_totals=field_totals:co2_purity_assay(assay_cents,impurity_count):certified",
            "booking_cents_by_state=totals:co2_pipeline_booking.state:booking_cents",
        ),
    }
)
carbon_capture_pipeline = REGISTRY["carbon-capture-pipeline"]
carbon_capture_by_source = REGISTRY["carbon-capture-by-source"]
carbon_capture_injection_costs = REGISTRY["carbon-capture-injection-costs"]
