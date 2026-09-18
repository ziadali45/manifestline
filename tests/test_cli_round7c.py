"""End-to-end CLI scenarios, round 7c: agricultural machinery, clinical
trial, edible oil, flexitank, frozen meat, general average, granite and
marble, and leather hide areas.

Each scenario seeds a live parent plus a cancelled sibling (excluded from
freight totals), every child record kind, and a passed/failed/passed check
trio; exact report, health and (where served) position JSON is asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _position, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "specialist.db")


def test_agricultural_machinery_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "farm_machinery_consignment",
        "reference=AGM-410|machine_kind=tractor|unit_count=2952|freight_cents=13917.00|"
        "ship_on=2028-04-13",
    )
    assert parent["id"] == "farm_machinery_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_391_700)
    cancelled = _seed(
        db,
        capsys,
        "farm_machinery_consignment",
        "reference=AGM-413|machine_kind=combine_harvester|unit_count=3276|"
        "freight_cents=20660.00|ship_on=2028-06-24",
    )
    _move(db, capsys, "farm_machinery_consignment", cancelled["id"], "cancelled")
    ref = f"farm_machinery_consignment={parent['id']}|"
    machinery_unit_preparation = _seed(
        db,
        capsys,
        "farm_machinery_unit_preparation",
        ref
        + "code=FMUP-23|depot_name=Export machinery depot|unit_count=236|"
        + "preparation_cents=2832.00|prepared_on=2028-05-23",
    )
    machinery_wheel_set = _seed(
        db,
        capsys,
        "farm_machinery_wheel_set",
        ref
        + "code=FMWS-26|tyre_size=650/65R38|set_count=115|set_weight_grams=56800000|"
        + "crating_cents=8962.00|crated_on=2028-06-07",
    )
    machinery_header_trailer_load = _seed(
        db,
        capsys,
        "farm_machinery_header_trailer_load",
        ref
        + "code=FMHTL-29|header_width_mm=9200|load_weight_grams=34300000|"
        + "transport_cents=2214.00|loaded_on=2028-01-11",
    )
    machinery_plant_health_inspection = _seed(
        db,
        capsys,
        "farm_machinery_plant_health_inspection",
        ref
        + "code=FMPHI-32|soil_residue_bp=120|seed_count=0|inspection_cents=6505.00|"
        + "inspected_on=2028-08-18",
    )
    machinery_plant_health_inspection_failed = _seed(
        db,
        capsys,
        "farm_machinery_plant_health_inspection",
        ref
        + "code=FMPHI-34|soil_residue_bp=120|seed_count=2|inspection_cents=1591.00|"
        + "inspected_on=2028-03-14",
    )
    machinery_plant_health_inspection_again = _seed(
        db,
        capsys,
        "farm_machinery_plant_health_inspection",
        ref
        + "code=FMPHI-36|soil_residue_bp=120|seed_count=4|inspection_cents=5877.00|"
        + "inspected_on=2028-07-10",
    )
    machinery_battery_isolation = _seed(
        db,
        capsys,
        "farm_machinery_battery_isolation",
        ref
        + "code=FMBI-35|battery_count=401|terminal_covers=true|isolation_cents=1596.00|"
        + "isolated_on=2028-06-25",
    )
    machinery_dealer_delivery = _seed(
        db,
        capsys,
        "farm_machinery_dealer_delivery",
        ref
        + "code=FMDD-38|dealer_name=Prairie Ag Centre|unit_count=391|delivery_cents=5887.00|"
        + "delivered_on=2028-04-06",
    )
    machinery_spare_parts_kit = _seed(
        db,
        capsys,
        "farm_machinery_spare_parts_kit",
        ref
        + "code=FMSPK-41|kit_kind=hydraulics|kit_count=270|kit_weight_grams=67700000|"
        + "kit_cents=2817.00|packed_on=2028-05-16",
    )
    _move(db, capsys, "farm_machinery_consignment", parent["id"], "loaded")
    _move(
        db,
        capsys,
        "farm_machinery_unit_preparation",
        machinery_unit_preparation["id"],
        "washed",
        "prepared",
        "loaded",
    )
    _move(
        db,
        capsys,
        "farm_machinery_wheel_set",
        machinery_wheel_set["id"],
        "crated",
        "despatched",
        "delivered",
    )
    _move(
        db,
        capsys,
        "farm_machinery_header_trailer_load",
        machinery_header_trailer_load["id"],
        "loaded",
        "despatched",
    )
    _move(
        db,
        capsys,
        "farm_machinery_plant_health_inspection",
        machinery_plant_health_inspection["id"],
        "inspected",
        "passed",
    )
    _move(
        db,
        capsys,
        "farm_machinery_plant_health_inspection",
        machinery_plant_health_inspection_failed["id"],
        "inspected",
        "failed",
    )
    _move(
        db,
        capsys,
        "farm_machinery_plant_health_inspection",
        machinery_plant_health_inspection_again["id"],
        "inspected",
        "passed",
    )
    _move(
        db,
        capsys,
        "farm_machinery_battery_isolation",
        machinery_battery_isolation["id"],
        "isolated",
        "certified",
    )
    _move(
        db,
        capsys,
        "farm_machinery_dealer_delivery",
        machinery_dealer_delivery["id"],
        "despatched",
        "delivered",
        "accepted",
    )
    _move(
        db,
        capsys,
        "farm_machinery_spare_parts_kit",
        machinery_spare_parts_kit["id"],
        "packed",
        "despatched",
        "delivered",
    )
    assert _get(db, capsys, "farm_machinery_consignment", parent["id"])["state"] == "loaded"
    assert _get(db, capsys, "farm_machinery_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(
            db,
            capsys,
            "farm_machinery_plant_health_inspection",
            machinery_plant_health_inspection["id"],
        )["state"]
        == "passed"
    )
    assert (
        _get(
            db,
            capsys,
            "farm_machinery_plant_health_inspection",
            machinery_plant_health_inspection_failed["id"],
        )["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "agricultural-machinery-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "loaded": 1},
                "farm_machinery_spare_parts_kit_by_kit_kind": {"hydraulics": 1},
                "farm_machinery_plant_health_inspection_by_state": {"failed": 1, "passed": 2},
            },
            "agricultural-machinery-logistics-by-machine-kind": {
                "freight_cents_by_machine_kind": {"tractor": 1_391_700},
                "freight_total_cents": 3_457_700,
                "freight_known": 2,
            },
            "agricultural-machinery-logistics-spare-parts-kit-costs": {
                "delivered_farm_machinery_spare_parts_kit_totals": {
                    "kit_cents": 281_700,
                    "kit_count": 270,
                },
                "inspection_cents_by_state": {"failed": 159_100, "passed": 1_238_200},
            },
        },
    )
    assert _analytics(db, capsys, "agricultural-machinery-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "loaded": 1},
        "consignments_by_machine_kind": {"combine_harvester": 1, "tractor": 1},
        "unit_count": 2952,
        "freight_cents": 1_391_700,
        "plant_health_inspections_by_state": {"failed": 1, "passed": 2},
        "plant_health_inspections_pass_bp": 6667,
        "delivered_set_weight_grams": 56_800_000,
        "delivery_cents_by_dealer": {"Prairie Ag Centre": 588_700},
        "spare_parts_kits_by_kind": {"hydraulics": 1},
    }


def test_clinical_trial_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "clinical_trial_shipment",
        "reference=CT-427|material_kind=placebo|temperature_band=refrigerated|"
        "shipper_count=4368|freight_cents=18759.00|ship_on=2028-02-21",
    )
    assert parent["id"] == "clinical_trial_shipment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_875_900)
    cancelled = _seed(
        db,
        capsys,
        "clinical_trial_shipment",
        "reference=CT-430|material_kind=lab_kit|temperature_band=frozen|shipper_count=4692|"
        "freight_cents=9502.00|ship_on=2028-04-06",
    )
    _move(db, capsys, "clinical_trial_shipment", cancelled["id"], "cancelled")
    ref = f"clinical_trial_shipment={parent['id']}|"
    trial_kit_pack = _seed(
        db,
        capsys,
        "clinical_trial_kit_pack",
        ref
        + "code=CTKP-23|kit_count=132|pack_weight_grams=33200000|blinded=true|"
        + "packing_cents=5274.00|packed_on=2028-03-05",
    )
    trial_temperature_excursion = _seed(
        db,
        capsys,
        "clinical_trial_temperature_excursion",
        ref
        + "code=CTTE-26|peak_temp_c=7|excursion_hours=5|affected_kits=0|"
        + "assessment_cents=9565.00|detected_on=2028-01-12",
    )
    trial_temperature_excursion_failed = _seed(
        db,
        capsys,
        "clinical_trial_temperature_excursion",
        ref
        + "code=CTTE-28|peak_temp_c=9|excursion_hours=7|affected_kits=2|"
        + "assessment_cents=4651.00|detected_on=2028-05-08",
    )
    trial_temperature_excursion_again = _seed(
        db,
        capsys,
        "clinical_trial_temperature_excursion",
        ref
        + "code=CTTE-30|peak_temp_c=11|excursion_hours=9|affected_kits=4|"
        + "assessment_cents=8937.00|detected_on=2028-09-04",
    )
    trial_depot_receipt = _seed(
        db,
        capsys,
        "clinical_trial_depot_receipt",
        ref
        + "code=CTDR-29|depot_name=Northgate trial depot|pallet_count=381|"
        + "stored_weight_grams=32100000|storage_cents=4656.00|received_on=2028-08-19",
    )
    trial_site_delivery = _seed(
        db,
        capsys,
        "clinical_trial_site_delivery",
        ref
        + "code=CTSD-32|site_name=St Aldhelm Research Unit|kit_count=260|"
        + "delivery_cents=7108.00|delivered_on=2028-03-23",
    )
    trial_return_shipment = _seed(
        db,
        capsys,
        "clinical_trial_return_shipment",
        ref
        + "code=CTRS-35|return_kind=samples|shipper_count=139|return_cents=2199.00|"
        + "collected_on=2028-01-04",
    )
    trial_import_licence = _seed(
        db,
        capsys,
        "clinical_trial_import_licence",
        ref + "code=CTIL-38|destination_country=Kenya|licence_cents=4651.00|issued_on=2028-05-08",
    )
    trial_chain_of_custody = _seed(
        db,
        capsys,
        "clinical_trial_chain_of_custody",
        ref + "code=CTCOC-41|handoff_count=166|custody_cents=8942.00|opened_on=2028-03-15",
    )
    _move(db, capsys, "clinical_trial_shipment", parent["id"], "packed")
    _move(
        db,
        capsys,
        "clinical_trial_kit_pack",
        trial_kit_pack["id"],
        "labelled",
        "packed",
        "despatched",
    )
    _move(
        db,
        capsys,
        "clinical_trial_temperature_excursion",
        trial_temperature_excursion["id"],
        "assessed",
        "passed",
    )
    _move(
        db,
        capsys,
        "clinical_trial_temperature_excursion",
        trial_temperature_excursion_failed["id"],
        "assessed",
        "failed",
    )
    _move(
        db,
        capsys,
        "clinical_trial_temperature_excursion",
        trial_temperature_excursion_again["id"],
        "assessed",
        "passed",
    )
    _move(
        db, capsys, "clinical_trial_depot_receipt", trial_depot_receipt["id"], "received", "stored"
    )
    _move(
        db,
        capsys,
        "clinical_trial_site_delivery",
        trial_site_delivery["id"],
        "despatched",
        "delivered",
        "acknowledged",
    )
    _move(
        db,
        capsys,
        "clinical_trial_return_shipment",
        trial_return_shipment["id"],
        "collected",
        "in_transit",
        "received",
    )
    _move(
        db,
        capsys,
        "clinical_trial_import_licence",
        trial_import_licence["id"],
        "reviewed",
        "issued",
    )
    _move(
        db,
        capsys,
        "clinical_trial_chain_of_custody",
        trial_chain_of_custody["id"],
        "signed",
        "verified",
        "closed",
    )
    assert _get(db, capsys, "clinical_trial_shipment", parent["id"])["state"] == "packed"
    assert _get(db, capsys, "clinical_trial_shipment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "clinical_trial_temperature_excursion", trial_temperature_excursion["id"])[
            "state"
        ]
        == "passed"
    )
    assert (
        _get(
            db,
            capsys,
            "clinical_trial_temperature_excursion",
            trial_temperature_excursion_failed["id"],
        )["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "clinical-trial-logistics-pipeline": {
                "shipments_by_state": {"cancelled": 1, "packed": 1},
                "clinical_trial_return_shipment_by_return_kind": {"samples": 1},
                "clinical_trial_temperature_excursion_by_state": {"failed": 1, "passed": 2},
            },
            "clinical-trial-logistics-by-material-kind": {
                "freight_cents_by_material_kind": {"placebo": 1_875_900},
                "freight_total_cents": 2_826_100,
                "freight_known": 2,
            },
            "clinical-trial-logistics-return-costs": {
                "destroyed_clinical_trial_return_shipment_totals": {
                    "return_cents": 0,
                    "shipper_count": 0,
                },
                "assessment_cents_by_state": {"failed": 465_100, "passed": 1_850_200},
            },
        },
    )
    assert _analytics(db, capsys, "clinical-trial-logistics-health") == {
        "shipments_by_state": {"cancelled": 1, "packed": 1},
        "shipments_by_material_kind": {"lab_kit": 1, "placebo": 1},
        "shipper_count": 4368,
        "freight_cents": 1_875_900,
        "temperature_excursions_by_state": {"failed": 1, "passed": 2},
        "temperature_excursions_pass_bp": 6667,
        "despatched_pack_weight_grams": 33_200_000,
        "delivery_cents_by_site": {"St Aldhelm Research Unit": 710_800},
        "shipments_by_temperature_band": {"frozen": 1, "refrigerated": 1},
    }


def test_edible_oil_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "edible_oil_shipment",
        "reference=EO-444|oil_kind=soybean|parcel_form=ibc|parcel_grams=16000000000|"
        "freight_cents=21762.00|load_on=2028-06-26",
    )
    assert parent["id"] == "edible_oil_shipment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_176_200)
    cancelled = _seed(
        db,
        capsys,
        "edible_oil_shipment",
        "reference=EO-447|oil_kind=rapeseed|parcel_form=drum|parcel_grams=11400000000|"
        "freight_cents=12505.00|load_on=2028-08-11",
    )
    _move(db, capsys, "edible_oil_shipment", cancelled["id"], "cancelled")
    ref = f"edible_oil_shipment={parent['id']}|"
    oil_tank_survey = _seed(
        db,
        capsys,
        "edible_oil_tank_survey",
        ref
        + "code=EOTS-23|tank_name=Tank 14|previous_cargo=sunflower oil|residue_bp=35|"
        + "survey_cents=5877.00|surveyed_on=2028-07-10",
    )
    oil_quality_certificate = _seed(
        db,
        capsys,
        "edible_oil_quality_certificate",
        ref
        + "code=EOQC-26|free_fatty_acid_bp=86|moisture_bp=720|peroxide_value=4|"
        + "certificate_cents=968.00|sampled_on=2028-05-17",
    )
    oil_quality_certificate_failed = _seed(
        db,
        capsys,
        "edible_oil_quality_certificate",
        ref
        + "code=EOQC-28|free_fatty_acid_bp=86|moisture_bp=720|peroxide_value=6|"
        + "certificate_cents=5254.00|sampled_on=2028-09-13",
    )
    oil_quality_certificate_again = _seed(
        db,
        capsys,
        "edible_oil_quality_certificate",
        ref
        + "code=EOQC-30|free_fatty_acid_bp=86|moisture_bp=720|peroxide_value=8|"
        + "certificate_cents=9540.00|sampled_on=2028-04-09",
    )
    oil_heating_order = _seed(
        db,
        capsys,
        "edible_oil_heating_order",
        ref
        + "code=EOHO-29|heating_medium=electric_trace|target_temp_c=52|heating_hours=36|"
        + "heating_cents=5259.00|ordered_on=2028-03-24",
    )
    oil_shore_tank_allocation = _seed(
        db,
        capsys,
        "edible_oil_shore_tank_allocation",
        ref
        + "code=EOSTA-32|terminal_name=Northbank Tank Farm|allocated_grams=43000000|"
        + "ullage_mm=640|storage_cents=9550.00|allocated_on=2028-01-05",
    )
    oil_flexitank_loading = _seed(
        db,
        capsys,
        "edible_oil_flexitank_loading",
        ref
        + "code=EOFL-35|container_count=35|loaded_grams=60700000|valve_checked=true|"
        + "loading_cents=4641.00|loaded_on=2028-08-12",
    )
    oil_blending_batch = _seed(
        db,
        capsys,
        "edible_oil_blending_batch",
        ref
        + "code=EOBB-38|blend_name=Winter blend 4|component_count=25|batch_grams=42800000|"
        + "blending_cents=8932.00|blended_on=2028-06-19",
    )
    oil_sustainability_declaration = _seed(
        db,
        capsys,
        "edible_oil_sustainability_declaration",
        ref
        + "code=EOSD-41|scheme=iscc|certified_share_bp=8600|declaration_cents=2184.00|"
        + "issued_on=2028-01-23",
    )
    _move(db, capsys, "edible_oil_shipment", parent["id"], "pumped")
    _move(db, capsys, "edible_oil_tank_survey", oil_tank_survey["id"], "surveyed", "passed")
    _move(
        db,
        capsys,
        "edible_oil_quality_certificate",
        oil_quality_certificate["id"],
        "analysed",
        "passed",
    )
    _move(
        db,
        capsys,
        "edible_oil_quality_certificate",
        oil_quality_certificate_failed["id"],
        "analysed",
        "failed",
    )
    _move(
        db,
        capsys,
        "edible_oil_quality_certificate",
        oil_quality_certificate_again["id"],
        "analysed",
        "passed",
    )
    _move(
        db,
        capsys,
        "edible_oil_heating_order",
        oil_heating_order["id"],
        "heating",
        "at_temperature",
        "completed",
    )
    _move(
        db,
        capsys,
        "edible_oil_shore_tank_allocation",
        oil_shore_tank_allocation["id"],
        "receiving",
        "stored",
    )
    _move(
        db,
        capsys,
        "edible_oil_flexitank_loading",
        oil_flexitank_loading["id"],
        "loading",
        "loaded",
        "sealed",
    )
    _move(
        db,
        capsys,
        "edible_oil_blending_batch",
        oil_blending_batch["id"],
        "blending",
        "homogenised",
        "certified",
    )
    _move(
        db,
        capsys,
        "edible_oil_sustainability_declaration",
        oil_sustainability_declaration["id"],
        "verified",
        "issued",
    )
    assert _get(db, capsys, "edible_oil_shipment", parent["id"])["state"] == "pumped"
    assert _get(db, capsys, "edible_oil_shipment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "edible_oil_quality_certificate", oil_quality_certificate["id"])["state"]
        == "passed"
    )
    assert (
        _get(db, capsys, "edible_oil_quality_certificate", oil_quality_certificate_failed["id"])[
            "state"
        ]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "edible-oil-logistics-pipeline": {
                "shipments_by_state": {"cancelled": 1, "pumped": 1},
                "edible_oil_heating_order_by_heating_medium": {"electric_trace": 1},
                "edible_oil_quality_certificate_by_state": {"failed": 1, "passed": 2},
            },
            "edible-oil-logistics-by-oil-kind": {
                "freight_cents_by_oil_kind": {"soybean": 2_176_200},
                "freight_total_cents": 3_426_700,
                "freight_known": 2,
            },
            "edible-oil-logistics-heating-costs": {
                "completed_edible_oil_heating_order_totals": {
                    "heating_cents": 525_900,
                    "heating_hours": 36,
                },
                "certificate_cents_by_state": {"failed": 525_400, "passed": 1_050_800},
            },
        },
    )
    assert _analytics(db, capsys, "edible-oil-logistics-health") == {
        "shipments_by_state": {"cancelled": 1, "pumped": 1},
        "shipments_by_oil_kind": {"rapeseed": 1, "soybean": 1},
        "parcel_grams": 16_000_000_000,
        "freight_cents": 2_176_200,
        "quality_certificates_by_state": {"failed": 1, "passed": 2},
        "quality_certificates_pass_bp": 6667,
        "sealed_loaded_grams": 60_700_000,
        "stored_grams_by_terminal": {"Northbank Tank Farm": 43_000_000},
        "heating_orders_by_medium": {"electric_trace": 1},
    }


def test_flexitank_liquid_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "flexitank_shipment",
        "reference=FLX-461|liquid_kind=juice_concentrate|tank_count=3204|"
        "freight_cents=22926.00|load_on=2028-07-02",
    )
    assert parent["id"] == "flexitank_shipment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_292_600)
    cancelled = _seed(
        db,
        capsys,
        "flexitank_shipment",
        "reference=FLX-464|liquid_kind=glycerine|tank_count=3528|freight_cents=13669.00|"
        "load_on=2028-09-13",
    )
    _move(db, capsys, "flexitank_shipment", cancelled["id"], "cancelled")
    ref = f"flexitank_shipment={parent['id']}|"
    installation = _seed(
        db,
        capsys,
        "flexitank_installation",
        ref
        + "code=FI-23|container_count=146|bulkhead_fitted=true|installation_cents=4641.00|"
        + "fitted_on=2028-08-12",
    )
    loading_record = _seed(
        db,
        capsys,
        "flexitank_loading_record",
        ref
        + "code=FLR-26|loaded_grams=77500000|fill_share_bp=9650|loading_cents=8932.00|"
        + "loaded_on=2028-06-19",
    )
    container_suitability_check = _seed(
        db,
        capsys,
        "flexitank_container_suitability_check",
        ref
        + "code=FCSC-29|checked_count=284|defect_count=2|check_cents=4023.00|"
        + "checked_on=2028-04-26",
    )
    container_suitability_check_failed = _seed(
        db,
        capsys,
        "flexitank_container_suitability_check",
        ref
        + "code=FCSC-31|checked_count=338|defect_count=4|check_cents=8309.00|"
        + "checked_on=2028-08-22",
    )
    container_suitability_check_again = _seed(
        db,
        capsys,
        "flexitank_container_suitability_check",
        ref
        + "code=FCSC-33|checked_count=392|defect_count=6|check_cents=3395.00|"
        + "checked_on=2028-03-18",
    )
    heating_pad_order = _seed(
        db,
        capsys,
        "flexitank_heating_pad_order",
        ref
        + "code=FHPO-32|pad_count=163|target_temp_c=52|heating_cents=8314.00|"
        + "ordered_on=2028-02-07",
    )
    discharge_record = _seed(
        db,
        capsys,
        "flexitank_discharge_record",
        ref
        + "code=FDR-35|discharged_grams=54800000|heel_grams=19200000|discharge_cents=3405.00|"
        + "discharged_on=2028-09-14",
    )
    disposal_certificate = _seed(
        db,
        capsys,
        "flexitank_disposal_certificate",
        ref
        + "code=FDC-38|disposal_kind=recycled|tank_count=32|disposal_cents=7696.00|"
        + "collected_on=2028-07-21",
    )
    leak_incident = _seed(
        db,
        capsys,
        "flexitank_leak_incident",
        ref + "code=FLI-41|leaked_grams=14400000|cleanup_cents=948.00|reported_on=2028-02-25",
    )
    _move(db, capsys, "flexitank_shipment", parent["id"], "fitted")
    _move(
        db,
        capsys,
        "flexitank_installation",
        installation["id"],
        "fitted",
        "pressure_tested",
        "approved",
    )
    _move(
        db, capsys, "flexitank_loading_record", loading_record["id"], "loading", "loaded", "sealed"
    )
    _move(
        db,
        capsys,
        "flexitank_container_suitability_check",
        container_suitability_check["id"],
        "checked",
        "passed",
    )
    _move(
        db,
        capsys,
        "flexitank_container_suitability_check",
        container_suitability_check_failed["id"],
        "checked",
        "failed",
    )
    _move(
        db,
        capsys,
        "flexitank_container_suitability_check",
        container_suitability_check_again["id"],
        "checked",
        "passed",
    )
    _move(
        db,
        capsys,
        "flexitank_heating_pad_order",
        heating_pad_order["id"],
        "fitted",
        "heating",
        "completed",
    )
    _move(
        db,
        capsys,
        "flexitank_discharge_record",
        discharge_record["id"],
        "discharging",
        "discharged",
        "heel_measured",
    )
    _move(
        db,
        capsys,
        "flexitank_disposal_certificate",
        disposal_certificate["id"],
        "recycled",
        "certified",
    )
    _move(
        db,
        capsys,
        "flexitank_leak_incident",
        leak_incident["id"],
        "contained",
        "assessed",
        "closed",
    )
    assert _get(db, capsys, "flexitank_shipment", parent["id"])["state"] == "fitted"
    assert _get(db, capsys, "flexitank_shipment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(
            db, capsys, "flexitank_container_suitability_check", container_suitability_check["id"]
        )["state"]
        == "passed"
    )
    assert (
        _get(
            db,
            capsys,
            "flexitank_container_suitability_check",
            container_suitability_check_failed["id"],
        )["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "flexitank-liquid-logistics-pipeline": {
                "shipments_by_state": {"cancelled": 1, "fitted": 1},
                "flexitank_disposal_certificate_by_disposal_kind": {"recycled": 1},
                "flexitank_container_suitability_check_by_state": {"failed": 1, "passed": 2},
            },
            "flexitank-liquid-logistics-by-liquid-kind": {
                "freight_cents_by_liquid_kind": {"juice_concentrate": 2_292_600},
                "freight_total_cents": 3_659_500,
                "freight_known": 2,
            },
            "flexitank-liquid-logistics-disposal-costs": {
                "certified_flexitank_disposal_certificate_totals": {
                    "disposal_cents": 769_600,
                    "tank_count": 32,
                },
                "check_cents_by_state": {"failed": 830_900, "passed": 741_800},
            },
        },
    )
    assert _analytics(db, capsys, "flexitank-liquid-logistics-health") == {
        "shipments_by_state": {"cancelled": 1, "fitted": 1},
        "shipments_by_liquid_kind": {"glycerine": 1, "juice_concentrate": 1},
        "tank_count": 3204,
        "freight_cents": 2_292_600,
        "suitability_checks_by_state": {"failed": 1, "passed": 2},
        "suitability_checks_pass_bp": 6667,
        "sealed_loaded_grams": 77_500_000,
        "certified_disposal_cents_by_kind": {"recycled": 769_600},
        "disposal_certificates_by_kind": {"recycled": 1},
    }


def test_frozen_meat_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "frozen_meat_consignment",
        "reference=FM-478|meat_kind=buffalo|cut_form=offal|carton_count=4620|"
        "freight_cents=11768.00|ship_on=2028-05-10",
    )
    assert parent["id"] == "frozen_meat_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_176_800)
    cancelled = _seed(
        db,
        capsys,
        "frozen_meat_consignment",
        "reference=FM-481|meat_kind=beef|cut_form=carcass|carton_count=384|"
        "freight_cents=18511.00|ship_on=2028-07-21",
    )
    _move(db, capsys, "frozen_meat_consignment", cancelled["id"], "cancelled")
    ref = f"frozen_meat_consignment={parent['id']}|"
    meat_carton_lot = _seed(
        db,
        capsys,
        "frozen_meat_carton_lot",
        ref
        + "code=FMCL-23|lot_form=retail_tray|carton_count=264|lot_weight_grams=23800000|"
        + "lot_cents=7083.00|packed_on=2028-06-20",
    )
    meat_veterinary_certificate = _seed(
        db,
        capsys,
        "frozen_meat_veterinary_certificate",
        ref
        + "code=FMVC-26|abattoir_name=Riverbend Abattoir|establishment_count=3|"
        + "certificate_cents=9535.00|inspected_on=2028-01-24",
    )
    meat_blast_freezing_run = _seed(
        db,
        capsys,
        "frozen_meat_blast_freezing_run",
        ref
        + "code=FMBFR-29|tunnel_name=Blast tunnel 2|carton_count=402|run_hours=18|"
        + "freezing_cents=6465.00|run_on=2028-02-08",
    )
    meat_cold_store_receipt = _seed(
        db,
        capsys,
        "frozen_meat_cold_store_receipt",
        ref
        + "code=FMCSR-32|cold_store_name=Harbour Cold Store|pallet_count=281|"
        + "stored_weight_grams=74200000|storage_cents=1556.00|received_on=2028-09-15",
    )
    meat_temperature_excursion = _seed(
        db,
        capsys,
        "frozen_meat_temperature_excursion",
        ref
        + "code=FMTE-35|peak_temp_c=7|excursion_hours=5|affected_cartons=271|"
        + "assessment_cents=5847.00|detected_on=2028-07-22",
    )
    meat_temperature_excursion_failed = _seed(
        db,
        capsys,
        "frozen_meat_temperature_excursion",
        ref
        + "code=FMTE-37|peak_temp_c=9|excursion_hours=7|affected_cartons=325|"
        + "assessment_cents=933.00|detected_on=2028-02-18",
    )
    meat_temperature_excursion_again = _seed(
        db,
        capsys,
        "frozen_meat_temperature_excursion",
        ref
        + "code=FMTE-39|peak_temp_c=11|excursion_hours=9|affected_cartons=379|"
        + "assessment_cents=5219.00|detected_on=2028-06-14",
    )
    meat_halal_certification = _seed(
        db,
        capsys,
        "frozen_meat_halal_certification",
        ref
        + "code=FMHC-38|certifier_name=Halal Audit Board|slaughter_day_count=4|"
        + "certification_cents=8299.00|audited_on=2028-02-26",
    )
    meat_quota_licence = _seed(
        db,
        capsys,
        "frozen_meat_quota_licence",
        ref
        + "code=FMQL-41|quota_kind=autonomous|quota_grams=86200000|in_quota_duty_bp=1250|"
        + "licence_cents=5229.00|issued_on=2028-03-10",
    )
    _move(db, capsys, "frozen_meat_consignment", parent["id"], "loaded")
    _move(
        db,
        capsys,
        "frozen_meat_carton_lot",
        meat_carton_lot["id"],
        "frozen",
        "palletised",
        "shipped",
    )
    _move(
        db,
        capsys,
        "frozen_meat_veterinary_certificate",
        meat_veterinary_certificate["id"],
        "inspected",
        "passed",
        "issued",
    )
    _move(
        db,
        capsys,
        "frozen_meat_blast_freezing_run",
        meat_blast_freezing_run["id"],
        "freezing",
        "core_reached",
        "released",
    )
    _move(
        db,
        capsys,
        "frozen_meat_cold_store_receipt",
        meat_cold_store_receipt["id"],
        "received",
        "stored",
    )
    _move(
        db,
        capsys,
        "frozen_meat_temperature_excursion",
        meat_temperature_excursion["id"],
        "assessed",
        "passed",
    )
    _move(
        db,
        capsys,
        "frozen_meat_temperature_excursion",
        meat_temperature_excursion_failed["id"],
        "assessed",
        "failed",
    )
    _move(
        db,
        capsys,
        "frozen_meat_temperature_excursion",
        meat_temperature_excursion_again["id"],
        "assessed",
        "passed",
    )
    _move(
        db,
        capsys,
        "frozen_meat_halal_certification",
        meat_halal_certification["id"],
        "audited",
        "certified",
    )
    _move(db, capsys, "frozen_meat_quota_licence", meat_quota_licence["id"], "allocated", "used")
    assert _get(db, capsys, "frozen_meat_consignment", parent["id"])["state"] == "loaded"
    assert _get(db, capsys, "frozen_meat_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "frozen_meat_temperature_excursion", meat_temperature_excursion["id"])[
            "state"
        ]
        == "passed"
    )
    assert (
        _get(
            db, capsys, "frozen_meat_temperature_excursion", meat_temperature_excursion_failed["id"]
        )["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "frozen-meat-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "loaded": 1},
                "frozen_meat_carton_lot_by_lot_form": {"retail_tray": 1},
                "frozen_meat_veterinary_certificate_by_state": {"issued": 1},
            },
            "frozen-meat-logistics-by-meat-kind": {
                "freight_cents_by_meat_kind": {"buffalo": 1_176_800},
                "freight_total_cents": 3_027_900,
                "freight_known": 2,
            },
            "frozen-meat-logistics-lot-costs": {
                "shipped_frozen_meat_carton_lot_totals": {
                    "lot_cents": 708_300,
                    "carton_count": 264,
                },
                "certificate_cents_by_state": {"issued": 953_500},
            },
        },
    )
    assert _analytics(db, capsys, "frozen-meat-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "loaded": 1},
        "consignments_by_meat_kind": {"beef": 1, "buffalo": 1},
        "carton_count": 4620,
        "freight_cents": 1_176_800,
        "temperature_excursions_by_state": {"failed": 1, "passed": 2},
        "temperature_excursions_pass_bp": 6667,
        "shipped_lot_weight_grams": 23_800_000,
        "stored_grams_by_cold_store": {"Harbour Cold Store": 74_200_000},
        "quota_licences_by_kind": {"autonomous": 1},
    }


def test_general_average_adjustment_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "general_average_case",
        "reference=GA-495|casualty_kind=fire|vessel_name=MV Caledonian Star|bill_count=4704|"
        "freight_cents=14771.00|declared_on=2028-09-15",
    )
    assert parent["id"] == "general_average_case-000001"
    assert (parent["state"], parent["freight_cents"]) == ("declared", 1_477_100)
    cancelled = _seed(
        db,
        capsys,
        "general_average_case",
        "reference=GA-498|casualty_kind=grounding|vessel_name=MV Caledonian Star|"
        "bill_count=468|freight_cents=21514.00|declared_on=2028-02-26",
    )
    _move(db, capsys, "general_average_case", cancelled["id"], "cancelled")
    ref = f"general_average_case={parent['id']}|"
    average_bond = _seed(
        db,
        capsys,
        "general_average_bond",
        ref
        + "code=GAB-23|bond_kind=cargo_bond|contributory_value_cents=4008.00|"
        + "bond_cents=5847.00|received_on=2028-07-22",
    )
    average_expenditure = _seed(
        db,
        capsys,
        "general_average_expenditure",
        ref
        + "code=GAE-26|expense_kind=crew_wages|claimed_cents=8299.00|allowed_cents=938.00|"
        + "claimed_on=2028-05-03",
    )
    average_expenditure_failed = _seed(
        db,
        capsys,
        "general_average_expenditure",
        ref
        + "code=GAE-28|expense_kind=cargo_handling|claimed_cents=3385.00|allowed_cents=5224.00|"
        + "claimed_on=2028-09-25",
    )
    average_expenditure_again = _seed(
        db,
        capsys,
        "general_average_expenditure",
        ref
        + "code=GAE-30|expense_kind=port_charges|claimed_cents=7671.00|allowed_cents=9510.00|"
        + "claimed_on=2028-04-21",
    )
    average_contribution = _seed(
        db,
        capsys,
        "general_average_contribution",
        ref
        + "code=GAC-29|contributor_kind=ship|contribution_bp=385|contribution_cents=5229.00|"
        + "assessed_on=2028-03-10",
    )
    average_salvage_award = _seed(
        db,
        capsys,
        "general_average_salvage_award",
        ref
        + "code=GASA-32|salvor_name=North Sea Salvage|salved_value_cents=7681.00|"
        + "award_cents=9520.00|awarded_on=2028-01-17",
    )
    average_cargo_valuation = _seed(
        db,
        capsys,
        "general_average_cargo_valuation",
        ref
        + "code=GACV-35|invoice_count=56|valued_cents=2772.00|valuation_cents=4611.00|"
        + "valued_on=2028-08-24",
    )
    average_adjustment_statement = _seed(
        db,
        capsys,
        "general_average_adjustment_statement",
        ref
        + "code=GAAS-38|adjuster_name=Harbour Adjusters|page_count=168|statement_cents=8902.00|"
        + "issued_on=2028-06-05",
    )
    average_cash_deposit = _seed(
        db,
        capsys,
        "general_average_cash_deposit",
        ref
        + "code=GACD-41|deposit_cents=9515.00|interest_bp=185|handling_cents=3993.00|"
        + "received_on=2028-04-12",
    )
    _move(db, capsys, "general_average_case", parent["id"], "adjusting")
    _move(db, capsys, "general_average_bond", average_bond["id"], "received", "verified")
    _move(
        db, capsys, "general_average_expenditure", average_expenditure["id"], "examined", "passed"
    )
    _move(
        db,
        capsys,
        "general_average_expenditure",
        average_expenditure_failed["id"],
        "examined",
        "failed",
    )
    _move(
        db,
        capsys,
        "general_average_expenditure",
        average_expenditure_again["id"],
        "examined",
        "passed",
    )
    _move(
        db, capsys, "general_average_contribution", average_contribution["id"], "invoiced", "paid"
    )
    _move(
        db,
        capsys,
        "general_average_salvage_award",
        average_salvage_award["id"],
        "arbitrated",
        "awarded",
        "paid",
    )
    _move(
        db,
        capsys,
        "general_average_cargo_valuation",
        average_cargo_valuation["id"],
        "valued",
        "passed",
    )
    _move(
        db,
        capsys,
        "general_average_adjustment_statement",
        average_adjustment_statement["id"],
        "reviewed",
        "issued",
    )
    _move(
        db, capsys, "general_average_cash_deposit", average_cash_deposit["id"], "received", "held"
    )
    assert _get(db, capsys, "general_average_case", parent["id"])["state"] == "adjusting"
    assert _get(db, capsys, "general_average_case", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "general_average_expenditure", average_expenditure["id"])["state"]
        == "passed"
    )
    assert (
        _get(db, capsys, "general_average_expenditure", average_expenditure_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "general-average-adjustment-pipeline": {
                "cases_by_state": {"adjusting": 1, "cancelled": 1},
                "general_average_bond_by_bond_kind": {"cargo_bond": 1},
                "general_average_expenditure_by_state": {"failed": 1, "passed": 2},
            },
            "general-average-adjustment-by-casualty-kind": {
                "freight_cents_by_casualty_kind": {"fire": 1_477_100},
                "freight_total_cents": 3_628_500,
                "freight_known": 2,
            },
            "general-average-adjustment-bond-costs": {
                "released_general_average_bond_totals": {
                    "bond_cents": 0,
                    "contributory_value_cents": 0,
                },
                "claimed_cents_by_state": {"failed": 338_500, "passed": 1_597_000},
            },
        },
    )
    assert _analytics(db, capsys, "general-average-adjustment-health") == {
        "cases_by_state": {"adjusting": 1, "cancelled": 1},
        "cases_by_casualty_kind": {"fire": 1, "grounding": 1},
        "bill_count": 4704,
        "freight_cents": 1_477_100,
        "expenditure_claims_by_state": {"failed": 1, "passed": 2},
        "expenditure_claims_pass_bp": 6667,
        "paid_contribution_cents": 522_900,
        "award_cents_by_salvor": {"North Sea Salvage": 952_000},
        "bonds_by_bond_kind": {"cargo_bond": 1},
    }


def test_granite_marble_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "stone_consignment",
        "reference=STN-512|stone_kind=marble|product_form=tile|crate_count=4788|"
        "freight_cents=17774.00|ship_on=2028-04-20",
    )
    assert parent["id"] == "stone_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_777_400)
    cancelled = _seed(
        db,
        capsys,
        "stone_consignment",
        "reference=STN-515|stone_kind=travertine|product_form=cut_to_size|crate_count=552|"
        "freight_cents=8517.00|ship_on=2028-06-05",
    )
    _move(db, capsys, "stone_consignment", cancelled["id"], "cancelled")
    ref = f"stone_consignment={parent['id']}|"
    slab_crate = _seed(
        db,
        capsys,
        "stone_slab_crate",
        ref
        + "code=SSC-23|finish=brushed|slab_count=278|crate_weight_grams=15700000|"
        + "crating_cents=8289.00|crated_on=2028-05-04",
    )
    block_quarry_lot = _seed(
        db,
        capsys,
        "stone_block_quarry_lot",
        ref
        + "code=SBQL-26|quarry_name=Alto Quarry|block_count=157|lot_weight_grams=32500000|"
        + "lot_cents=3380.00|extracted_on=2028-03-11",
    )
    slab_inspection = _seed(
        db,
        capsys,
        "stone_slab_inspection",
        ref
        + "code=SSI-29|slab_length_mm=3050|slab_width_mm=1850|crack_count=147|"
        + "inspection_cents=7671.00|inspected_on=2028-01-18",
    )
    slab_inspection_failed = _seed(
        db,
        capsys,
        "stone_slab_inspection",
        ref
        + "code=SSI-31|slab_length_mm=3050|slab_width_mm=1850|crack_count=201|"
        + "inspection_cents=2757.00|inspected_on=2028-05-14",
    )
    slab_inspection_again = _seed(
        db,
        capsys,
        "stone_slab_inspection",
        ref
        + "code=SSI-33|slab_length_mm=3050|slab_width_mm=1850|crack_count=255|"
        + "inspection_cents=7043.00|inspected_on=2028-09-10",
    )
    gang_saw_run = _seed(
        db,
        capsys,
        "stone_gang_saw_run",
        ref
        + "code=SGSR-32|saw_name=Gang saw 3|slab_count=295|blade_count=26|sawing_cents=2762.00|"
        + "run_on=2028-08-25",
    )
    resin_treatment_batch = _seed(
        db,
        capsys,
        "stone_resin_treatment_batch",
        ref
        + "code=SRTB-35|resin_kind=acrylic|slab_count=174|treatment_cents=5214.00|"
        + "treated_on=2028-03-03",
    )
    aframe_transport_order = _seed(
        db,
        capsys,
        "stone_aframe_transport_order",
        ref
        + "code=SATO-38|carrier_name=Stonehaul Ltd|aframe_count=53|load_weight_grams=26600000|"
        + "transport_cents=2144.00|loaded_on=2028-04-13",
    )
    warehouse_receipt = _seed(
        db,
        capsys,
        "stone_warehouse_receipt",
        ref
        + "code=SWR-41|warehouse_name=Slab Warehouse 6|crate_count=312|"
        + "stored_weight_grams=43400000|storage_cents=6435.00|received_on=2028-02-20",
    )
    _move(db, capsys, "stone_consignment", parent["id"], "loaded")
    _move(db, capsys, "stone_slab_crate", slab_crate["id"], "polished", "crated", "shipped")
    _move(
        db, capsys, "stone_block_quarry_lot", block_quarry_lot["id"], "squared", "graded", "shipped"
    )
    _move(db, capsys, "stone_slab_inspection", slab_inspection["id"], "inspected", "passed")
    _move(db, capsys, "stone_slab_inspection", slab_inspection_failed["id"], "inspected", "failed")
    _move(db, capsys, "stone_slab_inspection", slab_inspection_again["id"], "inspected", "passed")
    _move(db, capsys, "stone_gang_saw_run", gang_saw_run["id"], "sawing", "slabbed", "released")
    _move(
        db,
        capsys,
        "stone_resin_treatment_batch",
        resin_treatment_batch["id"],
        "treated",
        "cured",
        "certified",
    )
    _move(
        db,
        capsys,
        "stone_aframe_transport_order",
        aframe_transport_order["id"],
        "loaded",
        "despatched",
        "delivered",
    )
    _move(db, capsys, "stone_warehouse_receipt", warehouse_receipt["id"], "received", "stored")
    assert _get(db, capsys, "stone_consignment", parent["id"])["state"] == "loaded"
    assert _get(db, capsys, "stone_consignment", cancelled["id"])["state"] == "cancelled"
    assert _get(db, capsys, "stone_slab_inspection", slab_inspection["id"])["state"] == "passed"
    assert (
        _get(db, capsys, "stone_slab_inspection", slab_inspection_failed["id"])["state"] == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "granite-marble-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "loaded": 1},
                "stone_slab_crate_by_finish": {"brushed": 1},
                "stone_slab_inspection_by_state": {"failed": 1, "passed": 2},
            },
            "granite-marble-logistics-by-stone-kind": {
                "freight_cents_by_stone_kind": {"marble": 1_777_400},
                "freight_total_cents": 2_629_100,
                "freight_known": 2,
            },
            "granite-marble-logistics-crate-costs": {
                "shipped_stone_slab_crate_totals": {"crating_cents": 828_900, "slab_count": 278},
                "inspection_cents_by_state": {"failed": 275_700, "passed": 1_471_400},
            },
        },
    )
    assert _analytics(db, capsys, "granite-marble-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "loaded": 1},
        "consignments_by_stone_kind": {"marble": 1, "travertine": 1},
        "crate_count": 4788,
        "freight_cents": 1_777_400,
        "slab_inspections_by_state": {"failed": 1, "passed": 2},
        "slab_inspections_pass_bp": 6667,
        "shipped_crate_weight_grams": 15_700_000,
        "shipped_lot_grams_by_quarry": {"Alto Quarry": 32_500_000},
        "resin_batches_by_resin_kind": {"acrylic": 1},
    }


def test_leather_hide_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "leather_hide_consignment",
        "reference=LEA-529|hide_kind=goat|process_stage=finished|pallet_count=312|"
        "freight_cents=20777.00|ship_on=2028-08-25",
    )
    assert parent["id"] == "leather_hide_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_077_700)
    cancelled = _seed(
        db,
        capsys,
        "leather_hide_consignment",
        "reference=LEA-532|hide_kind=buffalo|process_stage=raw_salted|pallet_count=636|"
        "freight_cents=11520.00|ship_on=2028-01-10",
    )
    _move(db, capsys, "leather_hide_consignment", cancelled["id"], "cancelled")
    ref = f"leather_hide_consignment={parent['id']}|"
    hide_pallet_lot = _seed(
        db,
        capsys,
        "leather_hide_pallet_lot",
        ref
        + "code=LHPL-23|grade_name=TR1|hide_count=285|lot_weight_grams=48200000|"
        + "lot_cents=8892.00|packed_on=2028-09-09",
    )
    hide_grading_inspection = _seed(
        db,
        capsys,
        "leather_hide_grading_inspection",
        ref
        + "code=LHGI-26|defect_count=2|thickness_mm=14|inspection_cents=2144.00|"
        + "inspected_on=2028-04-13",
    )
    hide_grading_inspection_failed = _seed(
        db,
        capsys,
        "leather_hide_grading_inspection",
        ref
        + "code=LHGI-28|defect_count=4|thickness_mm=14|inspection_cents=6430.00|"
        + "inspected_on=2028-08-09",
    )
    hide_grading_inspection_again = _seed(
        db,
        capsys,
        "leather_hide_grading_inspection",
        ref
        + "code=LHGI-30|defect_count=6|thickness_mm=14|inspection_cents=1516.00|"
        + "inspected_on=2028-03-05",
    )
    wet_blue_drum_batch = _seed(
        db,
        capsys,
        "leather_wet_blue_drum_batch",
        ref
        + "code=LWBDB-29|tannery_name=Riverside Tannery|hide_count=43|chrome_content_bp=340|"
        + "tanning_cents=8274.00|tanned_on=2028-05-23",
    )
    salted_hide_cure = _seed(
        db,
        capsys,
        "leather_salted_hide_cure",
        ref
        + "code=LSHC-32|salt_grams=21800000|cure_days=21|curing_cents=1526.00|"
        + "salted_on=2028-09-01",
    )
    chrome_compliance_test = _seed(
        db,
        capsys,
        "leather_chrome_compliance_test",
        ref
        + "code=LCCT-35|hexavalent_chrome_bp=18|sample_count=181|test_cents=5817.00|"
        + "tested_on=2028-07-08",
    )
    warehouse_receipt = _seed(
        db,
        capsys,
        "leather_warehouse_receipt",
        ref
        + "code=LWR-38|warehouse_name=Hide Warehouse 2|pallet_count=60|"
        + "stored_weight_grams=59100000|storage_cents=2747.00|received_on=2028-08-18",
    )
    traceability_declaration = _seed(
        db,
        capsys,
        "leather_traceability_declaration",
        ref
        + "code=LTD-41|farm_count=208|traced_share_bp=9250|declaration_cents=5199.00|"
        + "verified_on=2028-03-22",
    )
    _move(db, capsys, "leather_hide_consignment", parent["id"], "loaded")
    _move(
        db,
        capsys,
        "leather_hide_pallet_lot",
        hide_pallet_lot["id"],
        "stacked",
        "wrapped",
        "shipped",
    )
    _move(
        db,
        capsys,
        "leather_hide_grading_inspection",
        hide_grading_inspection["id"],
        "inspected",
        "passed",
    )
    _move(
        db,
        capsys,
        "leather_hide_grading_inspection",
        hide_grading_inspection_failed["id"],
        "inspected",
        "failed",
    )
    _move(
        db,
        capsys,
        "leather_hide_grading_inspection",
        hide_grading_inspection_again["id"],
        "inspected",
        "passed",
    )
    _move(
        db,
        capsys,
        "leather_wet_blue_drum_batch",
        wet_blue_drum_batch["id"],
        "tanning",
        "shaved",
        "graded",
    )
    _move(
        db,
        capsys,
        "leather_salted_hide_cure",
        salted_hide_cure["id"],
        "stacked",
        "cured",
        "released",
    )
    _move(
        db,
        capsys,
        "leather_chrome_compliance_test",
        chrome_compliance_test["id"],
        "analysed",
        "passed",
    )
    _move(db, capsys, "leather_warehouse_receipt", warehouse_receipt["id"], "received", "stored")
    _move(
        db,
        capsys,
        "leather_traceability_declaration",
        traceability_declaration["id"],
        "mapped",
        "verified",
    )
    assert _get(db, capsys, "leather_hide_consignment", parent["id"])["state"] == "loaded"
    assert _get(db, capsys, "leather_hide_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "leather_hide_grading_inspection", hide_grading_inspection["id"])["state"]
        == "passed"
    )
    assert (
        _get(db, capsys, "leather_hide_grading_inspection", hide_grading_inspection_failed["id"])[
            "state"
        ]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "leather-hide-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "loaded": 1},
                "leather_hide_pallet_lot_by_grade_name": {"TR1": 1},
                "leather_hide_grading_inspection_by_state": {"failed": 1, "passed": 2},
            },
            "leather-hide-logistics-by-hide-kind": {
                "freight_cents_by_hide_kind": {"goat": 2_077_700},
                "freight_total_cents": 3_229_700,
                "freight_known": 2,
            },
            "leather-hide-logistics-pallet-lot-costs": {
                "shipped_leather_hide_pallet_lot_totals": {"lot_cents": 889_200, "hide_count": 285},
                "inspection_cents_by_state": {"failed": 643_000, "passed": 366_000},
            },
        },
    )
    assert _analytics(db, capsys, "leather-hide-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "loaded": 1},
        "consignments_by_hide_kind": {"buffalo": 1, "goat": 1},
        "pallet_count": 312,
        "freight_cents": 2_077_700,
        "grading_inspections_by_state": {"failed": 1, "passed": 2},
        "grading_inspections_pass_bp": 6667,
        "shipped_lot_weight_grams": 48_200_000,
        "graded_tanning_cents_by_tannery": {"Riverside Tannery": 827_400},
        "consignments_by_process_stage": {"finished": 1, "raw_salted": 1},
    }
    assert _position(db, capsys, "leather-hide-consignment-position", parent["id"]) == {
        "reference": "LEA-529",
        "hide_kind": "goat",
        "process_stage": "finished",
        "pallet_count": 312,
        "shipped_hides": 285,
        "shipped_lot_cents": 889_200,
        "stored_pallets": 60,
        "stored_pallet_bp": 1923,
        "graded_wet_blue_hides": 43,
        "grading_pass_bp": 6667,
        "failed_grading_inspections": 1,
    }
