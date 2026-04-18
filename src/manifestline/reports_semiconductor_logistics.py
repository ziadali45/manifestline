"""Reports: semiconductor_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "semiconductor-logistics-pipeline": (
            "consignments_by_state=count:chip_consignment.state",
            "chip_wafer_lot_by_fab_name=count:chip_wafer_lot.fab_name",
            "chip_probe_test_by_state=count:chip_probe_test.state",
        ),
        "semiconductor-logistics-by-device-kind": (
            "freight_cents_by_device_kind=totals:"
            "chip_consignment.device_kind:freight_cents:!cancelled",
            "freight_total_cents=money:chip_consignment.freight_cents:freight_known",
        ),
        "semiconductor-logistics-wafer-lot-costs": (
            "accepted_chip_wafer_lot_totals="
            "field_totals:chip_wafer_lot(wafer_cents,cassette_count):accepted",
            "probing_cents_by_state=totals:chip_probe_test.state:probing_cents",
        ),
    }
)
semiconductor_logistics_pipeline = REGISTRY["semiconductor-logistics-pipeline"]
semiconductor_logistics_by_device_kind = REGISTRY["semiconductor-logistics-by-device-kind"]
semiconductor_logistics_wafer_lot_costs = REGISTRY["semiconductor-logistics-wafer-lot-costs"]
