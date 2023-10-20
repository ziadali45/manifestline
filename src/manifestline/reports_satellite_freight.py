"""Reports: satellite_freight, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "satellite-freight-pipeline": (
            "consignments_by_state=count:satellite_consignment.state",
            "satellite_launch_slot_by_vehicle=count:satellite_launch_slot.vehicle",
            "satellite_cleanroom_pack_by_state=count:satellite_cleanroom_pack.state",
        ),
        "satellite-freight-by-mission-class": (
            "freight_cents_by_mission_class=totals:satellite_consignment.mission_class:freight_cents:!cancelled",
            "freight_total_cents=money:satellite_consignment.freight_cents:freight_known",
        ),
        "satellite-freight-launch-slot-costs": (
            "manifested_satellite_launch_slot_totals=field_totals:satellite_launch_slot(slot_cents,mass_grams):manifested",
            "pack_cents_by_state=totals:satellite_cleanroom_pack.state:pack_cents",
        ),
    }
)
satellite_freight_pipeline = REGISTRY["satellite-freight-pipeline"]
satellite_freight_by_mission_class = REGISTRY["satellite-freight-by-mission-class"]
satellite_freight_launch_slot_costs = REGISTRY["satellite-freight-launch-slot-costs"]
