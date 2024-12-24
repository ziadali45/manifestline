"""Reports: general_average_adjustment, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "general-average-adjustment-pipeline": (
            "cases_by_state=count:general_average_case.state",
            "general_average_bond_by_bond_kind=count:general_average_bond.bond_kind",
            "general_average_expenditure_by_state=count:general_average_expenditure.state",
        ),
        "general-average-adjustment-by-casualty-kind": (
            (
                "freight_cents_by_casualty_kind="
                "totals:general_average_case.casualty_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:general_average_case.freight_cents:freight_known",
        ),
        "general-average-adjustment-bond-costs": (
            (
                "released_general_average_bond_totals="
                "field_totals:general_average_bond(bond_cents,contributory_value_cents):released"
            ),
            "claimed_cents_by_state=totals:general_average_expenditure.state:claimed_cents",
        ),
    }
)
general_average_adjustment_pipeline = REGISTRY["general-average-adjustment-pipeline"]
general_average_adjustment_by_casualty_kind = REGISTRY[
    "general-average-adjustment-by-casualty-kind"
]
general_average_adjustment_bond_costs = REGISTRY["general-average-adjustment-bond-costs"]
