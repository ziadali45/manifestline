"""Reports: lng_terminal_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "lng-terminal-operations-pipeline": (
            "cargoes_by_state=count:lng_cargo.state",
            "lng_regasification_run_by_vaporiser_kind=count:lng_regasification_run.vaporiser_kind",
            "lng_gas_quality_test_by_state=count:lng_gas_quality_test.state",
        ),
        "lng-terminal-operations-by-trade-kind": (
            "freight_cents_by_trade_kind=totals:lng_cargo.trade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:lng_cargo.freight_cents:freight_known",
        ),
        "lng-terminal-operations-sendout-costs": (
            (
                "completed_lng_regasification_run_totals="
                "field_totals:lng_regasification_run(sendout_grams,regasification_cents):completed"
            ),
            "test_cents_by_state=totals:lng_gas_quality_test.state:test_cents",
        ),
    }
)
lng_terminal_operations_pipeline = REGISTRY["lng-terminal-operations-pipeline"]
lng_terminal_operations_by_trade_kind = REGISTRY["lng-terminal-operations-by-trade-kind"]
lng_terminal_operations_sendout_costs = REGISTRY["lng-terminal-operations-sendout-costs"]
