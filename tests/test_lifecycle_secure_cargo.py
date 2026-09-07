"""Lifecycle depth for every secure cargo entity, parents and children.

Each row walks a distinct legal path (including failure, damage and
retest recoveries), refuses one named required field, and refuses
illegal moves at both ends of the walk.
"""

import pytest

from commodity_rows import SECURE_CARGO_ROWS
from conftest import ACTOR, assert_requires_fields, payload_for, refuses, seed_walk
from manifestline.engine import Engine
from manifestline.errors import DomainError

# entity, initial state, legal walk, illegal first move, required
# field refused alone, distinct stored identity and measure.
LIFECYCLE_ROWS = [
    "vaccine_consignment|contracted|packed>shipped>delivered|delivered|vaccine_kind|"
    "reference=LC-01,freight_cents=7714",
    "vaccine_batch_lot|received|quarantined>released|released|facility_name|"
    "code=LC-02,batch_cents=10425",
    "vaccine_cold_chain_run|started|stabilised>monitored>completed|completed|vaccine_consignment|"
    "code=LC-03,monitoring_cents=13136",
    "vaccine_potency_assay|sampled|incubated>failed>retested>passed|passed|vaccine_consignment|"
    "code=LC-04,potency_bp=649",
    "vaccine_fill_finish_run|queued|filling>capping>labelling|labelling|fill_kind|"
    "code=LC-05,filling_cents=18558",
    "vaccine_export_certificate|drafted|declared>verified|verified|vaccine_consignment|"
    "code=LC-06,site_count=45",
    "vaccine_depot_receipt|expected|received>damaged>stored>released|released|code|"
    "code=LC-07,stored_grams=6140",
    "vaccine_shipper_packing_order|requested|lined>filled>sealed>despatched|despatched|"
    "vaccine_consignment|code=LC-08,packing_cents=26691",
    "blood_product_consignment|booked|packed>shipped>delivered|delivered|reference|"
    "reference=LC-09,freight_cents=29402",
    "blood_product_donation_lot|received|screened>cleared|cleared|code|code=LC-10,unit_grams=8339",
    "blood_product_screening_run|queued|testing>reported|reported|panel_kind|"
    "code=LC-11,screening_cents=34824",
    "blood_product_compatibility_assay|sampled|crossmatched>failed>retested>passed|passed|"
    "blood_product_consignment|code=LC-12,match_bp=1745",
    "blood_product_component_processing_run|queued|separating>irradiating>freezing|freezing|code|"
    "code=LC-13,processed_grams=10538",
    "blood_product_transfusion_certificate|drafted|declared>verified|verified|certificate_kind|"
    "code=LC-14,centre_count=101",
    "blood_product_blood_bank_receipt|expected|received>quarantined>stored>released|released|"
    "blood_product_consignment|code=LC-15,cooler_count=108",
    "blood_product_cooler_packing_order|requested|conditioned>filled>sealed>despatched|"
    "despatched|blood_product_consignment|code=LC-16,packed_grams=12737",
    "organ_transport_consignment|allocated|packed>shipped>delivered|delivered|pack_kind|"
    "reference=LC-17,freight_cents=51090",
    "organ_transport_donor_referral_lot|referred|assessed>accepted|accepted|"
    "organ_transport_consignment|code=LC-18,case_count=129",
    "organ_transport_perfusion_run|primed|perfusing>stabilised>completed|completed|code|"
    "code=LC-19,perfusion_cents=56512",
    "organ_transport_viability_assay|sampled|analysed>failed>retested>passed|passed|"
    "organ_transport_consignment|code=LC-20,viability_bp=2841",
    "organ_transport_preservation_run|queued|flushing>cooling>sealing|sealing|"
    "organ_transport_consignment|code=LC-21,circuit_count=150",
    "organ_transport_transplant_certificate|drafted|declared>verified|verified|code|"
    "code=LC-22,hospital_count=157",
    "organ_transport_theatre_receipt|expected|received>stored>released|released|theatre_name|"
    "code=LC-23,storage_cents=67356",
    "organ_transport_case_packing_order|requested|lined>filled>sealed>despatched|despatched|"
    "organ_transport_consignment|code=LC-24,case_count=171",
    "currency_shipment_consignment|contracted|counted>shipped>delivered|delivered|currency_kind|"
    "reference=LC-25,freight_cents=72778",
    "currency_shipment_vault_lot|received|counted>verified|verified|vault_name|"
    "code=LC-26,counting_cents=75489",
    "currency_shipment_counting_run|queued|counting>banding>bundling|bundling|"
    "currency_shipment_consignment|code=LC-27,counting_cents=78200",
    "currency_shipment_authenticity_assay|sampled|scanned>failed>retested>passed|passed|"
    "currency_shipment_consignment|code=LC-28,authenticity_bp=3937",
    "currency_shipment_sealing_run|queued|sealing>strapping>labelling|labelling|seal_kind|"
    "code=LC-29,sealing_cents=83622",
    "currency_shipment_central_bank_certificate|drafted|declared>verified|verified|"
    "currency_shipment_consignment|code=LC-30,branch_count=213",
    "currency_shipment_vault_receipt|expected|received>breached>stored>released|released|code|"
    "code=LC-31,stored_grams=23732",
    "currency_shipment_cassette_packing_order|requested|lined>filled>sealed>despatched|"
    "despatched|currency_shipment_consignment|code=LC-32,packing_cents=91755",
    "bullion_consignment|contracted|assayed>shipped>delivered|delivered|reference|"
    "reference=LC-33,freight_cents=94466",
    "bullion_refinery_lot|received|weighed>accepted|accepted|code|code=LC-34,bar_grams=25931",
    "bullion_melting_run|charged|molten>cast>cooled|failed|furnace_name|"
    "code=LC-35,melting_cents=99888",
    "bullion_fineness_assay|sampled|drilled>failed>retested>passed|passed|bullion_consignment|"
    "code=LC-36,fineness_bp=5033",
    "bullion_bar_stamping_run|queued|stamping>serialising>polishing|polishing|code|"
    "code=LC-37,stamped_grams=28130",
    "bullion_vault_certificate|drafted|declared>verified|verified|certificate_kind|"
    "code=LC-38,vault_count=269",
    "bullion_vault_receipt|expected|received>damaged>stored>released|released|"
    "bullion_consignment|code=LC-39,crate_count=276",
    "bullion_crate_packing_order|requested|lined>filled>sealed>despatched|despatched|"
    "bullion_consignment|code=LC-40,packed_grams=30329",
    "gemstone_consignment|contracted|sorted>shipped>delivered|delivered|pack_kind|"
    "reference=LC-41,freight_cents=116154",
    "gemstone_mine_lot|received|sorted>accepted|accepted|gemstone_consignment|"
    "code=LC-42,parcel_count=297",
    "gemstone_cutting_run|queued|cleaving>faceting>polishing|polishing|code|"
    "code=LC-43,cutting_cents=121576",
    "gemstone_grading_assay|sampled|examined>failed>retested>passed|passed|gemstone_consignment|"
    "code=LC-44,clarity_bp=6129",
    "gemstone_parcel_sorting_run|queued|sorting>weighing>sealing|sealing|gemstone_consignment|"
    "code=LC-45,tray_count=318",
    "gemstone_export_certificate|drafted|declared>verified|verified|code|code=LC-46,mine_count=325",
    "gemstone_gem_vault_receipt|expected|received>damaged>stored>released|released|vault_name|"
    "code=LC-47,storage_cents=132420",
    "gemstone_parcel_packing_order|requested|lined>filled>sealed>despatched|despatched|"
    "gemstone_consignment|code=LC-48,parcel_count=339",
    "watch_jewellery_consignment|contracted|inspected>shipped>delivered|delivered|piece_kind|"
    "reference=LC-49,freight_cents=137842",
    "watch_jewellery_atelier_lot|received|inspected>accepted|accepted|atelier_name|"
    "code=LC-50,inspection_cents=140553",
    "watch_jewellery_movement_service_run|queued|servicing>regulating>testing|testing|"
    "watch_jewellery_consignment|code=LC-51,servicing_cents=143264",
    "watch_jewellery_authenticity_assay|sampled|examined>failed>retested>passed|passed|"
    "watch_jewellery_consignment|code=LC-52,authenticity_bp=7225",
    "watch_jewellery_setting_run|queued|setting>polishing>finishing|finishing|setting_kind|"
    "code=LC-53,setting_cents=148686",
    "watch_jewellery_valuation_certificate|drafted|declared>verified|verified|"
    "watch_jewellery_consignment|code=LC-54,atelier_count=381",
    "watch_jewellery_boutique_receipt|expected|received>damaged>stored>released|released|code|"
    "code=LC-55,stored_grams=41324",
    "watch_jewellery_box_packing_order|requested|lined>filled>sealed>despatched|despatched|"
    "watch_jewellery_consignment|code=LC-56,packing_cents=156819",
]


