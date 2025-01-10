"""Reports: spice_trade_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "spice-trade-logistics-pipeline": (
            "consignments_by_state=count:spice_consignment.state",
            "spice_bag_lot_by_grade_name=count:spice_bag_lot.grade_name",
            "spice_residue_test_by_state=count:spice_residue_test.state",
        ),
        "spice-trade-logistics-by-spice-kind": (
            (
                "freight_cents_by_spice_kind="
                "totals:spice_consignment.spice_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:spice_consignment.freight_cents:freight_known",
        ),
        "spice-trade-logistics-bag-lot-costs": (
            "shipped_spice_bag_lot_totals=field_totals:spice_bag_lot(lot_cents,bag_count):shipped",
            "test_cents_by_state=totals:spice_residue_test.state:test_cents",
        ),
    }
)
spice_trade_logistics_pipeline = REGISTRY["spice-trade-logistics-pipeline"]
spice_trade_logistics_by_spice_kind = REGISTRY["spice-trade-logistics-by-spice-kind"]
spice_trade_logistics_bag_lot_costs = REGISTRY["spice-trade-logistics-bag-lot-costs"]
