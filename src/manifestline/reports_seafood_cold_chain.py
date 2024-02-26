"""Reports: seafood_cold_chain, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "seafood-cold-chain-pipeline": (
            "consignments_by_state=count:seafood_consignment.state",
            "seafood_temperature_check_by_probe_kind=count:seafood_temperature_check.probe_kind",
            "seafood_hygiene_audit_by_state=count:seafood_hygiene_audit.state",
        ),
        "seafood-cold-chain-by-species": (
            "freight_cents_by_species=totals:seafood_consignment.species:freight_cents:!cancelled",
            "freight_total_cents=money:seafood_consignment.freight_cents:freight_known",
        ),
        "seafood-cold-chain-temperature-check-costs": (
            "passed_seafood_temperature_check_totals=field_totals:"
            "seafood_temperature_check(check_cents,sample_count):passed",
            "audit_cents_by_state=totals:seafood_hygiene_audit.state:audit_cents",
        ),
    }
)
seafood_cold_chain_pipeline = REGISTRY["seafood-cold-chain-pipeline"]
seafood_cold_chain_by_species = REGISTRY["seafood-cold-chain-by-species"]
seafood_cold_chain_temperature_check_costs = REGISTRY["seafood-cold-chain-temperature-check-costs"]