@pytest.mark.parametrize("row", LIFECYCLE_ROWS, ids=[r.split("|")[0] for r in LIFECYCLE_ROWS])
def test_entity_lifecycle(engine: Engine, seed, row: str) -> None:
    entity, initial, walk, illegal, missing, over = row.split("|")
    overrides = {}
    for pair in over.split(","):
        field, _, value = pair.partition("=")
        overrides[field] = int(value) if value.isdigit() else value
    assert_requires_fields(engine, entity)
    payload = payload_for(engine, entity)
    payload.pop(missing)
    with pytest.raises(DomainError) as caught:
        engine.create(ACTOR, entity, payload)
    assert (caught.value.code, caught.value.message) == (
        "missing_field",
        f"{entity}.{missing} is required",
    )
    created = seed(entity, **overrides)
    assert created["state"] == initial
    assert created["id"].startswith(f"{entity}-")
    for field, value in overrides.items():
        assert created[field] == value
    assert engine.get(ACTOR, entity, created["id"])["state"] == initial
    assert created["id"] in {r["id"] for r in engine.list_rows(ACTOR, entity)}
    assert engine.group_count(ACTOR, entity, "state")[initial] >= 1
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, created["id"], illegal)
    assert (caught.value.code, caught.value.message) == (
        "invalid_transition",
        f"{entity} cannot move {initial} -> {illegal}",
    )
    for state in walk.split(">"):
        assert engine.transition(ACTOR, entity, created["id"], state)["state"] == state
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, created["id"], initial)
    assert engine.get(ACTOR, entity, created["id"])["state"] == walk.rsplit(">", 1)[-1]


