"""Reports: port_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "terminal-call-pipeline",
            (
                ("calls_by_state", "count", "terminal_call", "state"),
                ("calls_by_terminal", "count", "terminal_call", "terminal"),
                ("gate_passes_by_state", "count", "gate_pass", "state"),
            ),
        ),
        (
            "terminal-charges-by-type",
            (
                (
                    "charge_cents_by_type",
                    "totals",
                    "terminal_charge",
                    "charge_type",
                    "amount_cents",
                    (),
                ),
                ("charge_total_cents", "money", "terminal_charge", "amount_cents", "charge_known"),
            ),
        ),
        (
            "port-moves",
            (
                (
                    "discharge_totals",
                    "field_totals",
                    "discharge_list",
                    ("containers", "handling_cents"),
                    (),
                ),
                ("load_totals", "field_totals", "load_list", ("containers", "handling_cents"), ()),
                ("labour_cents_by_shift", "totals", "stevedore_order", "shift", "labour_cents", ()),
            ),
        ),
    )
)
terminal_call_pipeline = REGISTRY["terminal-call-pipeline"]
terminal_charges_by_type = REGISTRY["terminal-charges-by-type"]
port_moves = REGISTRY["port-moves"]
