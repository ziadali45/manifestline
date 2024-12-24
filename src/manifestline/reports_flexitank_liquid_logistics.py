"""Reports: flexitank_liquid_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "flexitank-liquid-logistics-pipeline": (
            "shipments_by_state=count:flexitank_shipment.state",
            (
                "flexitank_disposal_certificate_by_disposal_kind="
                "count:flexitank_disposal_certificate.disposal_kind"
            ),
            (
                "flexitank_container_suitability_check_by_state="
                "count:flexitank_container_suitability_check.state"
            ),
        ),
        "flexitank-liquid-logistics-by-liquid-kind": (
            (
                "freight_cents_by_liquid_kind="
                "totals:flexitank_shipment.liquid_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:flexitank_shipment.freight_cents:freight_known",
        ),
        "flexitank-liquid-logistics-disposal-costs": (
            (
                "certified_flexitank_disposal_certificate_totals="
                "field_totals:flexitank_disposal_certificate(disposal_cents,tank_count):certified"
            ),
            "check_cents_by_state=totals:flexitank_container_suitability_check.state:check_cents",
        ),
    }
)
flexitank_liquid_logistics_pipeline = REGISTRY["flexitank-liquid-logistics-pipeline"]
flexitank_liquid_logistics_by_liquid_kind = REGISTRY["flexitank-liquid-logistics-by-liquid-kind"]
flexitank_liquid_logistics_disposal_costs = REGISTRY["flexitank-liquid-logistics-disposal-costs"]
