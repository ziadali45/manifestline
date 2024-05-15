"""Reports: port_state_control, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "port-state-control-pipeline": (
            "inspections_by_state=count:port_state_inspection.state",
            "port_state_detention_order_by_ground=count:port_state_detention_order.ground",
            "port_state_rectification_by_state=count:port_state_rectification.state",
        ),
        "port-state-control-by-regime": (
            "freight_cents_by_regime=totals:port_state_inspection.regime:freight_cents:!cancelled",
            "freight_total_cents=money:port_state_inspection.freight_cents:freight_known",
        ),
        "port-state-control-detention-costs": (
            (
                "lifted_port_state_detention_order_totals="
                "field_totals:port_state_detention_order(detention_cents,detention_days):lifted"
            ),
            "repair_cents_by_state=totals:port_state_rectification.state:repair_cents",
        ),
    }
)
port_state_control_pipeline = REGISTRY["port-state-control-pipeline"]
port_state_control_by_regime = REGISTRY["port-state-control-by-regime"]
port_state_control_detention_costs = REGISTRY["port-state-control-detention-costs"]
