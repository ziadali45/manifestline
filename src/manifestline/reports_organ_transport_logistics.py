"""Reports: organ_transport_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "organ-transport-logistics-pipeline": (
            "consignments_by_state=count:organ_transport_consignment.state",
            "organ_transport_donor_referral_lot_by_hospital_name="
            "count:organ_transport_donor_referral_lot.hospital_name",
            "organ_transport_viability_assay_by_state=count:organ_transport_viability_assay.state",
        ),
        "organ-transport-logistics-by-organ-kind": (
            "freight_cents_by_organ_kind=totals:organ_transport_consignment."
            "organ_kind:freight_cents:!cancelled",
            "freight_total_cents=money:organ_transport_consignment.freight_cents:freight_known",
        ),
        "organ-transport-logistics-donor-referral-lot-costs": (
            "accepted_organ_transport_donor_referral_lot_totals="
            "field_totals:organ_transport_donor_referral_lot(referral_cents,case_count):accepted",
            "assay_cents_by_state=totals:organ_transport_viability_assay.state:assay_cents",
        ),
    }
)
organ_transport_logistics_pipeline = REGISTRY["organ-transport-logistics-pipeline"]
organ_transport_logistics_by_organ_kind = REGISTRY["organ-transport-logistics-by-organ-kind"]
organ_transport_logistics_donor_referral_lot_costs = REGISTRY[
    "organ-transport-logistics-donor-referral-lot-costs"
]