# parent, counted-state step, bogus state spelling.
PARENT_ROWS = [
    ("vaccine_consignment", "packed", "vacuum-sealed"),
    ("blood_product_consignment", "packed", "in-transit-now"),
    ("organ_transport_consignment", "packed", "perfusion-done"),
    ("currency_shipment_consignment", "counted", "vault-open"),
    ("bullion_consignment", "assayed", "mint-sealed"),
    ("gemstone_consignment", "sorted", "parcel-open"),
    ("watch_jewellery_consignment", "inspected", "box-open"),
]


@pytest.mark.parametrize("entity,step,bogus", PARENT_ROWS)
def test_parent_row_exact_delivered_and_cancelled(
    engine: Engine, seed, entity: str, step: str, bogus: str
) -> None:
    row = SECURE_CARGO_ROWS[entity]
    created = seed(entity, **row)
    for field, value in row.items():
        assert created[field] == value
    with refuses("unique_violation"):
        seed(entity, **row)
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, created["id"], bogus)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        f"{entity} has no state '{bogus}'",
    )
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, created["id"], "delivered")
    assert engine.transition(ACTOR, entity, created["id"], step)["state"] == step
    assert engine.transition(ACTOR, entity, created["id"], "shipped")["state"] == "shipped"
    assert engine.transition(ACTOR, entity, created["id"], "delivered")["state"] == "delivered"
    with refuses("invalid_transition"):
        engine.transition(ACTOR, entity, created["id"], step)
    cancelled_row = dict(row, reference=row["reference"] + "-CX")
    cancelled = seed_walk(engine, seed, entity, ("cancelled",), **cancelled_row)
    for target in (step, "shipped", "delivered", "cancelled"):
        with pytest.raises(DomainError) as caught:
            engine.transition(ACTOR, entity, cancelled["id"], target)
        assert caught.value.code == "invalid_transition"
        assert caught.value.message == f"{entity} cannot move cancelled -> {target}"
