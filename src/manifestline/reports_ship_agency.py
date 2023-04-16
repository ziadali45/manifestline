"""Reports: ship_agency, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "ship-agency-pipeline",
            (
                ("port_calls_by_state", "count", "agency_port_call", "state"),
                ("husbandry_by_type", "count", "husbandry_service", "service_type"),
                ("clearance_filings_by_type", "count", "port_clearance_filing", "filing_type"),
            ),
        ),
        (
            "ship-agency-fees-by-port",
            (
                (
                    "agency_fee_cents_by_port",
                    "totals",
                    "agency_port_call",
                    "port_name",
                    "agency_fee_cents",
                    ("cancelled",),
                ),
                (
                    "agency_fee_total_cents",
                    "money",
                    "agency_port_call",
                    "agency_fee_cents",
                    "agency_fee_known",
                ),
            ),
        ),
        (
            "ship-agency-disbursement-costs",
            (
                (
                    "settled_disbursement_totals",
                    "field_totals",
                    "disbursement_account",
                    ("final_cents", "voucher_count"),
                    ("settled",),
                ),
                (
                    "husbandry_cost_cents_by_state",
                    "totals",
                    "husbandry_service",
                    "state",
                    "cost_cents",
                    (),
                ),
            ),
        ),
    )
)
ship_agency_pipeline = REGISTRY["ship-agency-pipeline"]
ship_agency_fees_by_port = REGISTRY["ship-agency-fees-by-port"]
ship_agency_disbursement_costs = REGISTRY["ship-agency-disbursement-costs"]
