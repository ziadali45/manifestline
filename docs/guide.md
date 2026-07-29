# Operations guide

Every command block below is executed by the documentation test suite
against a fresh database, so the guide cannot drift from the CLI.

## 1. Set up parties and a booking

```bash
manifestline --db demo.db init
manifestline --db demo.db entity create shipper --set code=ACME --set name="Acme Exports" --set country=EG --set credit_limit_cents=5000.00
manifestline --db demo.db entity create consignee --set code=BUYER --set name="Buyer GmbH" --set country=DE
manifestline --db demo.db entity create carrier --set code=MSK --set name="Example Line" --set mode=sea
manifestline --db demo.db entity list shipper
```

## 2. Quote and book

```bash
manifestline --db demo.db entity create rate_quote --set reference=Q-1 --set shipper=shipper-000001 --set origin=EGALY --set destination=DEHAM --set mode=sea --set total_cents=2400.00 --set valid_until=2099-01-01
manifestline --db demo.db entity transition rate_quote rate_quote-000001 sent
manifestline --db demo.db service accept-quote rate_quote-000001 --today 2026-12-27
manifestline --db demo.db entity create booking --set reference=B-1 --set shipper=shipper-000001 --set consignee=consignee-000001 --set mode=sea --set origin=EGALY --set destination=DEHAM --set pieces=120 --set gross_grams=840000
manifestline --db demo.db service confirm-booking booking-000001
```

## 3. Shipment, documents and milestones

```bash
manifestline --db demo.db entity create shipment --set reference=S-1 --set booking=booking-000001 --set shipper=shipper-000001 --set consignee=consignee-000001 --set mode=sea --set origin=EGALY --set destination=DEHAM --set etd=2027-01-05 --set eta=2027-01-25
manifestline --db demo.db entity create document --set reference=DOC-1 --set shipment=shipment-000001 --set doc_type=bill_of_lading
manifestline --db demo.db entity create milestone --set shipment=shipment-000001 --set kind=departed --set expected_on=2027-01-05
manifestline --db demo.db service advance-milestone milestone-000001 --reached-on 2027-01-05
manifestline --db demo.db diary --today 2027-01-01
```

## 4. Customs and duty

```bash
manifestline --db demo.db entity create customs_broker --set code=BRK --set name="Broker Co" --set licence_no=LIC-1
manifestline --db demo.db entity create customs_declaration --set reference=CD-1 --set shipment=shipment-000001 --set broker=customs_broker-000001 --set regime=export --set customs_value_cents=10000.00
manifestline --db demo.db entity create declaration_line --set customs_declaration=customs_declaration-000001 --set tariff_code=0901 --set description=Coffee --set value_cents=10000.00 --set duty_bp=5
manifestline --db demo.db entity transition customs_declaration customs_declaration-000001 submitted
manifestline --db demo.db service assess-duty customs_declaration-000001
manifestline --db demo.db entity transition duty_assessment duty_assessment-000001 paid
manifestline --db demo.db report run duty-collected
```

## 5. Charges, invoice and payment

```bash
manifestline --db demo.db entity create client_account --set code=ACC-1 --set shipper=shipper-000001 --set currency=USD --set credit_limit_cents=5000.00
manifestline --db demo.db entity create invoice --set number=INV-1 --set client_account=client_account-000001 --set due_on=2027-02-01
manifestline --db demo.db entity create invoice_line --set invoice=invoice-000001 --set description=Freight --set amount_cents=2400.00
manifestline --db demo.db service issue-invoice invoice-000001
manifestline --db demo.db service record-payment invoice-000001 --amount 2400.00 --paid-on 2027-01-20 --method bank_transfer
manifestline --db demo.db entity get invoice invoice-000001
manifestline --db demo.db report run invoice-ageing
```

## 6. Screening, calculators, checks and reports

```bash
manifestline --db demo.db service screen-party "Acme Exports" --today 2026-12-27
manifestline --db demo.db calc run volumetric-grams --set length_mm=1200 --set width_mm=1000 --set height_mm=800 --set divisor=6000
manifestline --db demo.db calc run duty --set customs_value_cents=1000000 --set duty_bp=500
manifestline --db demo.db check run all --today 2026-12-27
manifestline --db demo.db report run catalogue-summary
manifestline --db demo.db health
```

## 7. Export, portal and backup

```bash
manifestline --db demo.db export shipment
manifestline --db demo.db portal export client_account-000001
manifestline --db demo.db backup create demo-backup.db
manifestline --db demo.db audit --limit 5
```

## 8. Free time, landed cost and dunning

```bash
manifestline --db demo.db service detention-position shipment-000001 --today 2027-02-10 --free-days 7
manifestline --db demo.db service landed-cost customs_declaration-000001
manifestline --db demo.db service dunning-ladder --today 2027-03-20
manifestline --db demo.db service milestone-forecast --today 2027-01-01 --horizon-days 14
```

## 9. Cold chain (reefer)

Worked cold chain records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create reefer_booking --set reference=RB-100 --set commodity="frozen peas" --set setpoint_celsius="-18.0" --set ventilation_cbm_per_hour=0 --set humidity_bp=8500 --set freight_cents=4200.00 --set load_on=2027-03-01
manifestline --db demo.db entity create temperature_log --set reefer_booking=reefer_booking-000001 --set recorded_on=2027-03-02 --set supply_celsius="-18.4" --set return_celsius="-17.9" --set deviation_tenths=4 --set probe_count=3
manifestline --db demo.db entity create precool_record --set reefer_booking=reefer_booking-000001 --set code=PC-7 --set target_celsius="-20.0" --set started_on=2027-02-28 --set duration_minutes=180 --set energy_kwh=96 --set cost_cents=145.00
manifestline --db demo.db entity create reefer_alarm --set reefer_booking=reefer_booking-000001 --set code=AL-31 --set alarm_type=high_temp --set severity=major --set raised_on=2027-03-03 --set response_minutes=42 --set repair_cents=380.00
manifestline --db demo.db entity create setpoint_change --set reefer_booking=reefer_booking-000001 --set reference=SPC-9 --set old_setpoint_celsius="-18.0" --set new_setpoint_celsius="-16.0" --set reason="customer instruction" --set requested_on=2027-03-04 --set handling_cents=25.00
manifestline --db demo.db entity create cold_chain_breach --set reefer_booking=reefer_booking-000001 --set reference=CCB-4 --set excursion_minutes=95 --set max_deviation_tenths=38 --set affected_pallets=6 --set cargo_value_cents=12500.00 --set detected_on=2027-03-05
manifestline --db demo.db entity create reefer_inspection --set reefer_booking=reefer_booking-000001 --set code=RI-12 --set inspected_on=2027-02-25 --set inspector="M. Haddad" --set defect_count=0 --set fee_cents=90.00 --set next_due_on=2027-08-25
manifestline --db demo.db entity create genset_assignment --set reefer_booking=reefer_booking-000001 --set code=GS-55 --set genset_serial=GEN-8841 --set fuel_litres=320 --set hire_cents=650.00 --set mounted_on=2027-03-01
manifestline --db demo.db entity transition reefer_booking reefer_booking-000001 confirmed
manifestline --db demo.db report run reefer-pipeline
manifestline --db demo.db report run reefer-freight-by-commodity
manifestline --db demo.db report run reefer-incident-costs
```

## 10. Air cargo (air_cargo)

Worked air cargo records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create air_waybill --set number=157-12345675 --set origin_airport=CAI --set destination_airport=FRA --set pieces=40 --set chargeable_grams=850000 --set freight_cents=2550.00 --set issued_on=2027-03-01
manifestline --db demo.db entity create flight_booking --set air_waybill=air_waybill-000001 --set reference=FB-21 --set flight_number=MS785 --set departs_on=2027-03-02 --set allocated_grams=900000 --set allotment_pieces=40 --set rate_cents=3.10
manifestline --db demo.db entity create uld --set code=AKE12345MS --set uld_type=ake --set station=CAI --set tare_grams=100000 --set max_gross_grams=1588000 --set lease_cents=180.00
manifestline --db demo.db entity create air_screening --set air_waybill=air_waybill-000001 --set reference=SCR-8 --set method=xray --set screener="S. Nasser" --set screened_on=2027-03-01 --set pieces_screened=40 --set fee_cents=120.00
manifestline --db demo.db entity create known_shipper --set code=KS-EG-441 --set legal_name="Acme Exports Ltd" --set validated_on=2027-01-10 --set expires_on=2028-01-09 --set sites_count=2 --set audit_fee_cents=750.00
manifestline --db demo.db entity create air_capacity --set reference=CAP-03 --set origin_airport=CAI --set destination_airport=FRA --set flight_on=2027-03-02 --set capacity_grams=12000000 --set booked_grams=850000 --set price_cents=2.95
manifestline --db demo.db entity create dim_weight_check --set air_waybill=air_waybill-000001 --set reference=DIM-6 --set length_mm=1200 --set width_mm=1000 --set height_mm=800 --set volumetric_grams=160000 --set actual_grams=140000 --set adjustment_cents=62.00
manifestline --db demo.db entity create airline_claim --set air_waybill=air_waybill-000001 --set reference=ACL-17 --set claim_type=damage --set claimed_cents=480.00 --set pieces_affected=3 --set filed_on=2027-03-09
manifestline --db demo.db entity transition air_waybill air_waybill-000001 in_transit
manifestline --db demo.db report run air-waybill-pipeline
manifestline --db demo.db report run air-freight-revenue
manifestline --db demo.db report run air-screening-posture
```

## 11. Rail freight (rail_freight)

Worked rail freight records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create rail_consignment --set reference=RC-700 --set origin_station=Alexandria --set destination_station=Khartoum --set wagons=12 --set gross_grams=480000000 --set freight_cents=18000.00 --set departs_on=2027-03-04
manifestline --db demo.db entity create wagon_assignment --set rail_consignment=rail_consignment-000001 --set number=WGN-55021 --set wagon_type=covered --set capacity_grams=60000000 --set hire_cents=950.00 --set assigned_on=2027-03-03
manifestline --db demo.db entity create rail_schedule --set reference=RS-44 --set train_number=T-901 --set origin_station=Alexandria --set destination_station=Khartoum --set departs_on=2027-03-04 --set arrives_on=2027-03-09 --set slots=30
manifestline --db demo.db entity create border_transhipment --set rail_consignment=rail_consignment-000001 --set reference=BT-19 --set border_station="Wadi Halfa" --set gauge_from_mm=1435 --set gauge_to_mm=1067 --set dwell_hours=36 --set handling_cents=2100.00 --set arrived_on=2027-03-07
manifestline --db demo.db entity create rail_tariff --set code=RT-ALX-KRT --set origin_station=Alexandria --set destination_station=Khartoum --set rate_cents=42.00 --set valid_from=2027-01-01 --set valid_until=2027-12-31 --set discount_bp=500 --set min_grams=10000000
manifestline --db demo.db entity create train_slot --set rail_schedule=rail_schedule-000001 --set code=SLOT-901-A --set wagon_capacity=12 --set price_cents=6000.00 --set slot_on=2027-03-04
manifestline --db demo.db entity create rail_delay --set rail_consignment=rail_consignment-000001 --set reference=RD-23 --set cause=border --set delay_minutes=2160 --set compensation_cents=750.00 --set reported_on=2027-03-08
manifestline --db demo.db entity create intermodal_transfer --set rail_consignment=rail_consignment-000001 --set reference=IMT-31 --set from_mode=rail --set to_mode=road --set lifts=12 --set handling_cents=1440.00 --set transfer_on=2027-03-10
manifestline --db demo.db entity transition rail_consignment rail_consignment-000001 in_transit
manifestline --db demo.db report run rail-pipeline
manifestline --db demo.db report run rail-freight-by-origin
manifestline --db demo.db report run rail-delay-costs
```

## 12. Road freight (road_freight)

Worked road freight records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create haulage_order --set reference=HO-810 --set pickup_place="Alexandria port" --set delivery_place="6th of October City" --set pallets=26 --set gross_grams=21000000 --set haulage_cents=1850.00 --set collect_on=2027-03-02
manifestline --db demo.db entity create truck_assignment --set haulage_order=haulage_order-000001 --set registration=EG-48291 --set driver_name="K. Mansour" --set trailer_type=curtain --set capacity_grams=24000000 --set day_rate_cents=450.00 --set assigned_on=2027-03-02
manifestline --db demo.db entity create driver_record --set code=DRV-114 --set full_name="Karim Mansour" --set licence_number=LIC-77821 --set licence_expiry=2029-05-01 --set weekly_hours=48 --set wage_cents=3200.00
manifestline --db demo.db entity create cmr_note --set haulage_order=haulage_order-000001 --set number=CMR-2027-091 --set consignor="Acme Exports" --set consignee_name="Buyer GmbH" --set packages=26 --set gross_grams=21000000 --set declared_value_cents=24000.00 --set issued_on=2027-03-02
manifestline --db demo.db entity create road_toll --set haulage_order=haulage_order-000001 --set reference=TOLL-66 --set toll_road="Cairo-Alexandria desert road" --set country=EG --set amount_cents=125.00 --set distance_km=220 --set tolled_on=2027-03-02
manifestline --db demo.db entity create road_delivery_appointment --set haulage_order=haulage_order-000001 --set reference=RDA-18 --set warehouse="October DC" --set window_on=2027-03-03 --set bay_number=B7 --set waiting_minutes=35 --set detention_cents=60.00
manifestline --db demo.db entity create vehicle_inspection --set code=VI-209 --set registration=EG-48291 --set inspected_on=2027-02-20 --set inspector="A. Farouk" --set odometer_km=412000 --set defect_count=1 --set fee_cents=150.00
manifestline --db demo.db entity create subcontractor_rate --set code=SCR-ALX-OCT --set lane_from=Alexandria --set lane_to="6th of October City" --set rate_cents=1700.00 --set fuel_surcharge_bp=800 --set min_pallets=10 --set valid_until=2027-06-30
manifestline --db demo.db entity transition haulage_order haulage_order-000001 dispatched
manifestline --db demo.db report run haulage-pipeline
manifestline --db demo.db report run haulage-revenue-by-pickup
manifestline --db demo.db report run road-costs
```

## 13. Port operations (port_operations)

Worked port operations records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create terminal_call --set reference=TC-2027-118 --set vessel_name="MV Nile Star" --set terminal="Alexandria T1" --set eta_on=2027-03-05 --set etd_on=2027-03-07 --set moves=640 --set call_cents=9500.00
manifestline --db demo.db entity create berth_window --set terminal_call=terminal_call-000001 --set code=BW-T1-04 --set berth_name="Berth 4" --set window_on=2027-03-05 --set length_mm=320000 --set fee_cents=2800.00
manifestline --db demo.db entity create stevedore_order --set terminal_call=terminal_call-000001 --set reference=STV-77 --set gang_size=18 --set shift=night --set moves=320 --set labour_cents=4100.00 --set ordered_on=2027-03-04
manifestline --db demo.db entity create terminal_charge --set terminal_call=terminal_call-000001 --set reference=TCH-301 --set charge_type=thc --set amount_cents=185.00 --set units=40 --set charged_on=2027-03-06
manifestline --db demo.db entity create gate_pass --set reference=GP-9917 --set terminal="Alexandria T1" --set driver_name="K. Mansour" --set valid_on=2027-03-06 --set visits=1 --set fee_cents=25.00
manifestline --db demo.db entity create vessel_arrival --set reference=VA-118 --set vessel_name="MV Nile Star" --set voyage_number=V118E --set terminal="Alexandria T1" --set arrived_on=2027-03-05 --set draft_mm=13500 --set pilot_cents=1200.00
manifestline --db demo.db entity create discharge_list --set terminal_call=terminal_call-000001 --set reference=DIS-118 --set containers=320 --set gross_grams=4800000000 --set handling_cents=7200.00 --set discharge_on=2027-03-05
manifestline --db demo.db entity create load_list --set terminal_call=terminal_call-000001 --set reference=LOD-118 --set containers=300 --set gross_grams=4500000000 --set handling_cents=6750.00 --set rolled_count=0 --set load_on=2027-03-06
manifestline --db demo.db entity transition terminal_call terminal_call-000001 berthed
manifestline --db demo.db report run terminal-call-pipeline
manifestline --db demo.db report run terminal-charges-by-type
manifestline --db demo.db report run port-moves
```

## 14. Container leasing (container_leasing)

Worked container leasing records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create lease_agreement --set reference=LA-2027-05 --set lessee_name="Acme Exports" --set starts_on=2027-03-01 --set ends_on=2028-02-29 --set units=25 --set monthly_rate_cents=950.00 --set deposit_cents=5000.00
manifestline --db demo.db entity create container_lease_unit --set lease_agreement=lease_agreement-000001 --set code=CLU-1001 --set equipment_type=40hc --set daily_rate_cents=32.00 --set on_hire_on=2027-03-01
manifestline --db demo.db entity create lease_invoice_run --set lease_agreement=lease_agreement-000001 --set number=LIR-2027-03 --set period_on=2027-03-01 --set units=25 --set total_cents=23750.00
manifestline --db demo.db entity create damage_survey --set container_lease_unit=container_lease_unit-000001 --set reference=DS-88 --set surveyor="Port Survey Co" --set severity=major --set damage_count=4 --set survey_fee_cents=220.00 --set surveyed_on=2027-09-14
manifestline --db demo.db entity create repair_estimate --set damage_survey=damage_survey-000001 --set reference=RE-88 --set labour_cents=640.00 --set parts_cents=910.00 --set total_cents=1550.00 --set repair_days=5 --set valid_until=2027-10-14
manifestline --db demo.db entity create offhire_notice --set container_lease_unit=container_lease_unit-000001 --set reference=OHN-41 --set depot="Alexandria depot" --set notice_on=2028-01-15 --set notice_days=30 --set offhire_cents=960.00
manifestline --db demo.db entity create interchange_receipt --set container_lease_unit=container_lease_unit-000001 --set number=EIR-5501 --set depot="Alexandria depot" --set direction=out --set seal_number=SL-88123 --set fee_cents=35.00 --set exchanged_on=2027-03-01
manifestline --db demo.db entity create lease_renewal --set lease_agreement=lease_agreement-000001 --set reference=LRN-05 --set new_monthly_rate_cents=1026.00 --set term_months=12 --set uplift_bp=800 --set proposed_on=2028-01-20
manifestline --db demo.db entity transition lease_agreement lease_agreement-000001 signed
manifestline --db demo.db report run lease-pipeline
manifestline --db demo.db report run lease-revenue
manifestline --db demo.db report run lease-damage-costs
```

## 15. Freight audit

Open an audit case over a client's carrier invoices, record each rate discrepancy against the contracted tariff, claim the overcharge and track the recovery payment until the saving is realised.

```bash
manifestline --db demo.db entity create audit_case --set reference=AUD-2027-014 --set scope=ocean --set period_start=2026-07-01 --set period_end=2026-12-31 --set invoices_in_scope=342 --set potential_saving_cents=18450.00 --set auditor="M. Haddad"
manifestline --db demo.db entity create rate_discrepancy --set reference=RD-881 --set audit_case=audit_case-000001 --set charge_kind=bunker --set billed_cents=4120.00 --set contracted_cents=3650.00 --set variance_bp=1288 --set detected_on=2027-01-12
manifestline --db demo.db entity create overcharge_claim --set reference=CLM-204 --set rate_discrepancy=rate_discrepancy-000001 --set claimed_cents=470.00 --set filed_on=2027-01-20 --set response_due_on=2027-02-19 --set claim_basis=contract_rate
manifestline --db demo.db entity create audit_saving --set reference=SAV-077 --set audit_case=audit_case-000001 --set saving_kind=rate_correction --set amount_cents=1290.00 --set verified_on=2027-02-02
manifestline --db demo.db entity create carrier_invoice_check --set reference=CHK-5520 --set checked_cents=9864.00 --set tolerance_bp=50 --set lines_checked=18 --set checked_on=2027-01-15 --set result=overbilled
manifestline --db demo.db entity create tariff_reference --set code=EGALY-DEHAM-BAF --set lane=EGALY-DEHAM --set charge_kind=bunker --set rate_cents=185.00 --set effective_from=2027-01-01 --set effective_to=2027-03-31 --set currency=USD
manifestline --db demo.db entity create audit_rule --set code=RULE-BAF-2PCT --set rule_kind=rate_match --set threshold_bp=200 --set max_variance_cents=250.00 --set applies_to=ocean
manifestline --db demo.db entity create recovery_payment --set reference=REC-331 --set overcharge_claim=overcharge_claim-000001 --set amount_cents=470.00 --set received_on=2027-03-04 --set method=credit_note --set bank_reference=CN-9917
manifestline --db demo.db report run audit-recovery-position
manifestline --db demo.db report run audit-findings-mix
manifestline --db demo.db report run audit-savings
```

## 16. Overseas agents

Record the agency agreement first; commissions, profit shares, statements, visits, service reviews and disputes all hang off it, and a remittance settles an issued statement.

```bash
manifestline --db demo.db entity create agent_agreement --set code=AGT-DE-01 --set agent_name="Hanseatic Forwarding GmbH" --set country=DE --set territory="Northern Germany" --set commission_bp=250 --set profit_share_bp=5000 --set signed_on=2027-01-10 --set expires_on=2028-01-09
manifestline --db demo.db entity create agent_commission --set reference=COM-4102 --set agent_agreement=agent_agreement-000001 --set basis_cents=2400.00 --set rate_bp=250 --set amount_cents=60.00 --set earned_on=2027-01-25
manifestline --db demo.db entity create profit_share --set reference=PS-2027-01 --set agent_agreement=agent_agreement-000001 --set period=2027-01 --set gross_profit_cents=9800.00 --set share_bp=5000 --set share_cents=4900.00 --set shipments_count=41
manifestline --db demo.db entity create agent_statement --set number=AST-2027-01 --set agent_agreement=agent_agreement-000001 --set period=2027-01 --set opening_cents=1250.00 --set closing_cents=6210.00 --set due_on=2027-02-28 --set lines_count=43
manifestline --db demo.db entity create agent_visit --set reference=VIS-118 --set agent_agreement=agent_agreement-000001 --set visited_on=2027-03-08 --set visitor="S. Nasser" --set purpose=audit --set travel_cost_cents=845.00 --set findings_count=3
manifestline --db demo.db entity create service_level_review --set reference=SLR-2027-Q1 --set agent_agreement=agent_agreement-000001 --set period=2027-Q1 --set on_time_bp=9400 --set documentation_bp=9750 --set response_hours=6 --set score_bp=9575
manifestline --db demo.db entity create agent_dispute --set reference=DSP-064 --set agent_agreement=agent_agreement-000001 --set dispute_kind=profit_share --set amount_cents=735.00 --set raised_on=2027-02-14
manifestline --db demo.db entity create remittance --set reference=REM-9021 --set agent_statement=agent_statement-000001 --set amount_cents=6210.00 --set currency=EUR --set fx_rate_bp=10825 --set sent_on=2027-02-25 --set bank_charges_cents=18.00
manifestline --db demo.db report run agent-commission-position
manifestline --db demo.db report run agent-profit-share
manifestline --db demo.db report run agent-service-levels
```

## 17. Export controls

Apply for the licence before it is granted, attach its conditions and the end-use statement, classify controlled goods, and record any screening override or restricted-party listing that affects a shipment.

```bash
manifestline --db demo.db entity create licence_application --set reference=APP-771 --set applicant="Nile Precision Industries" --set goods_description="CNC milling centres, 5-axis" --set value_cents=485000.00 --set submitted_on=2027-01-18 --set authority="Export Control Authority"
manifestline --db demo.db entity create export_licence --set number=EL-2027-0031 --set licence_application=licence_application-000001 --set destination_country=DE --set licence_kind=individual --set value_cap_cents=485000.00 --set quantity_cap=4 --set valid_from=2027-02-01 --set valid_to=2027-08-31
manifestline --db demo.db entity create licence_condition --set code=EL31-C1 --set export_licence=export_licence-000001 --set condition_kind=reporting --set description="Quarterly end-use reports to the authority" --set due_on=2027-05-01
manifestline --db demo.db entity create controlled_goods --set code=CG-220 --set description="5-axis CNC milling centre" --set control_code=2B001 --set quantity=2 --set gross_grams=8400000 --set value_cents=242500.00
manifestline --db demo.db entity create end_use_statement --set reference=EUS-540 --set export_licence=export_licence-000001 --set stated_use="Civilian automotive component machining" --set signed_on=2027-01-28 --set signatory="K. Weber"
manifestline --db demo.db entity create screening_override --set reference=OVR-119 --set party_name="Weber Maschinen GmbH" --set list_name="Consolidated screening list" --set reason="Name match only; registration number differs" --set approved_by="Compliance lead" --set expires_on=2027-04-30 --set matches_count=1
manifestline --db demo.db entity create restricted_party_record --set code=RP-6630 --set party_name="Example Trading FZE" --set country=AE --set list_source=entity_list --set listed_on=2026-11-02 --set aliases_count=3
manifestline --db demo.db entity create control_classification --set code=CLS-2B001-A --set controlled_goods=controlled_goods-000001 --set classification_code=2B001.a --set regime=wassenaar --set classified_on=2027-01-22 --set review_fee_cents=350.00
manifestline --db demo.db report run export-licence-position
manifestline --db demo.db report run controlled-goods-exposure
manifestline --db demo.db report run screening-overrides
```

## 18. Packaging

Approve a packing specification, raise the crating order against it, then evidence the work with timber treatment, photographs, labels and a final pack inspection.

```bash
manifestline --db demo.db entity create packing_spec --set code=SPEC-PUMP-40 --set product="Centrifugal pump, 40 kW" --set material=plywood --set max_gross_grams=1250000 --set length_mm=1800 --set width_mm=900 --set height_mm=1100 --set unit_cost_cents=420.00
manifestline --db demo.db entity create crating_order --set reference=CRT-314 --set packing_spec=packing_spec-000001 --set crate_count=6 --set timber_mm=25 --set quoted_cents=2520.00 --set needed_on=2027-02-11 --set crate_style=closed
manifestline --db demo.db entity create timber_treatment --set reference=TT-902 --set crating_order=crating_order-000001 --set method=heat --set treated_on=2027-02-06 --set core_temp_c=56 --set stamp_code=EG-HT-118 --set pieces_count=144 --set cost_cents=360.00
manifestline --db demo.db entity create packing_photo --set reference=PHO-5510 --set crating_order=crating_order-000001 --set stage=sealed --set file_name=crt314-sealed-03.jpg --set captured_on=2027-02-09 --set size_bytes=2840000
manifestline --db demo.db entity create carton_label --set code=LBL-PUMP-40-H --set packing_spec=packing_spec-000001 --set label_kind=handling --set copies=24 --set printed_on=2027-02-08 --set print_cost_cents=12.00
manifestline --db demo.db entity create pallet_build --set reference=PAL-778 --set pallet_type=eur --set carton_count=48 --set gross_grams=720000 --set height_mm=1450 --set wrap_layers=3
manifestline --db demo.db entity create packaging_material --set code=MAT-PLY-18 --set material_name="Plywood sheet 18 mm, ISPM-15 exempt" --set unit=sheet --set stock_count=210 --set reorder_level=60 --set unit_cost_cents=39.00
manifestline --db demo.db entity create pack_inspection --set reference=PIN-207 --set crating_order=crating_order-000001 --set inspected_on=2027-02-10 --set inspector="R. Farouk" --set defects_count=1 --set drop_test_mm=600 --set result_note="One corner batten re-nailed"
manifestline --db demo.db report run crating-pipeline
manifestline --db demo.db report run packaging-material-stock
manifestline --db demo.db report run pack-quality
```

## 19. Fumigation

Accredit the treatment provider, book the fumigation order, and follow it through gas readings, ventilation, certification and invoicing.

```bash
manifestline --db demo.db entity create treatment_provider --set code=FUM-EG-07 --set provider_name="Delta Fumigation Services" --set country=EG --set accreditation_no=NPPO-EG-447 --set licence_expires_on=2027-12-31 --set crew_count=5 --set day_rate_cents=650.00
manifestline --db demo.db entity create fumigation_order --set reference=FMO-663 --set treatment_provider=treatment_provider-000001 --set commodity="Sesame seed, bagged" --set fumigant=phosphine --set dose_grams=1200 --set quoted_cents=480.00 --set treatment_on=2027-02-15
manifestline --db demo.db entity create treatment_certificate --set number=TC-2027-091 --set fumigation_order=fumigation_order-000001 --set issued_on=2027-02-22 --set standard=importing_country --set exposure_hours=168 --set fee_cents=75.00
manifestline --db demo.db entity create gas_reading --set reference=GAS-3308 --set fumigation_order=fumigation_order-000001 --set reading_ppm=850 --set taken_on=2027-02-17 --set location="Container door, top probe" --set probe_count=4
manifestline --db demo.db entity create ventilation_record --set reference=VEN-412 --set fumigation_order=fumigation_order-000001 --set started_on=2027-02-22 --set clearance_ppm=1 --set fans_count=2 --set duration_hours=9
manifestline --db demo.db entity create phytosanitary_cert --set number=PC-EG-88120 --set commodity="Sesame seed, bagged" --set origin_country=EG --set inspected_on=2027-02-23 --set fee_cents=120.00
manifestline --db demo.db entity create reinspection --set reference=REI-057 --set fumigation_order=fumigation_order-000001 --set reason=certificate_query --set requested_on=2027-02-25 --set live_pests_count=0 --set fee_cents=150.00
manifestline --db demo.db entity create fumigation_invoice --set number=FINV-2291 --set fumigation_order=fumigation_order-000001 --set amount_cents=555.00 --set due_on=2027-03-24 --set gas_cost_cents=195.00 --set labour_cents=285.00
manifestline --db demo.db report run fumigation-pipeline
manifestline --db demo.db report run treatment-compliance
manifestline --db demo.db report run fumigation-revenue
```

## 20. Survey and inspection

Instruct the cargo survey, issue written instructions, and collect the report, damage photographs, tally, fees and equipment condition report.

```bash
manifestline --db demo.db entity create cargo_survey --set reference=SUR-1044 --set survey_kind=loading --set location="Alexandria port, berth 42" --set instructed_on=2027-02-18 --set fee_cents=950.00
manifestline --db demo.db entity create survey_instruction --set reference=INS-1044-A --set cargo_survey=cargo_survey-000001 --set instructions="Tally all bags; photograph hold before loading" --set sent_on=2027-02-18 --set attend_by_on=2027-02-20 --set contact="Duty surveyor"
manifestline --db demo.db entity create cargo_survey_report --set number=SRPT-1044 --set cargo_survey=cargo_survey-000001 --set issued_on=2027-02-24 --set findings_count=4 --set recommendation=accept_with_remarks
manifestline --db demo.db entity create damage_photo --set reference=DPH-7712 --set cargo_survey=cargo_survey-000001 --set damage_kind=torn --set file_name=sur1044-torn-bags-02.jpg --set captured_on=2027-02-20 --set severity_bp=1200
manifestline --db demo.db entity create quantity_survey --set reference=QTY-1044 --set cargo_survey=cargo_survey-000001 --set expected_count=1200 --set counted_count=1194 --set shortfall_count=6 --set unit=bags
manifestline --db demo.db entity create draft_survey --set reference=DRS-208 --set vessel_name="MV Example Star" --set initial_displacement_grams=12500000000 --set final_displacement_grams=18340000000 --set cargo_grams=5840000000 --set surveyed_on=2027-02-21 --set fee_cents=1400.00
manifestline --db demo.db entity create survey_fee --set reference=FEE-1044 --set cargo_survey=cargo_survey-000001 --set basis=fixed --set amount_cents=950.00 --set hours_count=11 --set travel_cents=80.00
manifestline --db demo.db entity create condition_report --set reference=CR-5519 --set cargo_survey=cargo_survey-000001 --set condition=worn --set defects_count=2 --set reported_on=2027-02-20 --set repair_estimate_cents=220.00
manifestline --db demo.db report run survey-pipeline
manifestline --db demo.db report run survey-damage-mix
manifestline --db demo.db report run survey-fees
```

## 21. Demurrage, detention and free time

Open a case when a container passes its free days, agree free time up
front where the trade allows it, and bill, waive or dispute the accrual
from the same record.

```bash
manifestline --db demo.db entity create demurrage_case --set reference=DEM-1 --set container_number=MSKU1234567 --set port_code=EGALY --set charge_kind=demurrage --set free_days=7 --set chargeable_days=4 --set accrued_cents=480.00 --set opened_on=2027-02-01
manifestline --db demo.db entity create free_time_agreement --set reference=FTA-1 --set port_code=EGALY --set free_days=14 --set daily_rate_cents=95.00 --set effective_on=2027-01-01 --set expires_on=2027-12-31
manifestline --db demo.db entity create detention_invoice --set number=DET-100 --set demurrage_case=demurrage_case-000001 --set days_billed=4 --set daily_rate_cents=120.00 --set total_cents=480.00 --set due_on=2027-03-01
manifestline --db demo.db entity create waiver_request --set reference=WVR-1 --set demurrage_case=demurrage_case-000001 --set reason=customs_hold --set days_requested=2 --set amount_cents=240.00 --set requested_on=2027-02-05
manifestline --db demo.db entity create tariff_clock --set reference=CLK-1 --set demurrage_case=demurrage_case-000001 --set clock_kind=demurrage --set started_on=2027-01-25 --set free_days=7 --set elapsed_days=11 --set daily_rate_cents=120.00
manifestline --db demo.db entity create storage_charge --set reference=STO-1 --set demurrage_case=demurrage_case-000001 --set location_code=ALY-YARD-3 --set days_stored=11 --set daily_rate_cents=22.00 --set total_cents=242.00 --set stored_from=2027-01-25
manifestline --db demo.db entity create demurrage_dispute --set reference=DSP-1 --set demurrage_case=demurrage_case-000001 --set grounds=free_time_miscount --set disputed_cents=160.00 --set raised_on=2027-02-06 --set evidence_count=3
manifestline --db demo.db entity create clock_pause --set reference=PAU-1 --set tariff_clock=tariff_clock-000001 --set reason=port_closure --set paused_days=3 --set starts_on=2027-02-03 --set ends_on=2027-02-06
manifestline --db demo.db entity transition demurrage_case demurrage_case-000001 accruing
manifestline --db demo.db entity transition detention_invoice detention_invoice-000001 issued
manifestline --db demo.db report run demurrage-exposure
manifestline --db demo.db report run demurrage-waivers
manifestline --db demo.db report run detention-billing
```

## 22. Equipment control

Track depot pools, gate moves and empty repositioning so a booking is
never promised a box the depot does not hold.

```bash
manifestline --db demo.db entity create depot_equipment_pool --set code=ALY-40HC --set name="Alexandria 40HC pool" --set location_code=EGALY --set equipment_type=40hc --set capacity_units=120 --set available_units=34 --set daily_storage_cents=18.00
manifestline --db demo.db entity create equipment_move --set reference=MOV-1 --set depot_equipment_pool=depot_equipment_pool-000001 --set container_number=TCLU7654321 --set move_kind=gate_out --set from_location=EGALY --set to_location=SHIPPER-YARD --set planned_on=2027-02-10 --set cost_cents=125.00
manifestline --db demo.db entity create empty_reposition --set reference=REP-1 --set equipment_type=40gp --set quantity=25 --set origin_code=DEHAM --set destination_code=EGALY --set needed_on=2027-03-01 --set estimated_cost_cents=6250.00
manifestline --db demo.db entity create equipment_hold --set reference=HLD-1 --set container_number=MSKU1234567 --set hold_kind=customs --set placed_on=2027-02-01 --set release_due_on=2027-02-10 --set storage_cents=90.00
manifestline --db demo.db entity create interchange_out --set reference=INT-1 --set depot_equipment_pool=depot_equipment_pool-000001 --set container_number=OOLU1112223 --set released_to="Haulier Co" --set condition=sound --set out_on=2027-02-10
manifestline --db demo.db entity create equipment_count --set reference=CNT-1 --set depot_equipment_pool=depot_equipment_pool-000001 --set count_on=2027-02-15 --set expected_units=120 --set counted_units=117 --set variance_units=3 --set counter_name="Depot Team A"
manifestline --db demo.db entity create maintenance_order --set reference=MNT-1 --set container_number=TCLU7654321 --set work_kind=reefer_service --set estimated_cents=800.00 --set workshop_code=WS-ALY-2 --set due_on=2027-02-20
manifestline --db demo.db entity create equipment_release --set reference=REL-1 --set depot_equipment_pool=depot_equipment_pool-000001 --set equipment_type=40hc --set quantity=2 --set pickup_code=PK-8841 --set valid_until=2027-02-20 --set deposit_cents=1000.00
manifestline --db demo.db entity transition equipment_move equipment_move-000001 dispatched
manifestline --db demo.db entity transition equipment_release equipment_release-000001 authorised
manifestline --db demo.db report run equipment-pool-position
manifestline --db demo.db report run equipment-moves
manifestline --db demo.db report run equipment-maintenance
```

## 23. Electronic bills of lading

Issue, transfer and surrender electronic bills on a platform, with the
title holder, signatures and audit trail recorded alongside.

```bash
manifestline --db demo.db entity create ebl_record --set number=EBL-9001 --set platform_code=WAVE --set issue_place=EGALY --set issued_on=2027-01-20 --set freight_cents=2400.00 --set originals_count=1
manifestline --db demo.db entity create ebl_transfer --set reference=TRF-1 --set ebl_record=ebl_record-000001 --set from_holder="Acme Exports" --set to_holder="Trade Bank" --set transfer_kind=bank_pledge --set initiated_on=2027-01-22 --set fee_cents=25.00
manifestline --db demo.db entity create ebl_surrender --set reference=SUR-1 --set ebl_record=ebl_record-000001 --set surrender_place=DEHAM --set delivery_agent="Hamburg Agent" --set requested_on=2027-02-10 --set surrender_fee_cents=40.00 --set telex_release=true
manifestline --db demo.db entity create platform_enrolment --set code=ENR-BANK-1 --set platform_code=WAVE --set party_name="Trade Bank" --set party_kind=bank --set enrolled_on=2027-01-05 --set annual_fee_cents=1200.00 --set seats_count=6
manifestline --db demo.db entity create digital_signature --set reference=SIG-1 --set ebl_record=ebl_record-000001 --set signer_name="Carrier Agent" --set signer_role=carrier_agent --set certificate_ref=CERT-77 --set signed_on=2027-01-20 --set signature_count=1
manifestline --db demo.db entity create ebl_amendment --set reference=AMD-1 --set ebl_record=ebl_record-000001 --set field_name=consignee_name --set old_value="Buyer GmbH" --set new_value="Buyer Holding GmbH" --set amendment_fee_cents=60.00 --set requested_on=2027-01-25
manifestline --db demo.db entity create title_holder --set code=HLD-BANK --set ebl_record=ebl_record-000001 --set holder_name="Trade Bank" --set holder_kind=bank --set acquired_on=2027-01-22 --set share_bp=100.00
manifestline --db demo.db entity create ebl_audit_event --set reference=AUD-1 --set ebl_record=ebl_record-000001 --set event_kind=transfer --set actor_name=ops.user --set occurred_on=2027-01-22 --set severity=low
manifestline --db demo.db entity transition ebl_record ebl_record-000001 issued
manifestline --db demo.db entity transition ebl_transfer ebl_transfer-000001 endorsed
manifestline --db demo.db report run ebl-issuance
manifestline --db demo.db report run ebl-transfers
manifestline --db demo.db report run ebl-platform
```

## 24. Customer onboarding

Run KYC, beneficial-owner, sanctions and credit checks before an
account is activated, then review it periodically.

```bash
manifestline --db demo.db entity create onboarding_case --set reference=ONB-1 --set applicant_name="Nile Trading" --set applicant_kind=shipper --set country_code=EG --set opened_on=2027-01-10 --set expected_monthly_cents=9000.00 --set risk_bp=12.00
manifestline --db demo.db entity create kyc_document --set reference=KYC-1 --set onboarding_case=onboarding_case-000001 --set doc_kind=trade_licence --set issued_on=2026-06-01 --set expires_on=2027-06-01 --set pages_count=4 --set verification_cents=15.00
manifestline --db demo.db entity create beneficial_owner --set code=BO-1 --set onboarding_case=onboarding_case-000001 --set owner_name="Majority Owner" --set nationality_code=EG --set ownership_bp=60.00 --set is_pep=false --set declared_on=2027-01-11
manifestline --db demo.db entity create credit_assessment --set reference=CRA-1 --set onboarding_case=onboarding_case-000001 --set score_bp=78.00 --set recommended_limit_cents=25000.00 --set assessed_on=2027-01-14 --set bureau_name="Example Bureau"
manifestline --db demo.db entity create onboarding_checklist_item --set reference=CHK-1 --set onboarding_case=onboarding_case-000001 --set item_kind=bank_details --set owner_name="Onboarding Desk" --set due_on=2027-02-01 --set estimated_minutes=45
manifestline --db demo.db entity create sanctions_clearance --set reference=SAN-1 --set onboarding_case=onboarding_case-000001 --set screened_name="Nile Trading" --set list_kind=ofac --set screened_on=2027-01-15 --set match_count=0 --set screening_cents=8.00
manifestline --db demo.db entity create account_activation --set code=ACT-1 --set onboarding_case=onboarding_case-000001 --set currency=USD --set credit_limit_cents=25000.00 --set activated_on=2027-01-20 --set users_count=4
manifestline --db demo.db entity create periodic_review --set reference=REV-1 --set onboarding_case=onboarding_case-000001 --set review_kind=annual --set due_on=2028-01-20
manifestline --db demo.db entity transition onboarding_case onboarding_case-000001 documents_pending
manifestline --db demo.db entity transition kyc_document kyc_document-000001 received
manifestline --db demo.db report run onboarding-pipeline
manifestline --db demo.db report run onboarding-kyc
manifestline --db demo.db report run onboarding-credit
```

## 25. Credit control

Set and review limits, chase overdue balances through a dunning ladder,
and provision or insure what may not be recovered.

```bash
manifestline --db demo.db entity create credit_limit_review --set reference=CLR-1 --set current_limit_cents=10000.00 --set proposed_limit_cents=15000.00 --set utilisation_bp=82.00 --set requested_on=2027-02-01
manifestline --db demo.db entity create dunning_letter --set reference=DUN-1 --set stage=reminder --set amount_cents=3400.00 --set sent_on=2027-02-01 --set due_on=2027-02-08
manifestline --db demo.db entity create payment_promise --set reference=PRM-1 --set promised_cents=1700.00 --set promised_on=2027-02-15 --set contact_name="Accounts Payable" --set instalments_count=2
manifestline --db demo.db entity create credit_hold --set reference=CHD-1 --set reason=overdue_balance --set held_cents=5200.00 --set placed_on=2027-02-01 --set review_on=2027-02-15
manifestline --db demo.db entity create collection_case --set reference=COL-1 --set claim_cents=8000.00 --set agency_name="Recovery Partners" --set opened_on=2027-02-01
manifestline --db demo.db entity create bad_debt_provision --set reference=BDP-1 --set provision_bp=40.00 --set amount_cents=3200.00 --set period_label=2027-Q1 --set proposed_on=2027-02-01
manifestline --db demo.db entity create credit_insurance_limit --set code=CIL-1 --set insurer_name="Example Insurer" --set insured_limit_cents=50000.00 --set premium_cents=750.00 --set cover_bp=90.00 --set valid_until=2027-12-31
manifestline --db demo.db entity create payment_behaviour --set code=PB-2027-01 --set period_label=2027-01 --set invoices_count=20 --set paid_on_time_count=11 --set average_days_late=9 --set on_time_bp=55.00
manifestline --db demo.db entity transition dunning_letter dunning_letter-000001 sent
manifestline --db demo.db entity transition credit_limit_review credit_limit_review-000001 analysed
manifestline --db demo.db report run credit-exposure
manifestline --db demo.db report run dunning-outcomes
manifestline --db demo.db report run collections-position
```

## 26. Treasury and foreign exchange

Book FX deals against currency positions, revalue at period end, and
forecast cash by currency before payment runs go out.

```bash
manifestline --db demo.db entity create fx_deal --set reference=FX-1 --set deal_kind=forward --set buy_currency=EUR --set sell_currency=USD --set buy_cents=10000.00 --set sell_cents=10800.00 --set rate_bp=108.00 --set value_on=2027-03-01 --set counterparty_name="Example Bank"
manifestline --db demo.db entity create currency_position --set code=POS-EUR --set currency=EUR --set position_cents=7500.00 --set receivable_cents=9000.00 --set payable_cents=1500.00 --set as_of_on=2027-01-31 --set hedge_bp=60.00
manifestline --db demo.db entity create fx_revaluation --set reference=REV-FX-1 --set currency_position=currency_position-000001 --set period_label=2027-01 --set gain_cents=-420.00 --set rate_movement_bp=1.80 --set valued_on=2027-01-31
manifestline --db demo.db entity create bank_account_record --set code=BANK-USD-1 --set bank_name="Example Bank" --set currency=USD --set balance_cents=42000.00 --set opened_on=2026-01-05 --set signatories_count=3
manifestline --db demo.db entity create payment_run --set reference=PAY-1 --set bank_account_record=bank_account_record-000001 --set currency=USD --set total_cents=12500.00 --set payments_count=18 --set scheduled_on=2027-02-05
manifestline --db demo.db entity create fx_rate_table --set code=FXT-2027-01-31 --set base_currency=USD --set quote_currency=EUR --set rate_bp=92.60 --set effective_on=2027-01-31 --set source_name="Example Bank" --set pairs_count=12
manifestline --db demo.db entity create hedging_contract --set reference=HDG-1 --set fx_deal=fx_deal-000001 --set currency_position=currency_position-000001 --set hedge_kind=collar --set notional_cents=7500.00 --set premium_cents=90.00 --set cover_bp=80.00 --set matures_on=2027-06-30
manifestline --db demo.db entity create treasury_cash_forecast --set reference=FCST-2027-02 --set period_label=2027-02 --set currency=USD --set inflow_cents=30000.00 --set outflow_cents=24000.00 --set opening_balance_cents=42000.00 --set forecast_on=2027-02-01 --set confidence_bp=75.00
manifestline --db demo.db entity transition fx_deal fx_deal-000001 booked
manifestline --db demo.db entity transition payment_run payment_run-000001 approved
manifestline --db demo.db report run fx-deal-book
manifestline --db demo.db report run currency-exposure
manifestline --db demo.db report run treasury-liquidity
```

## 27. Cross-record services, analytics and calculators

```bash
manifestline --db demo.db service reefer-excursion-position reefer_booking-000001
manifestline --db demo.db service audit-recovery-position audit_case-000001
manifestline --db demo.db service onboarding-readiness onboarding_case-000001
manifestline --db demo.db analytics modal-mix
manifestline --db demo.db analytics onboarding-funnel
manifestline --db demo.db calc run air-chargeable-grams --set actual_grams=140000 --set length_mm=1200 --set width_mm=1000 --set height_mm=800
manifestline --db demo.db calc run credit-exposure --set outstanding_cents=800000 --set committed_cents=300000 --set limit_cents=1000000
manifestline --db demo.db report run area-reefer
manifestline --db demo.db check run reefer-alarms-escalated --today 2027-03-15
```

## 28. Breakbulk general cargo (breakbulk)

Worked breakbulk records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create breakbulk_booking --set reference=BB-100 --set commodity="steel coils" --set pieces=48 --set weight_grams=960000000 --set load_port=EGALY --set discharge_port=DEHAM --set freight_cents=8500.00 --set load_on=2027-03-10
manifestline --db demo.db entity create stowage_plan --set breakbulk_booking=breakbulk_booking-000001 --set code=STW-3 --set hold_name="hold 2" --set planned_pieces=48 --set utilisation_bp=8200 --set prepared_on=2027-03-08
manifestline --db demo.db entity create lift_plan --set breakbulk_booking=breakbulk_booking-000001 --set code=LFT-9 --set piece_description="transformer unit" --set weight_grams=42000000 --set rigging_type=spreader --set lift_on=2027-03-10 --set cost_cents=1800.00
manifestline --db demo.db entity create breakbulk_tally --set breakbulk_booking=breakbulk_booking-000001 --set code=TLY-6 --set tally_clerk="S. Mansour" --set counted_pieces=120 --set damaged_pieces=2 --set tally_on=2027-03-12
manifestline --db demo.db entity transition breakbulk_booking breakbulk_booking-000001 confirmed
manifestline --db demo.db report run breakbulk-pipeline
manifestline --db demo.db report run breakbulk-freight-by-commodity
```

## 29. Feeder services and transhipment (feeder_services)

Worked feeder records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create feeder_service --set code=FDR-BAL --set name="Baltic Loop" --set rotation=DEHAM-PLGDN-SESTO --set frequency=weekly --set capacity_teu=850 --set start_on=2027-04-05
manifestline --db demo.db entity create feeder_voyage --set feeder_service=feeder_service-000001 --set reference=FV-114 --set vessel_name="MV Kestrel" --set voyage_number=114N --set etd_on=2027-04-06 --set eta_on=2027-04-09 --set teu_loaded=640 --set teu_discharged=512
manifestline --db demo.db entity create transhipment_connection --set feeder_voyage=feeder_voyage-000001 --set hub_port=DEHAM --set priority=guaranteed --set dwell_hours=36 --set cost_cents=420.00
manifestline --db demo.db entity create feeder_slot_allocation --set feeder_service=feeder_service-000001 --set code=SLOT-8 --set partner="Nordic Feeders" --set allocated_teu=120 --set used_teu=96 --set slot_rate_cents=185.00 --set valid_from=2027-04-01
manifestline --db demo.db entity transition feeder_service feeder_service-000001 active
manifestline --db demo.db report run feeder-pipeline
manifestline --db demo.db report run feeder-slot-revenue
```

## 30. Cross-trade and switch bills (cross_trade)

Worked cross-trade records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cross_trade_booking --set reference=XT-100 --set origin_country=CN --set destination_country=BR --set commodity="solar panels" --set freight_cents=6200.00 --set load_on=2027-05-03
manifestline --db demo.db entity create switch_bill_request --set cross_trade_booking=cross_trade_booking-000001 --set reference=SWB-7 --set original_shipper="Shenzhen Solar Ltd" --set new_shipper="Meridian Trading FZE" --set reason=resale --set fee_cents=150.00 --set requested_on=2027-05-04
manifestline --db demo.db entity create triangular_trade_leg --set cross_trade_booking=cross_trade_booking-000001 --set code=TTL-2 --set leg_role=intermediate_sale --set seller="Meridian Trading FZE" --set buyer="Sao Paulo Energia SA" --set invoice_value_cents=14500.00 --set margin_bp=640
manifestline --db demo.db entity create cross_trade_settlement --set cross_trade_booking=cross_trade_booking-000001 --set reference=XTS-19 --set settlement_currency=USD --set amount_cents=6200.00 --set due_on=2027-06-02
manifestline --db demo.db entity transition cross_trade_booking cross_trade_booking-000001 confirmed
manifestline --db demo.db report run cross-trade-pipeline
manifestline --db demo.db report run cross-trade-freight-by-origin
```

## 31. Bonded warehouse operations (bonded_operations)

Worked bonded records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create bonded_warehouse --set code=BW-HAM1 --set name="Harbour Bond Store 1" --set location="DEHAM freeport" --set capacity_pallets=4200 --set licence_ref=LIC-2027-88 --set opened_on=2027-01-15
manifestline --db demo.db entity create bonded_stock_lot --set bonded_warehouse=bonded_warehouse-000001 --set reference=BSL-100 --set commodity="whisky casks" --set quantity=480 --set duty_suspended_cents=3400.00 --set received_on=2027-02-01
manifestline --db demo.db entity create bond_guarantee_record --set bonded_warehouse=bonded_warehouse-000001 --set reference=BGR-9 --set guarantor="Harbour Bank" --set guarantee_cents=20000.00 --set expiry_on=2028-01-31
manifestline --db demo.db entity create bonded_release_order --set bonded_stock_lot=bonded_stock_lot-000001 --set reference=BRO-31 --set release_quantity=120 --set duty_paid_cents=850.00 --set release_on=2027-02-10
manifestline --db demo.db entity transition bonded_stock_lot bonded_stock_lot-000001 in_bond
manifestline --db demo.db report run bonded-pipeline
manifestline --db demo.db report run bonded-duty-by-commodity
```

## 32. Tariff classification (tariff_classification)

Classify the goods first, then record the binding ruling, broker
opinion, line assessment, relief claim and any appeal against the case.

```bash
manifestline --db demo.db entity create hs_classification_case --set reference=HSC-100 --set product_description="roasted coffee beans" --set proposed_hs_code=0901.21 --set chapter=9 --set duty_bp=5.00 --set customs_value_cents=10000.00 --set requested_on=2027-03-01
manifestline --db demo.db entity create binding_tariff_ruling --set hs_classification_case=hs_classification_case-000001 --set reference=BTR-21 --set ruling_code=EG-BTI-2027-021 --set authority="Customs Authority" --set duty_bp=5.00 --set covered_lines=4 --set fee_cents=350.00 --set valid_from=2027-04-01 --set valid_until=2030-03-31
manifestline --db demo.db entity create classification_opinion --set hs_classification_case=hs_classification_case-000001 --set reference=OPN-8 --set adviser="Broker Co" --set opinion_kind=broker --set confidence_bp=90.00 --set fee_cents=250.00 --set issued_on=2027-03-05
manifestline --db demo.db entity create tariff_line_assessment --set hs_classification_case=hs_classification_case-000001 --set reference=TLA-31 --set hs_code=0901.21 --set description="roasted coffee, not decaffeinated" --set quantity=500 --set unit_value_cents=20.00 --set duty_bp=5.00 --set assessed_duty_cents=500.00
manifestline --db demo.db entity create duty_relief_claim --set tariff_line_assessment=tariff_line_assessment-000001 --set reference=DRC-14 --set relief_kind=preference --set claimed_cents=450.00 --set approved_cents=400.00 --set claimed_on=2027-03-08
manifestline --db demo.db entity create classification_appeal --set hs_classification_case=hs_classification_case-000001 --set reference=APP-6 --set grounds=heading --set disputed_duty_cents=600.00 --set filed_on=2027-03-10 --set hearing_on=2027-05-12
manifestline --db demo.db entity create commodity_code_mapping --set code=MAP-COFFEE-01 --set internal_sku=SKU-881 --set hs_code=0901.21 --set description="roasted coffee beans 1 kg" --set duty_bp=5.00 --set review_cents=120.00 --set effective_from=2027-01-01
manifestline --db demo.db entity create tariff_schedule_update --set reference=TSU-2027-01 --set jurisdiction=EG --set schedule_kind=mfn --set lines_changed=120 --set implementation_cents=800.00 --set effective_on=2027-07-01
manifestline --db demo.db entity transition hs_classification_case hs_classification_case-000001 under_review
manifestline --db demo.db report run tariff-classification-pipeline
manifestline --db demo.db report run tariff-duty-assessed
manifestline --db demo.db report run tariff-rulings-and-schedules
```

## 33. Origin certification (origin_certification)

Apply for the certificate, evidence the preferential claim and rules
of origin, then issue, amend and audit from the same application.

```bash
manifestline --db demo.db entity create origin_certificate_application --set reference=OCA-100 --set exporter_name="Acme Exports" --set destination_country=DE --set goods_description="cotton t-shirts" --set certificate_kind=preferential --set invoice_value_cents=24000.00 --set applied_on=2027-03-01
manifestline --db demo.db entity create preferential_origin_claim --set origin_certificate_application=origin_certificate_application-000001 --set reference=POC-21 --set agreement_code=EU-EG --set origin_criterion=value_added --set local_content_bp=62.00 --set duty_saved_cents=1200.00 --set claimed_on=2027-03-03
manifestline --db demo.db entity create supplier_origin_declaration --set code=SOD-EG-441 --set supplier_name="Nile Textiles" --set product_code=FAB-COT-180 --set declaration_kind=long_term --set admin_cents=90.00 --set valid_from=2027-01-01 --set valid_until=2027-12-31
manifestline --db demo.db entity create origin_verification_visit --set origin_certificate_application=origin_certificate_application-000001 --set reference=OVV-9 --set factory_name="Nile Textiles Plant" --set inspector="S. Nasser" --set visited_on=2027-03-06 --set findings_count=2 --set travel_cents=650.00
manifestline --db demo.db entity create origin_certificate_issuance --set origin_certificate_application=origin_certificate_application-000001 --set number=COO-EG-88120 --set issuing_chamber="Alexandria Chamber" --set issued_on=2027-03-07 --set copies=3 --set fee_cents=45.00
manifestline --db demo.db entity create origin_audit_case --set reference=OAC-4 --set origin_certificate_application=origin_certificate_application-000001 --set audit_kind=customs --set exposure_cents=1800.00 --set documents_count=17 --set opened_on=2027-03-09
manifestline --db demo.db entity create rules_of_origin_assessment --set origin_certificate_application=origin_certificate_application-000001 --set reference=ROO-12 --set product_code=TSHIRT-COT-M --set ex_works_price_cents=20000.00 --set non_originating_cents=7000.00 --set value_added_bp=65.00 --set assessed_on=2027-03-02
manifestline --db demo.db entity create origin_certificate_amendment --set origin_certificate_issuance=origin_certificate_issuance-000001 --set reference=OAM-3 --set field_name=consignee_name --set old_value="Buyer GmbH" --set new_value="Buyer Holding GmbH" --set copies_reissued=3 --set amendment_fee_cents=15.00 --set requested_on=2027-03-11
manifestline --db demo.db entity transition origin_certificate_application origin_certificate_application-000001 submitted
manifestline --db demo.db report run origin-certification-pipeline
manifestline --db demo.db report run origin-preference-value
manifestline --db demo.db report run origin-verification-costs
```

## 34. Plant health (plant_health)

Apply for the phytosanitary certificate, inspect and treat the
consignment, and register the growing site and wood packaging mark.

```bash
manifestline --db demo.db entity create plant_health_certificate_application --set reference=PHC-100 --set commodity="fresh oranges" --set botanical_name="Citrus sinensis" --set origin_country=EG --set destination_country=DE --set quantity_grams=24000000 --set fee_cents=120.00 --set applied_on=2027-03-01
manifestline --db demo.db entity create phytosanitary_inspection --set plant_health_certificate_application=plant_health_certificate_application-000001 --set code=PHI-31 --set inspector="M. Haddad" --set inspected_on=2027-03-03 --set sample_count=60 --set pest_count=0 --set fee_cents=180.00
manifestline --db demo.db entity create pest_interception_record --set phytosanitary_inspection=phytosanitary_inspection-000001 --set reference=PIR-7 --set pest_name="Ceratitis capitata" --set life_stage=larva --set specimens=3 --set treatment_cents=250.00 --set intercepted_on=2027-03-03
manifestline --db demo.db entity create plant_treatment_record --set plant_health_certificate_application=plant_health_certificate_application-000001 --set reference=PTR-18 --set treatment_kind=cold --set duration_minutes=2880 --set dose_grams=0 --set cost_cents=420.00 --set treated_on=2027-03-04
manifestline --db demo.db entity create growing_site_registration --set code=GSR-EG-009 --set site_name="Delta Citrus Farm" --set country=EG --set crop=oranges --set hectares_count=85 --set audit_fee_cents=550.00 --set registered_on=2027-01-15
manifestline --db demo.db entity create plant_passport_issuance --set growing_site_registration=growing_site_registration-000001 --set number=PP-EG-5501 --set species="Citrus sinensis" --set quantity=1200 --set fee_cents=60.00 --set issued_on=2027-03-02
manifestline --db demo.db entity create wood_packaging_mark --set code=WPM-EG-118 --set producer_name="Delta Timber Co" --set treatment_kind=heat --set stamp_code=EG-118-HT --set pallets_count=500 --set licence_fee_cents=300.00 --set valid_until=2027-12-31
manifestline --db demo.db entity create plant_health_noncompliance --set plant_health_certificate_application=plant_health_certificate_application-000001 --set reference=PHN-5 --set notice_kind=pest_finding --set penalty_cents=500.00 --set corrective_days=14 --set issued_on=2027-03-06
manifestline --db demo.db entity transition plant_health_certificate_application plant_health_certificate_application-000001 submitted
manifestline --db demo.db report run plant-health-pipeline
manifestline --db demo.db report run plant-health-inspection-outcomes
manifestline --db demo.db report run plant-health-registration
```

## 35. Animal health (animal_health)

Apply for the animal health certificate, then record the veterinary
inspection, quarantine, disease tests, vaccination and movement permit.

```bash
manifestline --db demo.db entity create animal_health_certificate_application --set reference=AHC-100 --set species=cattle --set animal_count=40 --set origin_country=EG --set destination_country=SA --set fee_cents=250.00 --set applied_on=2027-03-01
manifestline --db demo.db entity create veterinary_inspection --set animal_health_certificate_application=animal_health_certificate_application-000001 --set code=VET-31 --set veterinarian="Dr. L. Farouk" --set inspected_on=2027-03-03 --set animals_examined=40 --set findings_count=0 --set fee_cents=320.00
manifestline --db demo.db entity create animal_quarantine_record --set animal_health_certificate_application=animal_health_certificate_application-000001 --set reference=AQR-9 --set facility_name="Alexandria Quarantine Station" --set admitted_on=2027-03-04 --set quarantine_days=21 --set daily_rate_cents=60.00 --set total_cents=1260.00
manifestline --db demo.db entity create disease_test_result --set animal_health_certificate_application=animal_health_certificate_application-000001 --set reference=DTR-44 --set disease=brucellosis --set sample_count=40 --set positive_count=0 --set lab_fee_cents=280.00 --set tested_on=2027-03-03
manifestline --db demo.db entity create vaccination_record --set animal_health_certificate_application=animal_health_certificate_application-000001 --set reference=VAC-17 --set vaccine_name="FMD vaccine, O strain" --set batch_code=FMD-2027-08 --set animals_vaccinated=40 --set cost_cents=160.00 --set vaccinated_on=2027-02-20 --set booster_due_on=2027-08-20
manifestline --db demo.db entity create livestock_movement_permit --set reference=LMP-2027-061 --set species=cattle --set head_count=40 --set from_place="Beheira farm" --set to_place="Alexandria port" --set permit_fee_cents=90.00 --set valid_from=2027-03-05 --set valid_until=2027-03-12
manifestline --db demo.db entity create animal_welfare_check --set animal_health_certificate_application=animal_health_certificate_application-000001 --set code=AWC-12 --set checker="R. Adel" --set checked_on=2027-03-05 --set journey_hours=9 --set rest_stops=2 --set score_bp=92.00 --set fee_cents=140.00
manifestline --db demo.db entity create disease_outbreak_notification --set reference=DON-3 --set disease=lumpy_skin --set region=Beheira --set authority="Veterinary Authority" --set affected_count=6 --set response_cents=950.00 --set notified_on=2027-03-06
manifestline --db demo.db entity transition animal_health_certificate_application animal_health_certificate_application-000001 submitted
manifestline --db demo.db report run animal-health-pipeline
manifestline --db demo.db report run animal-health-testing
manifestline --db demo.db report run animal-health-movement
```

## 36. Pharmaceutical GDP (pharma_gdp)

Worked pharmaceutical gdp records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create pharma_shipment --set reference=PH-100 --set product_name="insulin glargine" --set batch_number=B-4471 --set storage_class=chilled --set pallet_count=12 --set freight_cents=6850.00 --set dispatch_on=2027-04-01 --set expiry_on=2028-01-31
manifestline --db demo.db entity create gdp_qualification --set pharma_shipment=pharma_shipment-000001 --set code=GQ-7 --set lane="Cairo to Frankfurt" --set protocol="WHO TRS 961 annex 5" --set qualified_on=2027-03-15 --set valid_until=2028-03-14 --set fee_cents=2400.00
manifestline --db demo.db entity create temperature_mapping --set code=TM-3 --set facility="North cold store" --set sensor_count=48 --set warmest_celsius=7.8 --set coldest_celsius=2.3 --set cost_cents=1750.00 --set mapped_on=2027-03-10
manifestline --db demo.db entity create excursion_assessment --set pharma_shipment=pharma_shipment-000001 --set reference=EX-21 --set excursion_minutes=140 --set peak_celsius=11.6 --set assessor="L. Mansour" --set cargo_value_cents=42000.00 --set raised_on=2027-04-03
manifestline --db demo.db entity create batch_release --set pharma_shipment=pharma_shipment-000001 --set code=BR-9 --set batch_number=B-4471 --set quantity_units=96000 --set value_cents=42000.00 --set released_on=2027-04-05
manifestline --db demo.db entity create validation_study --set code=VS-2 --set origin=EGCAI --set destination=DEFRA --set run_count=3 --set success_bp=10000 --set cost_cents=3100.00 --set started_on=2027-02-01
manifestline --db demo.db entity create stability_budget --set pharma_shipment=pharma_shipment-000001 --set code=SB-5 --set allowed_hours=72 --set consumed_hours=19 --set remaining_bp=7361 --set opened_on=2027-04-01
manifestline --db demo.db entity create gdp_audit --set code=GA-11 --set site_name="Alexandria depot" --set auditor="S. Farouk" --set finding_count=4 --set fee_cents=1500.00 --set audited_on=2027-03-20 --set next_due_on=2028-03-20
manifestline --db demo.db entity transition pharma_shipment pharma_shipment-000001 qualified
manifestline --db demo.db report run pharma-gdp-pipeline
manifestline --db demo.db report run pharma-freight-by-storage-class
manifestline --db demo.db report run pharma-excursion-costs
```

## 37. Automotive logistics (automotive_logistics)

Worked automotive logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create vehicle_shipment --set reference=VS-200 --set manufacturer="Nile Motors" --set model_range="Sedan and SUV" --set vehicle_count=240 --set freight_cents=96000.00 --set origin_port=EGALY --set destination_port=DEHAM --set load_on=2027-05-01
manifestline --db demo.db entity create vehicle_unit --set vehicle_shipment=vehicle_shipment-000001 --set code=WVWZZZ1KZAW000001 --set make_name=Nile --set model_name="Sedan LX" --set colour="pearl white" --set weight_grams=1420000 --set value_cents=18500.00 --set received_on=2027-04-28
manifestline --db demo.db entity create vehicle_damage_report --set vehicle_unit=vehicle_unit-000001 --set reference=VD-31 --set damage_type=dent --set severity=major --set labour_minutes=240 --set repair_cents=1450.00 --set reported_on=2027-05-03
manifestline --db demo.db entity create car_carrier_voyage --set code=CCV-8 --set vessel_name="MV Carrier Star" --set capacity_vehicles=4200 --set loaded_vehicles=3980 --set freight_cents=125000.00 --set sail_on=2027-05-02
manifestline --db demo.db entity create compound_storage --set vehicle_shipment=vehicle_shipment-000001 --set code=CS-14 --set compound_name="Port compound B" --set bay_count=260 --set storage_cents=3900.00 --set stored_on=2027-04-25 --set release_on=2027-05-01
manifestline --db demo.db entity create pdi_inspection --set vehicle_unit=vehicle_unit-000001 --set code=PDI-6 --set inspector="K. Adel" --set defect_count=2 --set fee_cents=85.00 --set inspected_on=2027-04-29
manifestline --db demo.db entity create parts_shipment --set reference=PS-77 --set supplier_name="Delta Components" --set part_number=BRK-220 --set crate_count=18 --set weight_grams=640000 --set freight_cents=2100.00 --set dispatch_on=2027-05-04
manifestline --db demo.db entity create battery_transport_record --set vehicle_shipment=vehicle_shipment-000001 --set code=BTR-4 --set chemistry=lfp --set charge_bp=3000 --set pack_count=96 --set handling_cents=4800.00 --set declared_on=2027-04-30
manifestline --db demo.db entity transition vehicle_shipment vehicle_shipment-000001 loaded
manifestline --db demo.db report run automotive-pipeline
manifestline --db demo.db report run automotive-freight-by-manufacturer
manifestline --db demo.db report run automotive-damage-costs
```

## 38. Tank containers (tank_containers)

Worked tank containers records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create tank_unit --set code=TCLU-1001 --set capacity_litres=26000 --set lining=stainless --set tare_grams=3850000 --set purchase_cents=42000.00 --set built_on=2024-06-15
manifestline --db demo.db entity create tank_booking --set reference=TB-300 --set tank_unit=tank_unit-000001 --set cargo_name="caustic soda solution" --set hazard_class=8 --set freight_cents=5400.00 --set load_on=2027-06-01
manifestline --db demo.db entity create tank_cleaning_record --set tank_unit=tank_unit-000001 --set code=TC-18 --set previous_cargo="palm oil" --set wash_type=steam --set residue_ppm=12 --set cost_cents=950.00 --set cleaned_on=2027-05-28
manifestline --db demo.db entity create tank_heating_record --set tank_booking=tank_booking-000001 --set code=TH-9 --set target_celsius=60.0 --set steam_hours=14 --set heating_cents=720.00 --set started_on=2027-06-02
manifestline --db demo.db entity create tank_periodic_test --set tank_unit=tank_unit-000001 --set code=TPT-5 --set test_type=hydraulic --set pressure_bar=6 --set fee_cents=1100.00 --set tested_on=2027-05-20 --set next_due_on=2032-05-20
manifestline --db demo.db entity create tank_repair_order --set tank_unit=tank_unit-000001 --set reference=TRO-12 --set defect="valve seat corrosion" --set labour_minutes=360 --set repair_cents=2300.00 --set raised_on=2027-05-22
manifestline --db demo.db entity create tank_lease --set tank_unit=tank_unit-000001 --set reference=TL-40 --set lessee_name="Chembulk Trading" --set daily_rate_cents=18.50 --set deposit_cents=5000.00 --set start_on=2027-06-01 --set end_on=2028-05-31
manifestline --db demo.db entity create cargo_residue_disposal --set tank_cleaning_record=tank_cleaning_record-000001 --set code=CRD-3 --set waste_type=oily_water --set quantity_grams=820000 --set disposal_cents=640.00 --set disposed_on=2027-05-29
manifestline --db demo.db entity transition tank_unit tank_unit-000001 leased
manifestline --db demo.db report run tank-pipeline
manifestline --db demo.db report run tank-freight-by-cargo
manifestline --db demo.db report run tank-maintenance-costs
```

## 39. Steel products (steel_products)

Worked steel products records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create steel_shipment --set reference=ST-400 --set product_form=coil --set grade_name=S355JR --set weight_grams=2400000000 --set freight_cents=72000.00 --set load_on=2027-07-01
manifestline --db demo.db entity create steel_coil --set steel_shipment=steel_shipment-000001 --set code=COIL-8801 --set width_mm=1500 --set thickness_mm=6 --set weight_grams=18500000 --set value_cents=14200.00 --set received_on=2027-06-28
manifestline --db demo.db entity create mill_certificate --set steel_shipment=steel_shipment-000001 --set reference=MC-61 --set mill_name="Delta Steelworks" --set heat_number=H-99213 --set tensile_mpa=510 --set handling_cents=120.00 --set issued_on=2027-06-27
manifestline --db demo.db entity create steel_bundle --set steel_shipment=steel_shipment-000001 --set code=BND-22 --set piece_count=48 --set length_mm=12000 --set weight_grams=9600000 --set packing_cents=850.00
manifestline --db demo.db entity create rust_damage_claim --set steel_shipment=steel_shipment-000001 --set reference=RDC-7 --set affected_coils=5 --set corrosion_bp=1800 --set claim_cents=6400.00 --set reported_on=2027-07-06
manifestline --db demo.db entity create steel_storage_lot --set steel_shipment=steel_shipment-000001 --set code=SSL-15 --set warehouse_name="Harbour shed 4" --set bay_count=30 --set storage_cents=2750.00 --set stored_on=2027-06-29
manifestline --db demo.db entity create steel_quality_test --set steel_coil=steel_coil-000001 --set code=SQT-10 --set test_type=ultrasonic --set sample_count=12 --set fee_cents=460.00 --set tested_on=2027-06-30
manifestline --db demo.db entity create steel_cutting_order --set steel_coil=steel_coil-000001 --set reference=SCO-33 --set target_width_mm=750 --set pieces_produced=2 --set scrap_grams=180000 --set cutting_cents=390.00 --set requested_on=2027-07-02
manifestline --db demo.db entity transition steel_shipment steel_shipment-000001 loaded
manifestline --db demo.db report run steel-pipeline
manifestline --db demo.db report run steel-freight-by-product-form
manifestline --db demo.db report run steel-claim-costs
```

## 40. Timber and forest products (timber_forest)

Worked timber and forest products records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create timber_shipment --set reference=TS-100 --set species=pine --set origin_forest="Karelia concession 4" --set log_count=840 --set freight_cents=4200.00 --set load_on=2027-03-01
manifestline --db demo.db entity create harvest_permit --set timber_shipment=timber_shipment-000001 --set reference=HP-21 --set issuing_authority="Regional Forestry Office" --set concession_code=KAR-04 --set concession_area_hectares=240 --set valid_from=2027-01-01 --set valid_until=2027-12-31 --set fee_cents=150.00
manifestline --db demo.db entity create log_scaling_record --set timber_shipment=timber_shipment-000001 --set code=LS-7 --set scaler="J. Novak" --set log_count=840 --set gross_volume_centi=61250 --set defect_bp=450 --set scaling_cents=280.00 --set scaled_on=2027-02-20
manifestline --db demo.db entity create forest_health_certificate --set timber_shipment=timber_shipment-000001 --set reference=FHC-3 --set treatment=heat --set inspector="A. Lindqvist" --set issued_on=2027-02-22 --set expires_on=2027-05-22 --set fee_cents=95.00
manifestline --db demo.db entity create chain_of_custody_record --set timber_shipment=timber_shipment-000001 --set reference=COC-9 --set scheme=fsc --set custodian="North Timber Oy" --set transfer_on=2027-02-24 --set audit_cents=320.00
manifestline --db demo.db entity create kiln_drying_batch --set timber_shipment=timber_shipment-000001 --set code=KD-12 --set target_moisture_bp=1200 --set starting_moisture_bp=3800 --set duration_hours=96 --set drying_cents=540.00 --set started_on=2027-02-10
manifestline --db demo.db entity create timber_grading_report --set timber_shipment=timber_shipment-000001 --set code=TG-5 --set grade=a --set grader="P. Saarinen" --set board_count=3200 --set rejected_count=47 --set fee_cents=90.00 --set graded_on=2027-02-18
manifestline --db demo.db entity create log_yard_receipt --set timber_shipment=timber_shipment-000001 --set reference=LYR-31 --set yard_name="Portside Log Yard" --set received_log_count=838 --set moisture_bp=2100 --set received_on=2027-02-27 --set storage_cents=175.00
manifestline --db demo.db entity transition timber_shipment timber_shipment-000001 confirmed
manifestline --db demo.db report run timber-forest-pipeline
manifestline --db demo.db report run timber-freight-by-species
manifestline --db demo.db report run timber-compliance-costs
```

## 41. Fresh produce (fresh_produce)

Worked fresh produce records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create produce_shipment --set reference=PS-100 --set commodity=mango --set variety=Keitt --set harvest_on=2027-03-01 --set freight_cents=3800.00 --set load_on=2027-03-03
manifestline --db demo.db entity create produce_harvest_lot --set produce_shipment=produce_shipment-000001 --set code=PHL-7 --set grower_name="Nile Valley Farms" --set field_code=NV-14 --set harvested_on=2027-03-01 --set crate_count=1200 --set net_grams=6000000
manifestline --db demo.db entity create packhouse_grading_record --set produce_shipment=produce_shipment-000001 --set code=PGR-4 --set grader="S. Otieno" --set grade=premium --set sampled_count=400 --set rejected_count=18 --set fee_cents=110.00 --set graded_on=2027-03-02
manifestline --db demo.db entity create produce_precooling_record --set produce_shipment=produce_shipment-000001 --set code=PPC-2 --set target_celsius=12.0 --set started_on=2027-03-02 --set duration_minutes=240 --set energy_kwh=130 --set cost_cents=195.00
manifestline --db demo.db entity create shelf_life_assessment --set produce_shipment=produce_shipment-000001 --set reference=SLA-6 --set assessor="R. Costa" --set remaining_days=21 --set ripeness_bp=4200 --set assessed_on=2027-03-02 --set assessment_cents=85.00
manifestline --db demo.db entity create produce_quality_claim --set produce_shipment=produce_shipment-000001 --set reference=PQC-3 --set defect=bruising --set affected_crates=12 --set claim_cents=750.00 --set detected_on=2027-03-10
manifestline --db demo.db entity create ethylene_control_record --set produce_shipment=produce_shipment-000001 --set code=ECR-8 --set method=scrubber --set ethylene_ppm_tenths=35 --set replaced_on=2027-03-03 --set cost_cents=62.00
manifestline --db demo.db entity create produce_dispatch_note --set produce_shipment=produce_shipment-000001 --set reference=PDN-19 --set vehicle_plate=TRK-4821 --set dispatched_on=2027-03-03 --set crate_count=1180 --set seal_number=SEAL-9917 --set dispatch_cents=460.00
manifestline --db demo.db entity transition produce_shipment produce_shipment-000001 confirmed
manifestline --db demo.db report run fresh-produce-pipeline
manifestline --db demo.db report run fresh-produce-freight-by-commodity
manifestline --db demo.db report run fresh-produce-quality-costs
```

## 42. Exhibition freight (exhibition_freight)

Worked exhibition freight records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create exhibition_shipment --set reference=EXS-100 --set exhibitor_name="Atlas Machinery" --set fair_name="Hannover Messe" --set venue_city=Hanover --set freight_cents=6400.00 --set load_on=2027-04-10
manifestline --db demo.db entity create exhibition_stand_plan --set exhibition_shipment=exhibition_shipment-000001 --set code=ESP-4 --set hall_name="Hall 9" --set stand_number=B-214 --set floor_area_centi=4800 --set build_on=2027-04-14 --set dismantle_on=2027-04-24 --set plan_cents=880.00
manifestline --db demo.db entity create exhibit_crate_record --set exhibition_shipment=exhibition_shipment-000001 --set code=ECR-11 --set crate_label=ATLAS-01 --set contents_summary="demo press unit" --set gross_grams=1250000 --set length_mm=2400 --set width_mm=1200 --set value_cents=85000.00
manifestline --db demo.db entity create exhibition_customs_entry --set exhibition_shipment=exhibition_shipment-000001 --set reference=ECE-7 --set entry_kind=ata_carnet --set broker_name="Fair Customs GmbH" --set lodged_on=2027-04-08 --set duty_cents=0.00 --set reexport_due_on=2027-10-08
manifestline --db demo.db entity create venue_delivery_slot --set exhibition_shipment=exhibition_shipment-000001 --set code=VDS-22 --set venue_name=Messegelande --set slot_on=2027-04-14 --set slot_start="08:30" --set dock_number=D-6 --set slot_fee_cents=140.00
manifestline --db demo.db entity create exhibit_condition_report --set exhibition_shipment=exhibition_shipment-000001 --set exhibit_crate_record=exhibit_crate_record-000001 --set code=ECND-3 --set inspector="K. Weber" --set condition=scuffed --set photo_count=14 --set reported_on=2027-04-16 --set fee_cents=75.00
manifestline --db demo.db entity create exhibition_insurance_cover --set exhibition_shipment=exhibition_shipment-000001 --set reference=EIC-5 --set insurer_name="Meridian Marine" --set insured_value_cents=85000.00 --set premium_cents=1275.00 --set cover_from=2027-04-10 --set cover_until=2027-05-10
manifestline --db demo.db entity create stand_installation_order --set exhibition_shipment=exhibition_shipment-000001 --set reference=SIO-16 --set contractor_name="Standbau Nord" --set install_on=2027-04-14 --set crew_count=6 --set installation_cents=2100.00
manifestline --db demo.db entity transition exhibition_shipment exhibition_shipment-000001 confirmed
manifestline --db demo.db report run exhibition-freight-pipeline
manifestline --db demo.db report run exhibition-freight-by-fair
manifestline --db demo.db report run exhibition-cover-costs
```

## 43. Humanitarian relief (humanitarian_relief)

Worked humanitarian relief records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create relief_shipment --set reference=RS-100 --set aid_programme="winter shelter kits" --set destination_country=SD --set freight_cents=2900.00 --set load_on=2027-05-01
manifestline --db demo.db entity create relief_supply_lot --set relief_shipment=relief_shipment-000001 --set code=RSL-7 --set commodity="shelter kits" --set donor_name="Nordic Aid Fund" --set unit_count=2000 --set net_grams=18000000 --set expiry_on=2028-05-01 --set value_cents=9600.00
manifestline --db demo.db entity create relief_distribution_record --set relief_shipment=relief_shipment-000001 --set reference=RDR-4 --set distribution_site="Port Sudan depot" --set beneficiary_count=1500 --set distributed_on=2027-05-20 --set distribution_cents=680.00
manifestline --db demo.db entity create donor_reporting_record --set relief_shipment=relief_shipment-000001 --set reference=DRR-2 --set donor_name="Nordic Aid Fund" --set report_kind=interim --set due_on=2027-06-15 --set submitted_on=2027-06-10 --set preparation_cents=120.00
manifestline --db demo.db entity create relief_warehouse_receipt --set relief_shipment=relief_shipment-000001 --set relief_supply_lot=relief_supply_lot-000001 --set code=RWR-9 --set warehouse_name="Port Sudan Central Warehouse" --set received_units=1980 --set received_on=2027-05-18 --set storage_cents=240.00
manifestline --db demo.db entity create cold_box_assignment --set relief_shipment=relief_shipment-000001 --set code=CBA-13 --set box_serial=CB-4471 --set coolant_packs=24 --set assigned_on=2027-05-02 --set hire_cents=310.00 --set return_due_on=2027-06-02
manifestline --db demo.db entity create relief_needs_assessment --set relief_shipment=relief_shipment-000001 --set reference=RNA-5 --set assessment_area="Red Sea State" --set household_count=3200 --set priority=critical --set assessed_on=2027-04-20 --set assessment_cents=450.00
manifestline --db demo.db entity create relief_convoy_escort --set relief_shipment=relief_shipment-000001 --set reference=RCE-6 --set escort_provider="Safe Passage Logistics" --set vehicle_count=4 --set departure_on=2027-05-19 --set escort_cents=920.00
manifestline --db demo.db entity transition relief_shipment relief_shipment-000001 confirmed
manifestline --db demo.db report run humanitarian-relief-pipeline
manifestline --db demo.db report run humanitarian-relief-freight-by-programme
manifestline --db demo.db report run humanitarian-relief-distribution-costs
```

## 44. Energy projects (energy_projects)

Worked energy project records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create energy_project_cargo --set reference=EP-100 --set sector=wind --set site_name="Ras Ghareb wind farm" --set component_count=42 --set freight_cents=184500.00 --set dispatch_on=2027-05-03 --set install_on=2027-08-19
manifestline --db demo.db entity create wind_turbine_lift --set energy_project_cargo=energy_project_cargo-000001 --set code=WTL-7 --set turbine_model="V162-6.2 MW turbine" --set blade_length_mm=81000 --set nacelle_grams=68500000 --set crane_capacity_tonnes=800 --set lift_cents=96500.00 --set lift_on=2027-06-11
manifestline --db demo.db entity create solar_module_consignment --set energy_project_cargo=energy_project_cargo-000001 --set code=SMC-21 --set panel_count=18432 --set module_wattage=670 --set pallet_count=384 --set breakage_bp=35 --set freight_cents=76200.00 --set eta_on=2027-05-28
manifestline --db demo.db entity create transformer_move --set energy_project_cargo=energy_project_cargo-000001 --set reference=TRM-4 --set voltage_kv=220 --set weight_grams=148000000 --set escort_required=true --set haulage_cents=124000.00 --set move_on=2027-07-02
manifestline --db demo.db entity create cable_drum_delivery --set energy_project_cargo=energy_project_cargo-000001 --set code=CDD-18 --set drum_count=26 --set cable_metres=52000 --set drum_diameter_mm=3400 --set freight_cents=29800.00 --set deliver_on=2027-06-24
manifestline --db demo.db entity create offshore_module_loadout --set energy_project_cargo=energy_project_cargo-000001 --set reference=OML-2 --set module_name="topsides process module" --set deck_area_sqm=1450 --set ballast_tonnes=3200 --set loadout_cents=215000.00 --set window_on=2027-09-06
manifestline --db demo.db entity create battery_storage_delivery --set energy_project_cargo=energy_project_cargo-000001 --set code=BSD-9 --set rack_count=96 --set capacity_mwh=192 --set charge_bp=3000 --set hazmat_class="UN3480 class 9" --set freight_cents=88400.00 --set eta_on=2027-07-21
manifestline --db demo.db entity create energy_site_delivery_slot --set energy_project_cargo=energy_project_cargo-000001 --set code=ESD-31 --set gate_name="Gate C laydown" --set vehicle_count=14 --set escort_fee_cents=4200.00 --set slot_on=2027-06-11 --set induction_complete=true
manifestline --db demo.db entity transition energy_project_cargo energy_project_cargo-000001 booked
manifestline --db demo.db report run energy-project-pipeline
manifestline --db demo.db report run energy-freight-by-sector
manifestline --db demo.db report run energy-lift-and-loadout-costs
```

## 45. Mining logistics (mining_logistics)

Worked mining logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create mining_freight_programme --set code=MFP-1 --set mine_name="Eastern Desert gold mine" --set commodity=gold --set annual_tonnes=420000 --set contract_cents=3850000.00 --set starts_on=2027-01-15 --set ends_on=2029-12-31
manifestline --db demo.db entity create ore_export_shipment --set mining_freight_programme=mining_freight_programme-000001 --set reference=ORE-100 --set load_port=Safaga --set discharge_port=Rotterdam --set tonnes=55000 --set moisture_bp=840 --set freight_cents=1980000.00 --set load_on=2027-04-12
manifestline --db demo.db entity create concentrate_lot --set mining_freight_programme=mining_freight_programme-000001 --set code=CL-44 --set grade_bp=2850 --set moisture_bp=900 --set weight_grams=24000000000 --set value_cents=2640000.00 --set sampled_on=2027-04-02
manifestline --db demo.db entity create mining_equipment_delivery --set mining_freight_programme=mining_freight_programme-000001 --set code=MED-12 --set equipment_name="large wheel loader" --set unit_count=3 --set weight_grams=580000000 --set freight_cents=146000.00 --set eta_on=2027-05-19
manifestline --db demo.db entity create reagent_supply_delivery --set mining_freight_programme=mining_freight_programme-000001 --set code=RSD-8 --set reagent_name="sodium cyanide briquettes" --set drum_count=720 --set hazmat_class="UN1689 class 6.1" --set freight_cents=63500.00 --set deliver_on=2027-04-25
manifestline --db demo.db entity create mine_fuel_delivery --set mining_freight_programme=mining_freight_programme-000001 --set reference=MFD-63 --set fuel_type=diesel --set litres=180000 --set tanker_count=6 --set cost_cents=162000.00 --set deliver_on=2027-04-08
manifestline --db demo.db entity create assay_sample_consignment --set mining_freight_programme=mining_freight_programme-000001 --set code=ASC-27 --set sample_count=480 --set lab_name="Alexandria assay laboratory" --set weight_grams=960000 --set courier_cents=2850.00 --set dispatched_on=2027-04-05
manifestline --db demo.db entity create camp_supply_delivery --set mining_freight_programme=mining_freight_programme-000001 --set code=CSD-15 --set ration_days=30 --set headcount=850 --set pallet_count=64 --set freight_cents=49700.00 --set deliver_on=2027-04-18
manifestline --db demo.db entity transition mining_freight_programme mining_freight_programme-000001 active
manifestline --db demo.db report run mining-logistics-pipeline
manifestline --db demo.db report run mining-freight-by-commodity
manifestline --db demo.db report run mining-cargo-values
```

## 46. Construction logistics (construction_logistics)

Worked construction logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create construction_logistics_plan --set code=CLP-1 --set site_name="New Administrative Capital tower" --set project_type=tower --set budget_cents=920000.00 --set starts_on=2027-02-01 --set ends_on=2028-11-30
manifestline --db demo.db entity create tower_crane_delivery --set construction_logistics_plan=construction_logistics_plan-000001 --set code=TCD-6 --set crane_model="flat-top tower crane 280" --set jib_length_mm=75000 --set section_count=38 --set haulage_cents=118000.00 --set deliver_on=2027-03-16
manifestline --db demo.db entity create precast_panel_delivery --set construction_logistics_plan=construction_logistics_plan-000001 --set code=PPD-22 --set panel_count=146 --set heaviest_panel_grams=8400000 --set freight_cents=96400.00 --set deliver_on=2027-04-09
manifestline --db demo.db entity create structural_steel_delivery --set construction_logistics_plan=construction_logistics_plan-000001 --set reference=SSD-37 --set tonnes=2850 --set member_count=4120 --set coating=fireproofed --set freight_cents=173500.00 --set eta_on=2027-04-27
manifestline --db demo.db entity create ready_mix_delivery --set construction_logistics_plan=construction_logistics_plan-000001 --set code=RMD-91 --set volume_cbm=640 --set truck_count=80 --set slump_mm=120 --set concrete_cents=51200.00 --set pour_on=2027-03-22
manifestline --db demo.db entity create scaffold_equipment_delivery --set construction_logistics_plan=construction_logistics_plan-000001 --set code=SED-14 --set frame_count=2400 --set board_count=6800 --set hire_cents=38700.00 --set deliver_on=2027-03-08 --set inspected=true
manifestline --db demo.db entity create site_material_calloff --set construction_logistics_plan=construction_logistics_plan-000001 --set reference=CMO-58 --set material_name="reinforcement bar 16mm" --set tonnes=420 --set order_cents=289000.00 --set needed_on=2027-03-29
manifestline --db demo.db entity create construction_waste_collection --set construction_logistics_plan=construction_logistics_plan-000001 --set code=CWC-33 --set skip_count=24 --set waste_type=mixed --set tonnes=360 --set disposal_cents=21400.00 --set collect_on=2027-03-25
manifestline --db demo.db entity transition construction_logistics_plan construction_logistics_plan-000001 active
manifestline --db demo.db report run construction-logistics-pipeline
manifestline --db demo.db report run construction-budget-by-project-type
manifestline --db demo.db report run construction-delivery-costs
```

## 47. Cross-border parcels (cross_border_parcels)

Worked cross-border parcel records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cross_border_parcel --set reference=CBP-100 --set origin_country=EG --set destination_country=DE --set service=express --set weight_grams=2400 --set postage_cents=68.50 --set posted_on=2027-04-01
manifestline --db demo.db entity create parcel_customs_declaration --set cross_border_parcel=cross_border_parcel-000001 --set code=PCD-7 --set contents="cotton garments" --set hs_code=6109.10 --set declared_value_cents=420.00 --set duty_bp=1200 --set declared_on=2027-04-03
manifestline --db demo.db entity create parcel_duty_payment --set parcel_customs_declaration=parcel_customs_declaration-000001 --set reference=PDP-3 --set payer=recipient --set amount_cents=50.40 --set paid_on=2027-04-06
manifestline --db demo.db entity create parcel_hub_sort --set cross_border_parcel=cross_border_parcel-000001 --set code=PHS-19 --set hub_name="Cairo gateway hub" --set sort_lane=DE-FRA-04 --set handling_cents=3.40 --set sorted_on=2027-04-02 --set scanned=true
manifestline --db demo.db entity create parcel_last_mile_attempt --set cross_border_parcel=cross_border_parcel-000001 --set code=PLM-52 --set attempt_count=1 --set courier_name="D. Khalil" --set outcome=pending --set fee_cents=8.90 --set attempted_on=2027-04-08
manifestline --db demo.db entity create parcel_return_shipment --set cross_border_parcel=cross_border_parcel-000001 --set reference=PRS-11 --set reason=undeliverable --set weight_grams=2350 --set return_freight_cents=59.25 --set returned_on=2027-04-20
manifestline --db demo.db entity create parcel_locker_drop --set cross_border_parcel=cross_border_parcel-000001 --set code=PLD-28 --set locker_bank="Nasr City locker bank 4" --set compartment_size=medium --set fee_cents=4.50 --set expires_on=2027-04-12 --set pin_issued=true
manifestline --db demo.db entity create parcel_linehaul_manifest --set code=PLH-5 --set origin_hub="Cairo gateway" --set destination_hub="Frankfurt gateway" --set parcel_count=3840 --set total_grams=9216000 --set linehaul_cents=18400.00 --set departs_on=2027-04-02
manifestline --db demo.db entity transition cross_border_parcel cross_border_parcel-000001 exported
manifestline --db demo.db report run cross-border-parcel-pipeline
manifestline --db demo.db report run parcel-postage-by-service
manifestline --db demo.db report run parcel-duty-and-returns
```

## 48. Household Goods (household_goods)

Worked household goods records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create household_move --set reference=HH-100 --set origin_city=Cairo --set destination_city=Munich --set service_level=door_to_door --set carton_count=84 --set freight_cents=12400.00 --set survey_on=2027-04-02 --set move_on=2027-04-20
manifestline --db demo.db entity create household_survey --set household_move=household_move-000001 --set code=HS-7 --set surveyor="M. Adel" --set room_count=6 --set estimated_cartons=84 --set estimated_weight_grams=2100000 --set fee_cents=450.00 --set surveyed_on=2027-04-02
manifestline --db demo.db entity create household_inventory_item --set household_move=household_move-000001 --set code=HI-31 --set description="oak dining table" --set room=living --set quantity=1 --set declared_value_cents=1800.00
manifestline --db demo.db entity create household_packing_job --set household_move=household_move-000001 --set code=HP-4 --set crew_lead="S. Nasser" --set crew_size=5 --set carton_count=84 --set material_cost_cents=960.00 --set packed_on=2027-04-18
manifestline --db demo.db entity create household_storage_booking --set household_move=household_move-000001 --set code=HB-9 --set warehouse="Nasr City store" --set storage_months=3 --set monthly_rate_cents=450.00 --set stored_on=2027-04-21 --set release_on=2027-07-21
manifestline --db demo.db entity create household_delivery_appointment --set household_move=household_move-000001 --set code=HD-12 --set delivery_address="14 Lindenstrasse, Munich" --set crew_size=4 --set fee_cents=2100.00 --set appointment_on=2027-05-06
manifestline --db demo.db entity create household_customs_declaration --set household_move=household_move-000001 --set code=HC-3 --set origin_country=EG --set destination_country=DE --set used_goods_bp=9200 --set duty_cents=0.00 --set submitted_on=2027-04-22
manifestline --db demo.db entity create household_insurance_valuation --set household_move=household_move-000001 --set code=HV-5 --set total_value_cents=85000.00 --set premium_bp=250 --set premium_cents=2125.00 --set valued_on=2027-04-10
manifestline --db demo.db entity transition household_move household_move-000001 surveyed
manifestline --db demo.db report run household-goods-pipeline
manifestline --db demo.db report run household-freight-by-service
manifestline --db demo.db report run household-storage-and-value
```

## 49. Fine Art (fine_art)

Worked fine art records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create fine_art_shipment --set reference=FA-100 --set lender="Cairo Museum" --set borrower="Berlin Gallery" --set piece_count=2 --set freight_cents=8900.00 --set dispatch_on=2027-05-03
manifestline --db demo.db entity create fine_art_piece --set fine_art_shipment=fine_art_shipment-000001 --set code=FP-21 --set title="Nile at Dusk" --set artist="A. Ragheb" --set medium=oil --set insured_value_cents=500000.00 --set width_mm=1200 --set height_mm=900
manifestline --db demo.db entity create fine_art_condition_check --set fine_art_piece=fine_art_piece-000001 --set code=FC-8 --set examiner="Dr. L. Weiss" --set finding_count=2 --set fee_cents=1200.00 --set examined_on=2027-04-28
manifestline --db demo.db entity create fine_art_crate --set fine_art_piece=fine_art_piece-000001 --set code=FK-6 --set crate_material=timber --set internal_width_mm=1400 --set internal_height_mm=1100 --set build_cost_cents=1800.00 --set built_on=2027-04-30
manifestline --db demo.db entity create fine_art_courier_assignment --set fine_art_shipment=fine_art_shipment-000001 --set code=FU-2 --set courier_name="K. Brandt" --set travel_cost_cents=640.00 --set fee_cents=1500.00 --set departs_on=2027-05-03
manifestline --db demo.db entity create fine_art_insurance_valuation --set fine_art_shipment=fine_art_shipment-000001 --set code=FV-4 --set total_value_cents=700000.00 --set premium_bp=180 --set premium_cents=12600.00 --set valued_on=2027-04-25 --set valid_until=2027-10-25
manifestline --db demo.db entity create fine_art_loan_agreement --set fine_art_shipment=fine_art_shipment-000001 --set code=FL-9 --set lender="Cairo Museum" --set borrower="Berlin Gallery" --set loan_fee_cents=7500.00 --set starts_on=2027-05-10 --set ends_on=2027-09-10
manifestline --db demo.db entity create fine_art_installation_job --set fine_art_piece=fine_art_piece-000001 --set code=FI-3 --set venue="Berlin Gallery hall 2" --set crew_size=4 --set install_fee_cents=2300.00 --set installed_on=2027-05-12
manifestline --db demo.db entity transition fine_art_shipment fine_art_shipment-000001 condition_checked
manifestline --db demo.db report run fine-art-pipeline
manifestline --db demo.db report run fine-art-value-by-medium
manifestline --db demo.db report run fine-art-crate-and-loan
```

## 50. Valuables (valuables)

Worked valuables records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create valuable_shipment --set reference=VS-100 --set origin_vault="Cairo vault 1" --set destination_vault="Zurich vault 4" --set commodity=bullion --set parcel_count=6 --set freight_cents=9500.00 --set dispatch_on=2027-05-04
manifestline --db demo.db entity create valuable_parcel --set valuable_shipment=valuable_shipment-000001 --set code=VP-41 --set contents="gold bars" --set weight_grams=12500 --set declared_value_cents=250000.00 --set seal_number=SL-8841
manifestline --db demo.db entity create vault_deposit_record --set valuable_shipment=valuable_shipment-000001 --set code=VD-7 --set vault_name="Zurich vault 4" --set shelf_code=B-17 --set deposit_value_cents=250000.00 --set received_on=2027-05-06
manifestline --db demo.db entity create armored_vehicle_run --set valuable_shipment=valuable_shipment-000001 --set code=VR-5 --set vehicle_plate=ZH-4417 --set crew_size=3 --set route_name="airport to vault" --set run_cost_cents=3200.00 --set run_on=2027-05-06
manifestline --db demo.db entity create valuable_escort_assignment --set valuable_shipment=valuable_shipment-000001 --set code=VE-2 --set escort_name="R. Keller" --set fee_cents=2800.00 --set travel_cost_cents=920.00 --set starts_on=2027-05-04
manifestline --db demo.db entity create bullion_bar_record --set valuable_parcel=valuable_parcel-000001 --set code=BB-1001 --set metal=gold --set fineness_bp=9999 --set weight_grams=12500 --set value_cents=250000.00 --set assayed_on=2027-05-01
manifestline --db demo.db entity create valuable_seal_check --set valuable_parcel=valuable_parcel-000001 --set code=VK-9 --set checker="T. Frei" --set seal_number=SL-8841 --set fee_cents=350.00 --set checked_on=2027-05-06
manifestline --db demo.db entity create valuable_insurance_cover --set valuable_shipment=valuable_shipment-000001 --set code=VC-6 --set insured_value_cents=250000.00 --set premium_bp=95 --set premium_cents=2375.00 --set starts_on=2027-05-04 --set ends_on=2027-06-04
manifestline --db demo.db entity transition valuable_shipment valuable_shipment-000001 sealed
manifestline --db demo.db report run valuables-pipeline
manifestline --db demo.db report run valuables-freight-by-commodity
manifestline --db demo.db report run valuables-parcel-and-vault
```

## 51. Dry Bulk (dry_bulk)

Worked dry bulk records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create dry_bulk_voyage --set reference=DB-100 --set vessel_name="MV Nile Star" --set load_port=EGDAM --set discharge_port=ROCND --set cargo_type=grain --set freight_cents=32000.00 --set laycan_on=2027-05-08
manifestline --db demo.db entity create dry_bulk_cargo_lot --set dry_bulk_voyage=dry_bulk_voyage-000001 --set code=DL-31 --set commodity="milling wheat" --set quantity_grams=45000000000 --set moisture_bp=1250 --set value_cents=180000.00
manifestline --db demo.db entity create dry_bulk_hold_inspection --set dry_bulk_voyage=dry_bulk_voyage-000001 --set code=DH-4 --set hold_number=3 --set inspector="Capt. R. Aziz" --set finding_count=1 --set fee_cents=850.00 --set inspected_on=2027-05-07
manifestline --db demo.db entity create dry_bulk_loading_record --set dry_bulk_cargo_lot=dry_bulk_cargo_lot-000001 --set code=DO-8 --set loader_name="Damietta Grain Terminal" --set berth=B-4 --set loaded_grams=44800000000 --set cost_cents=4100.00 --set loaded_on=2027-05-10
manifestline --db demo.db entity create dry_bulk_discharge_record --set dry_bulk_cargo_lot=dry_bulk_cargo_lot-000001 --set code=DD-6 --set receiver="Constanta Silos" --set discharged_grams=44800000000 --set shortage_bp=44 --set cost_cents=2600.00 --set discharged_on=2027-05-18
manifestline --db demo.db entity create dry_bulk_draft_reading --set dry_bulk_voyage=dry_bulk_voyage-000001 --set code=DR-2 --set draft_forward_mm=9200 --set draft_aft_mm=9600 --set displacement_grams=52000000000 --set surveyor="Capt. R. Aziz" --set read_on=2027-05-10
manifestline --db demo.db entity create dry_bulk_stockpile --set dry_bulk_cargo_lot=dry_bulk_cargo_lot-000001 --set code=DS-11 --set yard_name="Damietta yard 2" --set pile_grams=45000000000 --set stored_on=2027-05-05
manifestline --db demo.db entity create dry_bulk_sample_analysis --set dry_bulk_cargo_lot=dry_bulk_cargo_lot-000001 --set code=DA-9 --set laboratory="Alexandria Grain Lab" --set moisture_bp=1250 --set protein_bp=1180 --set fee_cents=620.00 --set sampled_on=2027-05-06
manifestline --db demo.db entity transition dry_bulk_voyage dry_bulk_voyage-000001 loading
manifestline --db demo.db report run dry-bulk-pipeline
manifestline --db demo.db report run dry-bulk-freight-by-cargo
manifestline --db demo.db report run dry-bulk-discharge-and-lots
```

## 52. Gas Cargo (gas_cargo)

Worked gas cargo records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create gas_cargo_shipment --set reference=GAS-100 --set gas_name="liquefied petroleum gas" --set cargo_form=lpg --set cylinder_count=240 --set freight_cents=9200.00 --set load_on=2027-05-01 --set discharge_on=2027-05-09
manifestline --db demo.db entity create gas_cylinder_batch --set gas_cargo_shipment=gas_cargo_shipment-000001 --set code=GCB-7 --set cylinder_count=240 --set test_pressure_bar=250 --set fill_bp=9200 --set value_cents=36000.00 --set filled_on=2027-04-28
manifestline --db demo.db entity create gas_purity_assay --set gas_cargo_shipment=gas_cargo_shipment-000001 --set code=GPA-3 --set methane_bp=9650 --set moisture_ppm=42 --set lab_name="Portside Gas Lab" --set fee_cents=850.00 --set sampled_on=2027-04-29
manifestline --db demo.db entity create boil_off_record --set gas_cargo_shipment=gas_cargo_shipment-000001 --set code=BOR-5 --set loss_grams=1250000 --set loss_bp=180 --set cargo_value_cents=54000.00 --set recorded_on=2027-05-10
manifestline --db demo.db entity create gas_terminal_slot --set code=GTS-9 --set terminal_name="Alexandria gas terminal" --set berth="Berth 4" --set window_hours=18 --set fee_cents=2750.00 --set slot_on=2027-05-01
manifestline --db demo.db entity create cryogenic_tank_inspection --set code=CTI-2 --set tank_serial=CRYO-881 --set insulation_mm=120 --set vacuum_bp=9800 --set fee_cents=1400.00 --set inspected_on=2027-04-15 --set next_due_on=2029-04-15
manifestline --db demo.db entity create gas_odorisation_record --set gas_cargo_shipment=gas_cargo_shipment-000001 --set code=GOR-4 --set odorant_name="ethyl mercaptan" --set dose_grams=8500 --set cost_cents=460.00 --set dosed_on=2027-04-30
manifestline --db demo.db entity create gas_supply_nomination --set code=GSN-6 --set nominated_grams=50000000 --set tolerance_bp=500 --set contract_value_cents=72000.00 --set delivery_on=2027-05-20
manifestline --db demo.db entity transition gas_cargo_shipment gas_cargo_shipment-000001 loaded
manifestline --db demo.db report run gas-cargo-pipeline
manifestline --db demo.db report run gas-freight-by-cargo-form
manifestline --db demo.db report run gas-boil-off-costs
```

## 53. Chemical Logistics (chemical_logistics)

Worked chemical logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create chemical_shipment --set reference=CHM-200 --set product_name="sodium hydroxide flakes" --set hazard_division=corrosive --set drum_count=96 --set freight_cents=6400.00 --set dispatch_on=2027-06-01 --set arrival_on=2027-06-08
manifestline --db demo.db entity create safety_data_sheet_review --set chemical_shipment=chemical_shipment-000001 --set code=SDS-11 --set revision="Rev 6.2" --set language=English --set reviewer="M. Adel" --set fee_cents=320.00 --set reviewed_on=2027-05-25
manifestline --db demo.db entity create chemical_compatibility_check --set chemical_shipment=chemical_shipment-000001 --set code=CCC-4 --set neighbour_cargo="paint thinners" --set segregation_mm=3000 --set check_count=3 --set fee_cents=280.00 --set checked_on=2027-05-27
manifestline --db demo.db entity create ibc_reconditioning_order --set code=IBC-31 --set ibc_serial=IBC-4471 --set previous_product="glycol ether" --set wash_count=3 --set cost_cents=1150.00 --set completed_on=2027-05-20
manifestline --db demo.db entity create chemical_spill_response --set chemical_shipment=chemical_shipment-000001 --set reference=CSR-8 --set spilled_grams=450000 --set recovered_bp=9100 --set cleanup_cents=8900.00 --set occurred_on=2027-06-03
manifestline --db demo.db entity create restricted_substance_permit --set code=RSP-2 --set substance_name="acetic anhydride" --set authority="Ministry of Industry" --set permitted_grams=20000000 --set fee_cents=950.00 --set valid_from=2027-01-01 --set valid_until=2027-12-31
manifestline --db demo.db entity create chemical_warehouse_bay --set code=CWB-6 --set site_name="Sokhna chemical park" --set bay_capacity_grams=80000000 --set occupancy_bp=6400 --set monthly_rent_cents=4500.00 --set opened_on=2027-03-01
manifestline --db demo.db entity create sample_retention_record --set chemical_shipment=chemical_shipment-000001 --set code=SRR-9 --set sample_count=12 --set storage_temp_celsius=20 --set retention_days=365 --set cost_cents=540.00 --set retained_on=2027-06-01
manifestline --db demo.db entity transition chemical_shipment chemical_shipment-000001 packed
manifestline --db demo.db report run chemical-logistics-pipeline
manifestline --db demo.db report run chemical-freight-by-hazard-division
manifestline --db demo.db report run chemical-spill-costs
```

## 54. Waste Shipments (waste_shipments)

Worked waste shipment records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create waste_shipment --set reference=WST-300 --set waste_stream="mixed packaging waste" --set waste_category=industrial --set load_grams=18500000 --set freight_cents=3800.00 --set collected_on=2027-07-01 --set delivered_on=2027-07-04
manifestline --db demo.db entity create waste_transfer_note --set waste_shipment=waste_shipment-000001 --set code=WTN-14 --set producer_name="Delta Plastics" --set carrier_name="Nile Haulage" --set note_grams=18500000 --set fee_cents=150.00 --set issued_on=2027-07-01
manifestline --db demo.db entity create hazardous_waste_consignment --set waste_shipment=waste_shipment-000001 --set code=HWC-5 --set hazard_property=ecotoxic --set package_count=36 --set disposal_cents=7200.00 --set manifested_on=2027-07-02
manifestline --db demo.db entity create recycling_facility_receipt --set waste_shipment=waste_shipment-000001 --set code=RFR-7 --set facility_name="GreenCycle sorting plant" --set accepted_grams=17900000 --set recovery_bp=8600 --set gate_fee_cents=2100.00 --set received_on=2027-07-04
manifestline --db demo.db entity create waste_broker_registration --set code=WBR-3 --set broker_name="Circular Trade Ltd" --set country=EG --set bond_cents=25000.00 --set registered_on=2027-01-15 --set expires_on=2029-01-14
manifestline --db demo.db entity create landfill_disposal_ticket --set waste_shipment=waste_shipment-000001 --set code=LDT-8 --set landfill_name="East desert landfill" --set buried_grams=2400000 --set tipping_cents=960.00 --set disposed_on=2027-07-05
manifestline --db demo.db entity create waste_rejection_notice --set waste_shipment=waste_shipment-000001 --set reference=WRN-2 --set reason="contaminated load" --set returned_grams=600000 --set handling_cents=1350.00 --set issued_on=2027-07-04
manifestline --db demo.db entity create scrap_metal_lot --set code=SML-10 --set metal_type="copper scrap" --set lot_grams=9200000 --set purity_bp=9400 --set sale_cents=48500.00 --set graded_on=2027-07-03
manifestline --db demo.db entity transition waste_shipment waste_shipment-000001 collected
manifestline --db demo.db report run waste-shipments-pipeline
manifestline --db demo.db report run waste-freight-by-category
manifestline --db demo.db report run waste-disposal-costs
```

## 55. Paper and Pulp (paper_pulp)

Worked paper and pulp records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create pulp_shipment --set reference=PLP-400 --set pulp_grade=bleached_softwood --set bale_count=420 --set freight_cents=5100.00 --set dispatch_on=2027-08-01 --set arrival_on=2027-08-12
manifestline --db demo.db entity create paper_reel_lot --set pulp_shipment=pulp_shipment-000001 --set code=PRL-12 --set reel_count=64 --set reel_width_mm=1600 --set grammage_gsm=80 --set value_cents=29500.00 --set produced_on=2027-07-25
manifestline --db demo.db entity create pulp_moisture_test --set pulp_shipment=pulp_shipment-000001 --set code=PMT-6 --set moisture_bp=1020 --set sample_count=20 --set lab_name="Fibre Quality Lab" --set fee_cents=470.00 --set tested_on=2027-07-28
manifestline --db demo.db entity create paper_mill_order --set code=PMO-9 --set mill_name="Nile Paper Mills" --set paper_grade="offset 80gsm" --set ordered_grams=120000000 --set order_value_cents=98000.00 --set due_on=2027-09-01
manifestline --db demo.db entity create recycled_fibre_intake --set code=RFI-4 --set supplier_name="City Paper Recovery" --set intake_grams=34000000 --set contamination_bp=350 --set purchase_cents=13600.00 --set received_on=2027-07-20
manifestline --db demo.db entity create reel_damage_claim --set pulp_shipment=pulp_shipment-000001 --set reference=RDC-3 --set damaged_reels=5 --set claim_cents=2300.00 --set surveyor="H. Nasser" --set raised_on=2027-08-13
manifestline --db demo.db entity create paper_roll_stock_lot --set code=PRS-7 --set warehouse_name="October paper warehouse" --set roll_count=128 --set stock_grams=96000000 --set storage_cents=1750.00 --set counted_on=2027-08-01
manifestline --db demo.db entity create pulp_quality_certificate --set pulp_shipment=pulp_shipment-000001 --set code=PQC-5 --set brightness_bp=8900 --set viscosity_count=820 --set issuer="Fibre Quality Lab" --set fee_cents=610.00 --set issued_on=2027-07-29
manifestline --db demo.db entity transition pulp_shipment pulp_shipment-000001 loaded
manifestline --db demo.db report run paper-pulp-pipeline
manifestline --db demo.db report run pulp-freight-by-grade
manifestline --db demo.db report run paper-damage-costs
```

## 56. Textile garments (textile_garments)

Worked textile garments records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create garment_shipment --set reference=GS-100 --set brand="Nile Apparel" --set garment_type=shirts --set carton_count=420 --set piece_count=10080 --set freight_cents=5400.00 --set dispatch_on=2027-04-01 --set delivery_on=2027-04-28
manifestline --db demo.db entity create fabric_lot --set garment_shipment=garment_shipment-000001 --set code=FL-7 --set fabric_name="cotton poplin" --set composition="100% cotton" --set roll_count=180 --set net_grams=4500000 --set cost_cents=9200.00 --set received_on=2027-03-12
manifestline --db demo.db entity create garment_inspection --set garment_shipment=garment_shipment-000001 --set code=GI-3 --set inspector="M. Adel" --set sample_count=315 --set defect_count=6 --set pass_bp=9810 --set fee_cents=850.00 --set inspected_on=2027-03-20
manifestline --db demo.db entity create garment_carton_pack --set garment_shipment=garment_shipment-000001 --set code=GCP-9 --set carton_label=CTN-001 --set piece_count=24 --set gross_grams=18500 --set length_mm=600 --set packing_cents=12.50 --set packed_on=2027-03-25
manifestline --db demo.db entity create garment_hanger_load --set garment_shipment=garment_shipment-000001 --set code=GHL-2 --set garment_count=2400 --set rail_count=40 --set freight_cents=3100.00 --set load_on=2027-04-01
manifestline --db demo.db entity create textile_lab_test --set fabric_lot=fabric_lot-000001 --set code=TLT-5 --set test_name="colour fastness" --set lab_name="Delta Textile Lab" --set result_bp=9500 --set fee_cents=420.00 --set tested_on=2027-03-15
manifestline --db demo.db entity create garment_rework_order --set garment_shipment=garment_shipment-000001 --set code=GRO-4 --set defect_type="loose stitching" --set piece_count=96 --set rework_cents=480.00 --set due_on=2027-03-30
manifestline --db demo.db entity create garment_distribution_plan --set garment_shipment=garment_shipment-000001 --set code=GDP-6 --set store_name="Hamburg flagship" --set carton_count=120 --set allocation_bp=2857 --set distribution_cents=960.00 --set dispatch_on=2027-05-02
manifestline --db demo.db entity transition garment_shipment garment_shipment-000001 packed
manifestline --db demo.db report run textile-garment-pipeline
manifestline --db demo.db report run textile-freight-by-garment-type
manifestline --db demo.db report run textile-rework-costs
```

## 57. Electronics logistics (electronics_logistics)

Worked electronics logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create electronics_shipment --set reference=ES-100 --set manufacturer="Nile Devices" --set device_type=phones --set carton_count=260 --set unit_count=5200 --set freight_cents=8900.00 --set dispatch_on=2027-04-02 --set delivery_on=2027-04-20
manifestline --db demo.db entity create device_serial_register --set electronics_shipment=electronics_shipment-000001 --set code=DSR-7 --set model_name="ND Phone 12" --set serial_count=5200 --set value_cents=1560000.00 --set registered_on=2027-04-01
manifestline --db demo.db entity create lithium_cell_declaration --set electronics_shipment=electronics_shipment-000001 --set code=LCD-3 --set battery_type=lithium_ion --set cell_count=5200 --set charge_bp=3000 --set fee_cents=640.00 --set declared_on=2027-03-28
manifestline --db demo.db entity create esd_pack_check --set electronics_shipment=electronics_shipment-000001 --set code=EPC-9 --set checker="R. Samy" --set sample_count=200 --set failed_count=2 --set pass_bp=9900 --set fee_cents=380.00 --set checked_on=2027-03-30
manifestline --db demo.db entity create device_refurbishment_order --set electronics_shipment=electronics_shipment-000001 --set code=DRO-4 --set device_model="ND Tablet 8" --set unit_count=140 --set repair_cents=4200.00 --set due_on=2027-04-25
manifestline --db demo.db entity create electronics_security_escort --set electronics_shipment=electronics_shipment-000001 --set code=ESE-2 --set provider_name="SafeRoute Security" --set guard_count=4 --set escort_cents=1800.00 --set escort_on=2027-04-02
manifestline --db demo.db entity create device_return_authorisation --set electronics_shipment=electronics_shipment-000001 --set code=DRA-5 --set reason="dead on arrival" --set unit_count=38 --set refund_cents=11400.00 --set requested_on=2027-04-22
manifestline --db demo.db entity create electronics_insurance_cover --set electronics_shipment=electronics_shipment-000001 --set code=EIC-6 --set insurer_name="Delta Marine Insurance" --set insured_value_cents=1560000.00 --set premium_cents=3120.00 --set starts_on=2027-04-02 --set ends_on=2027-05-02
manifestline --db demo.db entity transition electronics_shipment electronics_shipment-000001 packed
manifestline --db demo.db report run electronics-pipeline
manifestline --db demo.db report run electronics-freight-by-device-type
manifestline --db demo.db report run electronics-refurbishment-costs
```

## 58. Agricultural bulk (agri_bulk)

Worked agricultural bulk records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create agri_bulk_shipment --set reference=AB-100 --set commodity="milling wheat" --set cargo_type=grain --set quantity_grams=25000000000 --set freight_cents=185000.00 --set load_on=2027-04-05 --set discharge_on=2027-04-24
manifestline --db demo.db entity create grain_silo_lot --set agri_bulk_shipment=agri_bulk_shipment-000001 --set code=GSL-7 --set silo_name="Alexandria silo 4" --set quantity_grams=8000000000 --set moisture_bp=1250 --set storage_cents=6400.00 --set received_on=2027-04-25
manifestline --db demo.db entity create agri_load_survey --set agri_bulk_shipment=agri_bulk_shipment-000001 --set code=ALS-3 --set surveyor="H. Nasser" --set loaded_grams=24950000000 --set draft_mm=11200 --set fee_cents=2200.00 --set surveyed_on=2027-04-06
manifestline --db demo.db entity create grain_moisture_test --set grain_silo_lot=grain_silo_lot-000001 --set code=GMT-9 --set lab_name="Delta Grain Lab" --set moisture_bp=1250 --set protein_bp=1180 --set fee_cents=350.00 --set tested_on=2027-04-26
manifestline --db demo.db entity create agri_hold_inspection --set agri_bulk_shipment=agri_bulk_shipment-000001 --set code=AHI-2 --set vessel_name="MV Nile Harvest" --set hold_count=5 --set inspector="S. Farouk" --set fee_cents=1500.00 --set inspected_on=2027-04-04
manifestline --db demo.db entity create fertilizer_bulk_lot --set agri_bulk_shipment=agri_bulk_shipment-000001 --set code=FBL-5 --set product_name="urea 46%" --set quantity_grams=5000000000 --set bag_count=100000 --set value_cents=1750000.00 --set received_on=2027-04-25
manifestline --db demo.db entity create grain_fumigation_record --set grain_silo_lot=grain_silo_lot-000001 --set code=GFR-4 --set treatment_name="phosphine fumigation" --set dose_grams=24000 --set cost_cents=2800.00 --set treated_on=2027-04-27 --set clearance_on=2027-05-04
manifestline --db demo.db entity create bulk_discharge_record --set agri_bulk_shipment=agri_bulk_shipment-000001 --set code=BDR-6 --set terminal_name="Alexandria bulk terminal" --set discharged_grams=24800000000 --set shortfall_bp=80 --set discharge_cents=124000.00 --set discharged_on=2027-04-24
manifestline --db demo.db entity transition agri_bulk_shipment agri_bulk_shipment-000001 loading
manifestline --db demo.db report run agri-bulk-pipeline
manifestline --db demo.db report run agri-freight-by-cargo-type
manifestline --db demo.db report run agri-discharge-costs
```

## 59. Wine and spirits (wine_spirits)

Worked wine and spirits records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create wine_shipment --set reference=WS-100 --set producer_name="Delta Vineyards" --set beverage_type=wine --set case_count=900 --set bottle_count=10800 --set freight_cents=7200.00 --set dispatch_on=2027-04-03 --set delivery_on=2027-04-27
manifestline --db demo.db entity create wine_case_lot --set wine_shipment=wine_shipment-000001 --set code=WCL-7 --set wine_name="cabernet reserve" --set vintage_year=2021 --set case_count=300 --set bottle_count=3600 --set value_cents=54000.00 --set received_on=2027-04-28
manifestline --db demo.db entity create spirits_excise_record --set wine_shipment=wine_shipment-000001 --set code=SER-3 --set excise_office="Hamburg excise office" --set duty_cents=16200.00 --set bottle_count=10800 --set submitted_on=2027-04-20
manifestline --db demo.db entity create wine_cellar_temperature_check --set wine_shipment=wine_shipment-000001 --set code=WCTC-9 --set cellar_name="Hamburg bonded cellar" --set sensor_count=24 --set average_celsius=13.5 --set fee_cents=450.00 --set checked_on=2027-04-29
manifestline --db demo.db entity create bottle_breakage_claim --set wine_shipment=wine_shipment-000001 --set code=BBC-4 --set broken_count=72 --set claim_cents=1080.00 --set raised_on=2027-04-28
manifestline --db demo.db entity create wine_label_approval --set wine_shipment=wine_shipment-000001 --set code=WLA-5 --set label_name="cabernet reserve 2021" --set market_country=DE --set fee_cents=600.00 --set submitted_on=2027-03-18 --set valid_until=2028-03-17
manifestline --db demo.db entity create spirits_duty_stamp_record --set wine_shipment=wine_shipment-000001 --set code=SDSR-2 --set stamp_series=DE-2027-A --set stamp_count=10800 --set cost_cents=540.00 --set ordered_on=2027-04-10
manifestline --db demo.db entity create wine_distribution_order --set wine_shipment=wine_shipment-000001 --set code=WDO-6 --set customer_name="Hamburg wine merchants" --set case_count=180 --set order_value_cents=32400.00 --set dispatch_on=2027-05-03
manifestline --db demo.db entity transition wine_shipment wine_shipment-000001 packed
manifestline --db demo.db report run wine-spirits-pipeline
manifestline --db demo.db report run wine-freight-by-beverage-type
manifestline --db demo.db report run wine-breakage-costs
```

## 60. Luxury goods (luxury_goods)

Worked luxury goods records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create luxury_consignment --set reference=LG-100 --set brand_name="Maison Verre" --set category=watch --set piece_count=24 --set declared_value_cents=480000.00 --set freight_cents=4500.00 --set dispatch_on=2027-04-06 --set insured=true
manifestline --db demo.db entity create authenticity_certificate --set luxury_consignment=luxury_consignment-000001 --set code=AC-7 --set brand_name="Maison Verre" --set serial_number=MV-8841 --set verdict=genuine --set fee_cents=950.00 --set issued_on=2027-04-03
manifestline --db demo.db entity create boutique_delivery_appointment --set luxury_consignment=luxury_consignment-000001 --set code=BD-12 --set boutique_name="Verre Flagship" --set city=Paris --set piece_count=24 --set window_on=2027-04-12 --set fee_cents=600.00 --set signature_required=true
manifestline --db demo.db entity create luxury_vault_deposit --set luxury_consignment=luxury_consignment-000001 --set code=VD-4 --set vault_name="Geneva Freeport vault 9" --set tray_count=6 --set storage_cents=1250.00 --set deposited_on=2027-04-08 --set retrieved_on=2027-05-08
manifestline --db demo.db entity create serial_number_audit --set luxury_consignment=luxury_consignment-000001 --set code=SA-9 --set auditor="R. Nasser" --set checked_count=24 --set mismatch_count=0 --set fee_cents=800.00 --set audited_on=2027-04-07
manifestline --db demo.db entity create luxury_return_authorisation --set luxury_consignment=luxury_consignment-000001 --set code=LR-3 --set reason=defect --set piece_count=2 --set refund_cents=3200.00 --set requested_on=2027-04-15
manifestline --db demo.db entity create white_glove_handling_job --set luxury_consignment=luxury_consignment-000001 --set code=WG-6 --set handler_name="Atelier Handling" --set glove_change_count=8 --set handling_cents=1100.00 --set scheduled_on=2027-04-09 --set fragile_only=true
manifestline --db demo.db entity create luxury_insurance_valuation --set luxury_consignment=luxury_consignment-000001 --set code=LV-2 --set valuer="H. Laurent" --set appraised_value_cents=125000.00 --set premium_cents=1875.00 --set valued_on=2027-04-02 --set valid_until=2028-04-01
manifestline --db demo.db entity transition luxury_consignment luxury_consignment-000001 authenticated
manifestline --db demo.db report run luxury-goods-pipeline
manifestline --db demo.db report run luxury-freight-by-category
manifestline --db demo.db report run luxury-valuation-and-returns
```

## 61. Coffee and cocoa (coffee_cocoa)

Worked coffee and cocoa records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create coffee_cocoa_shipment --set reference=CC-100 --set commodity=coffee --set origin_country=Ethiopia --set bag_count=320 --set net_weight_grams=19200000 --set freight_cents=7200.00 --set harvest_on=2027-01-20 --set ship_on=2027-04-06
manifestline --db demo.db entity create coffee_cupping_session --set coffee_cocoa_shipment=coffee_cocoa_shipment-000001 --set code=CS-7 --set lab_name="Addis cupping lab" --set sample_count=12 --set score_bp=8450 --set fee_cents=950.00 --set cupped_on=2027-03-18
manifestline --db demo.db entity create cocoa_fermentation_lot --set code=CF-4 --set farm_name="Kumasi estate" --set box_count=40 --set turned_count=6 --set moisture_bp=720 --set cost_cents=1400.00 --set started_on=2027-02-11
manifestline --db demo.db entity create coffee_bag_marking_job --set coffee_cocoa_shipment=coffee_cocoa_shipment-000001 --set code=BM-9 --set stencil_text="YIRGACHEFFE G1" --set bag_count=320 --set marking_cents=480.00 --set marked_on=2027-03-25 --set food_safe_ink=true
manifestline --db demo.db entity create cocoa_quality_claim --set coffee_cocoa_shipment=coffee_cocoa_shipment-000001 --set code=QC-3 --set defect=mould --set affected_bag_count=18 --set claim_cents=2600.00 --set raised_on=2027-04-14
manifestline --db demo.db entity create coffee_stock_receipt --set coffee_cocoa_shipment=coffee_cocoa_shipment-000001 --set code=SR-6 --set warehouse_name="Hamburg coffee store" --set bag_count=320 --set weight_grams=19200000 --set storage_cents=2100.00 --set received_on=2027-04-28
manifestline --db demo.db entity create bean_moisture_test --set coffee_cocoa_shipment=coffee_cocoa_shipment-000001 --set code=MT-2 --set lab_name="Djibouti bean lab" --set moisture_bp=1080 --set sample_grams=500 --set fee_cents=350.00 --set tested_on=2027-03-20 --set passed=true
manifestline --db demo.db entity create export_contract_lot --set code=EC-8 --set buyer_name="Nord Roast GmbH" --set commodity=coffee --set contract_bag_count=640 --set price_cents=96000.00 --set signed_on=2027-02-01 --set shipment_window_on=2027-04-01
manifestline --db demo.db entity transition coffee_cocoa_shipment coffee_cocoa_shipment-000001 graded
manifestline --db demo.db report run coffee-cocoa-pipeline
manifestline --db demo.db report run coffee-freight-by-commodity
manifestline --db demo.db report run coffee-quality-costs
```

## 62. Machinery and equipment (machinery_equipment)

Worked machinery and equipment records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create machinery_shipment --set reference=ME-100 --set machine_type=lathe --set manufacturer="Kessler Werke" --set unit_count=4 --set weight_grams=12800000 --set freight_cents=9800.00 --set dispatch_on=2027-04-06 --set oversize=true
manifestline --db demo.db entity create machinery_crating_job --set machinery_shipment=machinery_shipment-000001 --set code=CJ-7 --set crate_count=4 --set timber_grade="ISPM-15 pine" --set crating_cents=2600.00 --set crated_on=2027-04-03 --set moisture_barrier=true
manifestline --db demo.db entity create machinery_installation_job --set machinery_shipment=machinery_shipment-000001 --set code=IJ-12 --set site_name="10th of Ramadan plant" --set engineer_name="M. Adel" --set day_count=9 --set installation_cents=5400.00 --set starts_on=2027-05-03
manifestline --db demo.db entity create machinery_spare_parts_kit --set machinery_shipment=machinery_shipment-000001 --set code=SP-4 --set kit_name="lathe wear kit" --set part_count=86 --set weight_grams=240000 --set value_cents=3150.00 --set packed_on=2027-04-04
manifestline --db demo.db entity create machinery_acceptance_test --set machinery_shipment=machinery_shipment-000001 --set code=AT-9 --set test_name="spindle accuracy run" --set run_count=6 --set pass_bp=10000 --set fee_cents=2100.00 --set tested_on=2027-05-12 --set witnessed=true
manifestline --db demo.db entity create machinery_warranty_claim --set machinery_shipment=machinery_shipment-000001 --set code=WC-3 --set fault=motor --set downtime_hours=31 --set claim_cents=4750.00 --set raised_on=2027-06-02
manifestline --db demo.db entity create machinery_rigging_job --set machinery_shipment=machinery_shipment-000001 --set code=RJ-6 --set rigger_name="Port Rigging Co" --set sling_count=8 --set crane_capacity_grams=50000000 --set rigging_cents=3300.00 --set rigged_on=2027-04-05
manifestline --db demo.db entity create machinery_dimension_survey --set machinery_shipment=machinery_shipment-000001 --set code=DS-2 --set length_mm=4200 --set width_mm=2100 --set height_mm=2300 --set survey_fee_cents=750.00 --set surveyed_on=2027-04-01
manifestline --db demo.db entity transition machinery_shipment machinery_shipment-000001 crated
manifestline --db demo.db report run machinery-equipment-pipeline
manifestline --db demo.db report run machinery-freight-by-machine-type
manifestline --db demo.db report run machinery-test-and-warranty
```

## 63. Recycling metals (recycling_metals)

Worked recycling metals records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create recycled_metal_shipment --set reference=RM-100 --set metal=copper --set grade_name="No 1 bright" --set bale_count=42 --set net_weight_grams=21000000 --set freight_cents=5300.00 --set dispatch_on=2027-04-06
manifestline --db demo.db entity create metal_assay_certificate --set recycled_metal_shipment=recycled_metal_shipment-000001 --set code=MA-7 --set lab_name="Alexandria assay lab" --set purity_bp=9875 --set sample_grams=250 --set fee_cents=680.00 --set assayed_on=2027-04-02
manifestline --db demo.db entity create scrap_bale_inspection --set recycled_metal_shipment=recycled_metal_shipment-000001 --set code=BI-12 --set inspector="T. Gerges" --set bale_count=42 --set contaminated_count=1 --set fee_cents=920.00 --set inspected_on=2027-04-03 --set radiation_checked=true
manifestline --db demo.db entity create metal_sorting_batch --set code=SB-4 --set yard_name="Obour metals yard" --set input_weight_grams=26000000 --set recovered_bp=8120 --set sorting_cents=1750.00 --set sorted_on=2027-03-28
manifestline --db demo.db entity create metal_purchase_agreement --set code=PA-9 --set seller_name="Delta Scrap Trading" --set metal=copper --set contracted_grams=63000000 --set price_cents=420000.00 --set signed_on=2027-02-15 --set delivery_by_on=2027-05-15
manifestline --db demo.db entity create metal_contamination_claim --set recycled_metal_shipment=recycled_metal_shipment-000001 --set code=MC-3 --set contaminant=plastic --set affected_bale_count=3 --set claim_cents=1900.00 --set raised_on=2027-04-16
manifestline --db demo.db entity create bale_weighbridge_ticket --set recycled_metal_shipment=recycled_metal_shipment-000001 --set code=WT-6 --set weighbridge_name="Dekheila gate scale" --set gross_weight_grams=36500000 --set tare_weight_grams=15500000 --set fee_cents=120.00 --set weighed_on=2027-04-05
manifestline --db demo.db entity create metal_export_licence_check --set recycled_metal_shipment=recycled_metal_shipment-000001 --set code=EL-2 --set authority=GOEIC --set licence_number=EXP-5517 --set fee_cents=450.00 --set checked_on=2027-04-01 --set valid_until=2027-10-01 --set approved=true
manifestline --db demo.db entity transition recycled_metal_shipment recycled_metal_shipment-000001 assayed
manifestline --db demo.db report run recycling-metals-pipeline
manifestline --db demo.db report run recycled-metal-freight-by-metal
manifestline --db demo.db report run metal-assay-and-claims
```

## 64. Lane positions, analytics and checks

Cross-record positions for the trade lanes, with the analytics and
reconciliation checks that read the same rows.

```bash
manifestline --db demo.db entity create pharma_shipment --set reference=PH-900 --set product_name=insulin --set batch_number=B-900 --set storage_class=chilled --set pallet_count=12 --set freight_cents=6850.00
manifestline --db demo.db service pharma-excursion-position pharma_shipment-000001
manifestline --db demo.db entity create tank_unit --set code=TU-900 --set capacity_litres=24000 --set lining=stainless
manifestline --db demo.db service tank-maintenance-position tank_unit-000001
manifestline --db demo.db entity create vehicle_shipment --set reference=VS-900 --set manufacturer=Acme --set vehicle_count=12 --set freight_cents=15000.00
manifestline --db demo.db service vehicle-damage-position vehicle_shipment-000001
manifestline --db demo.db entity create bonded_warehouse --set code=BW-900 --set name="North bond" --set location="Port gate 4"
manifestline --db demo.db entity create bonded_stock_lot --set bonded_warehouse=bonded_warehouse-000001 --set reference=BSL-900 --set commodity=spirits --set quantity=100 --set duty_suspended_cents=7500.00
manifestline --db demo.db service bonded-duty-position bonded_stock_lot-000001
manifestline --db demo.db entity create feeder_service --set code=FS-900 --set name="North loop" --set rotation=RTM-HAM-GOT --set frequency=weekly
manifestline --db demo.db service feeder-rotation-position feeder_service-000001
manifestline --db demo.db entity create exhibition_shipment --set reference=ES-900 --set exhibitor_name="Gallery Nine" --set fair_name="Art Basel" --set venue_city=Basel --set freight_cents=6400.00
manifestline --db demo.db service exhibition-reexport-position exhibition_shipment-000001
manifestline --db demo.db analytics pharma-lane-health
manifestline --db demo.db analytics tank-fleet-health
manifestline --db demo.db analytics bonded-duty-exposure
manifestline --db demo.db analytics feeder-network-load
manifestline --db demo.db check run pharma-quarantined
manifestline --db demo.db calc run consolidation-share --set total_cents=120000 --set part_grams=300000 --set total_grams=1000000
manifestline --db demo.db calc run tariff-duty --set customs_value_cents=2500000 --set duty_bp=620 --set excise_bp=0
```

## 65. Inland waterway (inland_waterway)

Worked inland waterway records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create barge_voyage --set reference=BV-101 --set waterway=Rhine --set origin_terminal=Duisburg --set destination_terminal=Basel --set cargo_tonnes=1850 --set freight_cents=28400.00 --set departs_on=2027-04-06
manifestline --db demo.db entity create lock_transit --set barge_voyage=barge_voyage-000001 --set code=LK-14 --set lock_name="Iffezheim Lock" --set scheduled_on=2027-04-08 --set waiting_minutes=75 --set chamber_length_mm=270000 --set lock_fee_cents=460.00
manifestline --db demo.db entity create towage_assignment --set barge_voyage=barge_voyage-000001 --set code=TW-22 --set tug_name="MV Herkules" --set tow_distance_km=142 --set bollard_pull_tonnes=38 --set hire_cents=3150.00 --set starts_on=2027-04-06
manifestline --db demo.db entity create river_gauge_reading --set barge_voyage=barge_voyage-000001 --set code=RG-31 --set gauge_station="Kaub gauge" --set water_level_mm=1120 --set draught_limit_mm=2100 --set recorded_on=2027-04-07 --set low_water_surcharge_cents=980.00
manifestline --db demo.db entity create barge_hold_survey --set barge_voyage=barge_voyage-000001 --set code=BHS-9 --set surveyor="J. Verhoeven" --set hold_count=4 --set defect_count=1 --set surveyed_on=2027-04-05 --set fee_cents=275.00
manifestline --db demo.db entity create canal_toll_assessment --set barge_voyage=barge_voyage-000001 --set code=CTA-6 --set canal_name="Kiel Canal" --set passage_count=2 --set toll_cents=1240.00 --set assessed_on=2027-04-09
manifestline --db demo.db entity create barge_coupling_record --set barge_voyage=barge_voyage-000001 --set code=BCR-18 --set barge_name="Duwbak 47" --set coupling_minutes=55 --set crew_count=5 --set coupled_on=2027-04-06 --set service_cents=420.00
manifestline --db demo.db entity create inland_port_call --set barge_voyage=barge_voyage-000001 --set code=IPC-27 --set port_name=Mannheim --set berth_code=M-12 --set arrived_on=2027-04-10 --set dwell_hours=31 --set port_dues_cents=685.00
manifestline --db demo.db entity transition barge_voyage barge_voyage-000001 loading
manifestline --db demo.db report run inland-waterway-pipeline
manifestline --db demo.db report run inland-waterway-freight-by-waterway
manifestline --db demo.db report run inland-waterway-transit-costs
```

## 66. Short sea shipping (short_sea)

Worked short sea records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create short_sea_sailing --set reference=SSS-201 --set route_name="Alexandria Limassol" --set vessel_name="MV Levant Trader" --set teu_capacity=850 --set freight_cents=41200.00 --set sails_on=2027-05-03
manifestline --db demo.db entity create short_sea_slot --set short_sea_sailing=short_sea_sailing-000001 --set code=SSL-44 --set shipper_name="Delta Textiles" --set teu_count=24 --set slot_rate_cents=685.00 --set booked_on=2027-04-28
manifestline --db demo.db entity create port_rotation_call --set short_sea_sailing=short_sea_sailing-000001 --set code=PRC-12 --set port_name=Limassol --set call_sequence=2 --set eta_on=2027-05-05 --set dwell_hours=14 --set call_cost_cents=3920.00
manifestline --db demo.db entity create short_sea_manifest --set short_sea_sailing=short_sea_sailing-000001 --set code=SSM-8 --set manifest_type=export --set line_count=137 --set gross_grams=486000000 --set filed_on=2027-05-02 --set filing_fee_cents=180.00
manifestline --db demo.db entity create cabotage_permit --set short_sea_sailing=short_sea_sailing-000001 --set code=CBP-3 --set flag_state=Cyprus --set permit_type=coastal --set valid_from=2027-05-01 --set valid_to=2027-10-31 --set fee_cents=950.00
manifestline --db demo.db entity create weather_routing_advice --set short_sea_sailing=short_sea_sailing-000001 --set code=WRA-19 --set sea_area="Eastern Mediterranean" --set wave_height_mm=2800 --set delay_hours=6 --set issued_on=2027-05-04 --set advisory_cents=125.00
manifestline --db demo.db entity create short_sea_rate_filing --set short_sea_sailing=short_sea_sailing-000001 --set code=SRF-51 --set trade_lane="Egypt Cyprus" --set base_rate_cents=540.00 --set bunker_surcharge_cents=82.00 --set effective_on=2027-05-01 --set teu_minimum=10
manifestline --db demo.db entity create short_sea_connection --set short_sea_sailing=short_sea_sailing-000001 --set code=SSC-26 --set connecting_vessel="MV Aegean Bridge" --set connection_port=Piraeus --set buffer_hours=18 --set guaranteed_on=2027-05-06 --set penalty_cents=1500.00
manifestline --db demo.db entity transition short_sea_sailing short_sea_sailing-000001 loading
manifestline --db demo.db report run short-sea-pipeline
manifestline --db demo.db report run short-sea-freight-by-route
manifestline --db demo.db report run short-sea-call-costs
```

## 67. Ro-ro ferry (ro_ro_ferry)

Worked ro-ro ferry records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ferry_sailing --set reference=FS-301 --set route_name="Safaga Duba" --set vessel_name="MV Red Sea Star" --set lane_metres=1450 --set freight_cents=29800.00 --set sails_on=2027-06-11
manifestline --db demo.db entity create vehicle_deck_booking --set ferry_sailing=ferry_sailing-000001 --set code=VDB-77 --set vehicle_type=truck --set plate_number=EGY-4821 --set lane_metres=17 --set fare_cents=920.00 --set checkin_on=2027-06-11
manifestline --db demo.db entity create driver_accompaniment --set ferry_sailing=ferry_sailing-000001 --set code=DAC-15 --set driver_name="K. Mansour" --set cabin_type=shared --set meal_count=3 --set supplement_cents=145.00 --set travels_on=2027-06-11
manifestline --db demo.db entity create ferry_lane_allocation --set ferry_sailing=ferry_sailing-000001 --set code=FLA-4 --set deck_name="Main deck" --set allocated_metres=620 --set used_metres=588 --set allocated_on=2027-06-10 --set allocation_cents=4650.00
manifestline --db demo.db entity create ramp_operation --set ferry_sailing=ferry_sailing-000001 --set code=RMP-21 --set ramp_name="Stern ramp" --set vehicles_loaded=96 --set loading_minutes=135 --set operated_on=2027-06-11 --set service_cents=780.00
manifestline --db demo.db entity create ferry_delay_notice --set ferry_sailing=ferry_sailing-000001 --set code=FDN-9 --set cause=weather --set delay_minutes=210 --set passenger_count=340 --set notified_on=2027-06-11 --set compensation_cents=2650.00
manifestline --db demo.db entity create unaccompanied_trailer --set ferry_sailing=ferry_sailing-000001 --set code=UAT-63 --set trailer_number=TRL-90417 --set drop_terminal="Safaga freight yard" --set pickup_terminal="Duba trailer park" --set storage_days=2 --set handling_cents=310.00 --set dropped_on=2027-06-09
manifestline --db demo.db entity create ferry_port_dues --set ferry_sailing=ferry_sailing-000001 --set code=FPD-28 --set port_name=Safaga --set vehicle_count=118 --set dues_cents=2140.00 --set rebate_cents=160.00 --set assessed_on=2027-06-12
manifestline --db demo.db entity transition ferry_sailing ferry_sailing-000001 boarding
manifestline --db demo.db report run ro-ro-ferry-pipeline
manifestline --db demo.db report run ro-ro-ferry-fares-by-route
manifestline --db demo.db report run ro-ro-ferry-deck-costs
```

## 68. Intermodal transport (intermodal)

Worked intermodal records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create intermodal_journey --set reference=IMJ-401 --set origin_terminal="Alexandria rail terminal" --set destination_terminal="Munich Riem" --set mode_sequence="sea rail road" --set freight_cents=35600.00 --set starts_on=2027-07-05
manifestline --db demo.db entity create mode_transfer_event --set intermodal_journey=intermodal_journey-000001 --set code=MTE-33 --set from_mode=sea --set to_mode=rail --set terminal_name="Trieste intermodal terminal" --set handling_minutes=48 --set transferred_on=2027-07-09 --set lift_cents=640.00
manifestline --db demo.db entity create rail_road_handover --set intermodal_journey=intermodal_journey-000001 --set code=RRH-17 --set handover_point="Verona Quadrante Europa" --set wagon_number=WGN-881204 --set truck_plate=IT-7742-K --set handed_over_on=2027-07-11 --set fee_cents=295.00
manifestline --db demo.db entity create intermodal_unit_check --set intermodal_journey=intermodal_journey-000001 --set code=IUC-52 --set unit_number=MSKU-481920-6 --set check_type=seal --set defect_count=0 --set checked_on=2027-07-09 --set fee_cents=85.00
manifestline --db demo.db entity create terminal_dwell_record --set intermodal_journey=intermodal_journey-000001 --set code=TDR-24 --set terminal_name="Munich Riem" --set dwell_hours=39 --set free_hours=24 --set arrived_on=2027-07-12 --set storage_cents=225.00
manifestline --db demo.db entity create combined_transport_document --set intermodal_journey=intermodal_journey-000001 --set code=CTD-11 --set document_type=through_bill --set issuer_name="Nile Intermodal BV" --set issued_on=2027-07-05 --set copies_count=3 --set fee_cents=190.00
manifestline --db demo.db entity create intermodal_capacity_reservation --set intermodal_journey=intermodal_journey-000001 --set code=ICR-38 --set operator_name="Alpine Rail Cargo" --set slots_reserved=40 --set slots_used=37 --set reserved_on=2027-07-01 --set reservation_cents=5200.00
manifestline --db demo.db entity create modal_delay_claim --set intermodal_journey=intermodal_journey-000001 --set code=MDC-7 --set responsible_mode=rail --set delay_hours=26 --set evidence_count=5 --set claimed_cents=1870.00 --set filed_on=2027-07-15
manifestline --db demo.db entity transition intermodal_journey intermodal_journey-000001 booked
manifestline --db demo.db report run intermodal-pipeline
manifestline --db demo.db report run intermodal-freight-by-mode-sequence
manifestline --db demo.db report run intermodal-transfer-costs
```

## 69. Ship agency (ship_agency)

Worked ship agency records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create agency_port_call --set reference=APC-501 --set vessel_name="MV Nile Harvest" --set port_name=Alexandria --set principal_name="Harvest Shipping SA" --set crew_count=21 --set agency_fee_cents=4850.00 --set eta_on=2027-08-14
manifestline --db demo.db entity create disbursement_account --set agency_port_call=agency_port_call-000001 --set code=DA-88 --set currency_code=USD --set voucher_count=26 --set estimated_cents=18400.00 --set final_cents=17925.00 --set submitted_on=2027-08-20
manifestline --db demo.db entity create crew_change_order --set agency_port_call=agency_port_call-000001 --set code=CCO-13 --set agent_name="Portside Crew Services" --set joining_count=4 --set leaving_count=4 --set change_on=2027-08-15 --set service_cents=960.00
manifestline --db demo.db entity create husbandry_service --set agency_port_call=agency_port_call-000001 --set code=HS-41 --set service_type=provisions --set supplier_name="Med Supply Co" --set quantity_count=18 --set ordered_on=2027-08-14 --set cost_cents=1320.00
manifestline --db demo.db entity create port_clearance_filing --set agency_port_call=agency_port_call-000001 --set code=PCF-29 --set authority_name="Alexandria Port Authority" --set filing_type=arrival --set document_count=11 --set filed_on=2027-08-13 --set fee_cents=540.00
manifestline --db demo.db entity create advance_funding_request --set agency_port_call=agency_port_call-000001 --set code=AFR-6 --set bank_reference=TT-884120 --set tranche_count=2 --set requested_cents=19000.00 --set received_cents=19000.00 --set requested_on=2027-08-10
manifestline --db demo.db entity create statement_of_facts --set agency_port_call=agency_port_call-000001 --set code=SOF-35 --set prepared_by="R. Aziz" --set events_count=42 --set delay_minutes=95 --set signed_on=2027-08-18 --set fee_cents=275.00
manifestline --db demo.db entity create agency_appointment --set agency_port_call=agency_port_call-000001 --set code=AAP-2 --set principal_name="Harvest Shipping SA" --set scope=full --set appointed_on=2027-08-01 --set expires_on=2028-07-31 --set retainer_cents=7200.00
manifestline --db demo.db entity transition agency_port_call agency_port_call-000001 pre_arrival
manifestline --db demo.db report run ship-agency-pipeline
manifestline --db demo.db report run ship-agency-fees-by-port
manifestline --db demo.db report run ship-agency-disbursement-costs
```

## 70. Bunkering (bunkering)

Worked bunkering records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create bunker_delivery --set reference=BD-601 --set vessel_name="MV Suez Trader" --set port_name="Port Said" --set fuel_grade=vlsfo --set quantity_tonnes=1450 --set total_cents=812000.00 --set delivery_on=2027-09-02
manifestline --db demo.db entity create bunker_quantity_survey --set bunker_delivery=bunker_delivery-000001 --set code=BQS-16 --set surveyor_name="H. Farouk" --set measured_tonnes=1442 --set variance_tonnes=8 --set surveyed_on=2027-09-02 --set fee_cents=680.00
manifestline --db demo.db entity create fuel_sample_record --set bunker_delivery=bunker_delivery-000001 --set code=FSR-23 --set sample_seal=SEAL-77120 --set lab_name="Marine Fuels Laboratory" --set sulphur_bp=4.80 --set taken_on=2027-09-02 --set test_cents=415.00
manifestline --db demo.db entity create bunker_delivery_note --set bunker_delivery=bunker_delivery-000001 --set code=BDN-57 --set supplier_name="Canal Bunkering Co" --set signed_by="Chief Engineer" --set copies_count=4 --set issued_on=2027-09-02 --set fee_cents=120.00
manifestline --db demo.db entity create fuel_quality_claim --set bunker_delivery=bunker_delivery-000001 --set code=FQC-10 --set claim_type=short_delivery --set evidence_count=6 --set lab_reference=LAB-2291 --set claimed_cents=4480.00 --set filed_on=2027-09-09
manifestline --db demo.db entity create barge_bunkering_operation --set bunker_delivery=bunker_delivery-000001 --set code=BBO-34 --set bunker_barge="Barge Canal 9" --set pumping_hours=7 --set hose_count=2 --set started_on=2027-09-02 --set service_cents=1850.00
manifestline --db demo.db entity create bunker_price_fixing --set bunker_delivery=bunker_delivery-000001 --set code=BPF-45 --set pricing_basis=index_linked --set price_per_tonne_cents=560.00 --set valid_days=5 --set fixed_on=2027-08-30 --set hedge_cents=2400.00
manifestline --db demo.db entity create sludge_removal_order --set bunker_delivery=bunker_delivery-000001 --set code=SRO-19 --set contractor_name="Port Waste Services" --set sludge_tonnes=12 --set certificate_number=CERT-5521 --set removed_on=2027-09-03 --set cost_cents=980.00
manifestline --db demo.db entity transition bunker_delivery bunker_delivery-000001 confirmed
manifestline --db demo.db report run bunkering-pipeline
manifestline --db demo.db report run bunkering-spend-by-fuel-grade
manifestline --db demo.db report run bunkering-survey-costs
```

## 71. Marine salvage

Worked salvage records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create salvage_case --set reference=SALV-101 --set vessel_name="MV Coral Trader" --set casualty_kind=grounding --set location="Ras Gharib reef" --set salved_value_cents=18500000.00 --set award_bp=12.50 --set reported_on=2027-04-02
manifestline --db demo.db entity create salvage_tug_deployment --set salvage_case=salvage_case-000001 --set code=STD-21 --set tug_name="Ocean Guardian" --set bollard_pull_tonnes=185 --set day_rate_cents=42000.00 --set deployed_on=2027-04-03
manifestline --db demo.db entity create wreck_survey --set salvage_case=salvage_case-000001 --set code=WS-8 --set surveyor="L. Mansour" --set depth_mm=18400 --set visibility_mm=6500 --set surveyed_on=2027-04-04 --set fee_cents=9750.00
manifestline --db demo.db entity create refloat_plan --set salvage_case=salvage_case-000001 --set reference=RFP-3 --set method=lightering --set tide_window_hours=7 --set planned_on=2027-04-06 --set estimated_cents=640000.00
manifestline --db demo.db entity create salvage_security --set salvage_case=salvage_case-000001 --set reference=SEC-44 --set security_kind=club_letter --set amount_cents=2312500.00 --set posted_on=2027-04-05 --set expires_on=2027-10-05
manifestline --db demo.db entity create pollution_containment --set salvage_case=salvage_case-000001 --set code=POL-6 --set boom_length_mm=850000 --set recovered_grams=4200000 --set deployed_on=2027-04-03 --set cost_cents=188000.00
manifestline --db demo.db entity create salvage_award_assessment --set salvage_case=salvage_case-000001 --set reference=SAA-2 --set claimed_cents=2312500.00 --set awarded_cents=1984000.00 --set hearing_on=2027-09-14 --set arbitrator="J. Whitcombe"
manifestline --db demo.db entity create casualty_cargo_discharge --set salvage_case=salvage_case-000001 --set code=CCD-17 --set packages_count=640 --set discharged_on=2027-04-09 --set handling_cents=127500.00
manifestline --db demo.db entity transition salvage_case salvage_case-000001 contracted
manifestline --db demo.db report run salvage-pipeline
manifestline --db demo.db report run salvage-value-by-casualty
manifestline --db demo.db report run salvage-costs
```

## 72. Offshore supply

Worked offshore supply records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create offshore_supply_run --set reference=OSR-301 --set platform_name="Zohr jacket A" --set supply_vessel="PSV Nile Wave" --set deck_cargo_grams=486000000 --set charter_cents=385000.00 --set sailing_on=2027-05-11
manifestline --db demo.db entity create platform_cargo_item --set offshore_supply_run=offshore_supply_run-000001 --set code=PCI-88 --set description="drill pipe bundle" --set weight_grams=18400000 --set lift_count=4 --set manifested_on=2027-05-10 --set value_cents=92000.00
manifestline --db demo.db entity create offshore_crew_transfer --set offshore_supply_run=offshore_supply_run-000001 --set reference=OCT-19 --set passenger_count=14 --set transfer_kind=helicopter --set transfer_on=2027-05-12 --set fare_cents=19600.00
manifestline --db demo.db entity create deck_container_stow --set offshore_supply_run=offshore_supply_run-000001 --set code=DCS-42 --set bay="deck bay 3" --set lashing_count=16 --set stowed_on=2027-05-10 --set handling_cents=6400.00
manifestline --db demo.db entity create rig_fuel_delivery --set offshore_supply_run=offshore_supply_run-000001 --set reference=RFD-7 --set fuel_kind=marine_gas_oil --set litres_count=92000 --set delivered_on=2027-05-12 --set amount_cents=78200.00
manifestline --db demo.db entity create offshore_waste_backload --set offshore_supply_run=offshore_supply_run-000001 --set code=OWB-23 --set waste_kind=drill_cuttings --set weight_grams=26500000 --set declared_on=2027-05-13 --set disposal_cents=14300.00
manifestline --db demo.db entity create platform_standby_charge --set offshore_supply_run=offshore_supply_run-000001 --set reference=PSC-5 --set standby_hours=11 --set weather_kind=swell --set accrued_on=2027-05-12 --set amount_cents=24750.00
manifestline --db demo.db entity create supply_vessel_inspection --set offshore_supply_run=offshore_supply_run-000001 --set code=SVI-31 --set inspector="R. Adeyemi" --set inspected_on=2027-05-09 --set defect_count=2 --set fee_cents=5100.00
manifestline --db demo.db entity transition offshore_supply_run offshore_supply_run-000001 loading
manifestline --db demo.db report run offshore-pipeline
manifestline --db demo.db report run offshore-charter-by-platform
manifestline --db demo.db report run offshore-costs
```

## 73. Towage

Worked towage records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create towage_job --set reference=TOW-501 --set vessel_name="MV Sphinx Bulk" --set tug_name="Alexandria Star" --set tow_kind=harbour --set bollard_pull_tonnes=72 --set towage_cents=68500.00 --set tow_on=2027-06-03
manifestline --db demo.db entity create tug_dispatch --set towage_job=towage_job-000001 --set code=TD-64 --set tug_name="Alexandria Star" --set transit_minutes=38 --set dispatched_on=2027-06-03 --set callout_cents=9500.00
manifestline --db demo.db entity create tow_wire_inspection --set towage_job=towage_job-000001 --set code=TWI-12 --set wire_length_mm=220000 --set breaking_strain_tonnes=310 --set inspected_on=2027-06-01 --set fee_cents=2750.00
manifestline --db demo.db entity create berthing_assist --set towage_job=towage_job-000001 --set reference=BA-29 --set berth="Alexandria berth 14" --set assist_minutes=74 --set assist_on=2027-06-03 --set charge_cents=34000.00
manifestline --db demo.db entity create towage_delay --set towage_job=towage_job-000001 --set reference=TDL-4 --set delay_minutes=96 --set cause=berth_not_ready --set reported_on=2027-06-03 --set demurrage_cents=11800.00
manifestline --db demo.db entity create escort_tug_assignment --set towage_job=towage_job-000001 --set code=ETA-18 --set escort_zone="western harbour approach" --set escort_hours=5 --set assigned_on=2027-06-03 --set escort_cents=29000.00
manifestline --db demo.db entity create towage_invoice_line --set towage_job=towage_job-000001 --set reference=TIL-501-1 --set description="harbour towage, two tugs" --set amount_cents=68500.00 --set issued_on=2027-06-04 --set due_on=2027-07-04
manifestline --db demo.db entity create tug_fuel_bunker --set towage_job=towage_job-000001 --set code=TFB-77 --set litres_count=18400 --set unit_price_cents=0.86 --set bunkered_on=2027-06-02 --set supplier="Misr Petroleum bunkering"
manifestline --db demo.db entity transition towage_job towage_job-000001 dispatched
manifestline --db demo.db report run towage-pipeline
manifestline --db demo.db report run towage-revenue-by-kind
manifestline --db demo.db report run towage-charges
```

## 74. Pilotage

Worked pilotage records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create pilotage_assignment --set reference=PIL-701 --set vessel_name="MV Damietta Queen" --set pilot_name="Capt. S. Farouk" --set port_name=Damietta --set draught_mm=14200 --set pilotage_cents=52400.00 --set pilot_on=2027-06-15
manifestline --db demo.db entity create pilot_boarding --set pilotage_assignment=pilotage_assignment-000001 --set code=PB-33 --set launch_name="Pilot Launch 4" --set boarding_minutes=27 --set boarding_on=2027-06-15 --set launch_cents=4200.00
manifestline --db demo.db entity create pilot_exemption_certificate --set pilotage_assignment=pilotage_assignment-000001 --set reference=PEC-9 --set master_name="Capt. E. Novak" --set exam_score_bp=88.00 --set granted_on=2027-06-20 --set fee_cents=1500.00
manifestline --db demo.db entity create pilotage_delay --set pilotage_assignment=pilotage_assignment-000001 --set reference=PDL-6 --set delay_minutes=53 --set cause=fog --set reported_on=2027-06-15 --set charge_cents=6100.00
manifestline --db demo.db entity create vessel_traffic_clearance --set pilotage_assignment=pilotage_assignment-000001 --set code=VTC-52 --set channel="Damietta approach channel" --set clearance_minutes=18 --set cleared_on=2027-06-15 --set fee_cents=950.00
manifestline --db demo.db entity create pilot_roster_shift --set pilotage_assignment=pilotage_assignment-000001 --set code=PRS-14 --set pilot_name="Capt. S. Farouk" --set shift_hours=12 --set shift_on=2027-06-15 --set allowance_cents=3800.00
manifestline --db demo.db entity create pilotage_tariff_line --set pilotage_assignment=pilotage_assignment-000001 --set reference=PTL-2027-A --set vessel_class="bulk carrier over 40000 gt" --set rate_cents=52400.00 --set effective_on=2027-01-01 --set gross_tonnage_count=42800
manifestline --db demo.db entity create pilot_incident_report --set pilotage_assignment=pilotage_assignment-000001 --set reference=PIR-3 --set incident_kind=near_miss --set filed_on=2027-06-16 --set damage_cents=0.00 --set witness_count=4
manifestline --db demo.db entity transition pilotage_assignment pilotage_assignment-000001 confirmed
manifestline --db demo.db report run pilotage-pipeline
manifestline --db demo.db report run pilotage-fees-by-port
manifestline --db demo.db report run pilotage-costs
```

## 75. Empty repositioning

Worked empty repositioning records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create empty_repositioning_plan --set reference=ERP-901 --set origin_depot="Alexandria empty park" --set destination_depot="Sokhna depot" --set container_count=240 --set reposition_cents=864000.00 --set start_on=2027-07-01
manifestline --db demo.db entity create empty_container_move --set empty_repositioning_plan=empty_repositioning_plan-000001 --set code=ECM-118 --set equipment_kind=dry --set move_on=2027-07-02 --set haulage_cents=3600.00 --set transit_days=2
manifestline --db demo.db entity create depot_surplus_snapshot --set empty_repositioning_plan=empty_repositioning_plan-000001 --set code=DSS-26 --set depot_name="Alexandria empty park" --set surplus_count=1180 --set recorded_on=2027-06-28 --set storage_cents=59000.00
manifestline --db demo.db entity create repositioning_vessel_slot --set empty_repositioning_plan=empty_repositioning_plan-000001 --set reference=RVS-41 --set vessel_name="MV Levant Express" --set slot_count=180 --set sailing_on=2027-07-05 --set slot_cents=270000.00
manifestline --db demo.db entity create empty_lease_return --set empty_repositioning_plan=empty_repositioning_plan-000001 --set code=ELR-63 --set damage_count=3 --set return_on=2027-07-03 --set repair_cents=1450.00
manifestline --db demo.db entity create container_deficit_forecast --set empty_repositioning_plan=empty_repositioning_plan-000001 --set reference=CDF-2027-W28 --set forecast_week=2027-W28 --set deficit_count=310 --set forecast_on=2027-06-29 --set shortage_cents=124000.00
manifestline --db demo.db entity create repositioning_rail_block --set empty_repositioning_plan=empty_repositioning_plan-000001 --set code=RRB-15 --set train_reference="ENR freight 4471" --set wagon_count=32 --set depart_on=2027-07-04 --set rail_cents=192000.00
manifestline --db demo.db entity create depot_gate_appointment --set empty_repositioning_plan=empty_repositioning_plan-000001 --set reference=DGA-204 --set truck_plate=ALX-4821 --set appointment_on=2027-07-02 --set gate_minutes=22 --set gate_cents=75.00
manifestline --db demo.db entity transition empty_repositioning_plan empty_repositioning_plan-000001 approved
manifestline --db demo.db report run empty-repositioning-pipeline
manifestline --db demo.db report run empty-repositioning-cost-by-origin
manifestline --db demo.db report run empty-repositioning-moves
```

## 76. Pallet pooling

Worked pallet pooling records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create pallet_pool_account --set reference=PPA-1101 --set customer_name="Delta Foods Egypt" --set pallet_kind=euro --set balance_count=1450 --set deposit_cents=217500.00 --set opened_on=2027-07-10
manifestline --db demo.db entity create pallet_issue --set pallet_pool_account=pallet_pool_account-000001 --set code=PIS-318 --set issued_count=420 --set issue_on=2027-07-12 --set issue_cents=18900.00 --set depot_name="6th of October pallet depot"
manifestline --db demo.db entity create pallet_return --set pallet_pool_account=pallet_pool_account-000001 --set reference=PRT-271 --set returned_count=386 --set damaged_count=11 --set return_on=2027-07-20 --set credit_cents=17370.00
manifestline --db demo.db entity create pallet_repair_batch --set pallet_pool_account=pallet_pool_account-000001 --set code=PRB-58 --set repair_count=140 --set board_count=390 --set repaired_on=2027-07-22 --set repair_cents=4620.00
manifestline --db demo.db entity create pallet_loss_claim --set pallet_pool_account=pallet_pool_account-000001 --set reference=PLC-17 --set lost_count=64 --set claim_cents=9600.00 --set raised_on=2027-07-25 --set evidence="gate logs and driver signatures"
manifestline --db demo.db entity create pallet_stocktake --set pallet_pool_account=pallet_pool_account-000001 --set code=PST-9 --set depot_name="6th of October pallet depot" --set counted_count=28420 --set variance_count=37 --set counted_on=2027-07-31 --set stocktake_cents=2400.00
manifestline --db demo.db entity create pallet_hire_invoice_line --set pallet_pool_account=pallet_pool_account-000001 --set reference=PHI-1101-1 --set pallet_count=1450 --set hire_days=31 --set amount_cents=20227.50 --set issued_on=2027-08-01
manifestline --db demo.db entity create pallet_quality_grade --set pallet_pool_account=pallet_pool_account-000001 --set code=PQG-44 --set grade_kind=a_grade --set sample_count=200 --set graded_on=2027-07-18 --set grading_cents=880.00
manifestline --db demo.db entity transition pallet_pool_account pallet_pool_account-000001 active
manifestline --db demo.db report run pallet-pooling-pipeline
manifestline --db demo.db report run pallet-pooling-deposits-by-kind
manifestline --db demo.db report run pallet-pooling-flows
```

## 77. Dangerous goods (dangerous_goods)

Worked dangerous-goods records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create hazmat_consignment --set reference=DG-100 --set hazard_class=flammable --set un_number=UN1203 --set packing_group=II --set net_mass_grams=18400000 --set freight_cents=3650.00 --set load_on=2027-04-06
manifestline --db demo.db entity create dg_classification_review --set hazmat_consignment=hazmat_consignment-000001 --set code=DGC-11 --set substance_name="acetone solution" --set subsidiary_risk="none recorded" --set review_fee_cents=185.00 --set reviewed_on=2027-04-01 --set flashpoint_celsius="-18"
manifestline --db demo.db entity create hazmat_package_check --set hazmat_consignment=hazmat_consignment-000001 --set code=HPC-22 --set package_type=drum --set package_count=48 --set defect_count=2 --set check_fee_cents=124.00 --set checked_on=2027-04-02
manifestline --db demo.db entity create dg_segregation_plan --set hazmat_consignment=hazmat_consignment-000001 --set code=DSP-5 --set stowage_category=b --set separation_metres=6 --set incompatible_count=3 --set planning_cents=98.00 --set planned_on=2027-04-03
manifestline --db demo.db entity create dg_placard_record --set hazmat_consignment=hazmat_consignment-000001 --set code=DPL-8 --set placard_class="class 3" --set placard_count=4 --set label_cents=36.00 --set affixed_on=2027-04-04
manifestline --db demo.db entity create dg_emergency_response --set hazmat_consignment=hazmat_consignment-000001 --set code=DER-3 --set incident_type=leak --set response_minutes=55 --set cleanup_cents=1420.00 --set raised_on=2027-04-07
manifestline --db demo.db entity create dg_competency_record --set hazmat_consignment=hazmat_consignment-000001 --set code=DCT-19 --set trainee_name="L. Farouk" --set course_hours=16 --set score_bp=9200 --set course_cents=275.00 --set assessed_on=2027-03-20
manifestline --db demo.db entity create dg_acceptance_check --set hazmat_consignment=hazmat_consignment-000001 --set code=DAC-41 --set document_count=6 --set discrepancy_count=0 --set acceptance_cents=73.00 --set checked_on=2027-04-05
manifestline --db demo.db entity transition hazmat_consignment hazmat_consignment-000001 accepted
manifestline --db demo.db report run dangerous-goods-pipeline
manifestline --db demo.db report run dangerous-goods-freight-by-hazard-class
manifestline --db demo.db report run dangerous-goods-incident-costs
```

## 78. Customs transit (customs_transit)

Worked customs-transit records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create transit_declaration --set reference=TRN-200 --set procedure=t1 --set office_of_departure="EGALY customs" --set office_of_destination="DEHAM customs" --set duty_at_risk_cents=19200.00 --set time_limit_days=14 --set lodged_on=2027-05-03
manifestline --db demo.db entity create transit_guarantee --set transit_declaration=transit_declaration-000001 --set code=TGR-14 --set guarantor="Nile Surety" --set guarantee_type=comprehensive --set ceiling_cents=90000.00 --set premium_cents=675.00 --set issued_on=2027-05-02
manifestline --db demo.db entity create transit_seal_check --set transit_declaration=transit_declaration-000001 --set code=TSC-31 --set seal_number=SL-90210 --set seal_count=2 --set check_fee_cents=45.00 --set checked_on=2027-05-08
manifestline --db demo.db entity create transit_route_deviation --set transit_declaration=transit_declaration-000001 --set code=TRD-6 --set deviation_type=route_change --set extra_kilometres=118 --set fine_cents=250.00 --set reported_on=2027-05-10
manifestline --db demo.db entity create transit_office_passage --set transit_declaration=transit_declaration-000001 --set code=TOP-47 --set office="PLGDN transit office" --set waiting_minutes=95 --set endorsement_cents=32.00 --set passed_on=2027-05-11
manifestline --db demo.db entity create transit_discharge_record --set transit_declaration=transit_declaration-000001 --set code=TDR-58 --set discharge_office="DEHAM customs" --set package_count=640 --set shortage_count=0 --set handling_cents=158.00 --set discharged_on=2027-05-17
manifestline --db demo.db entity create transit_debt_notice --set transit_declaration=transit_declaration-000001 --set code=TDN-9 --set debtor="principal trader" --set duty_cents=3120.00 --set interest_cents=93.60 --set notice_on=2027-05-24
manifestline --db demo.db entity create transit_escort_order --set transit_declaration=transit_declaration-000001 --set code=TEO-23 --set escort_type=customs --set officer_count=2 --set escort_cents=880.00 --set escort_on=2027-05-09
manifestline --db demo.db entity transition transit_declaration transit_declaration-000001 accepted
manifestline --db demo.db report run customs-transit-pipeline
manifestline --db demo.db report run customs-transit-duty-by-procedure
manifestline --db demo.db report run customs-transit-escort-costs
```

## 79. Free trade zone (free_trade_zone)

Worked free-trade-zone records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ftz_admission --set reference=FTZ-300 --set zone_name="East Port Said FTZ" --set goods_description="consumer electronics" --set package_count=1240 --set customs_value_cents=285000.00 --set storage_cents=960.00 --set admitted_on=2027-06-01
manifestline --db demo.db entity create ftz_manipulation_permit --set ftz_admission=ftz_admission-000001 --set code=FMP-17 --set operation=relabelling --set worker_count=9 --set permit_cents=210.00 --set starts_on=2027-06-05
manifestline --db demo.db entity create ftz_inventory_count --set ftz_admission=ftz_admission-000001 --set code=FIC-44 --set counted_packages=1238 --set variance_packages=2 --set count_fee_cents=340.00 --set counted_on=2027-06-12
manifestline --db demo.db entity create ftz_withdrawal_order --set ftz_admission=ftz_admission-000001 --set code=FWO-62 --set destination=re_export --set package_count=410 --set duty_cents=0.00 --set withdrawal_on=2027-06-20
manifestline --db demo.db entity create ftz_zone_transfer --set ftz_admission=ftz_admission-000001 --set code=FZT-28 --set receiving_zone="Alexandria FTZ" --set vehicle_count=3 --set transfer_cents=1320.00 --set transfer_on=2027-06-22
manifestline --db demo.db entity create ftz_operator_licence --set ftz_admission=ftz_admission-000001 --set code=FOL-5 --set operator_name="Delta Zone Logistics" --set warehouse_sqm=4200 --set licence_cents=4500.00 --set granted_on=2027-01-15 --set expires_on=2028-01-14
manifestline --db demo.db entity create ftz_destruction_record --set ftz_admission=ftz_admission-000001 --set code=FDR-13 --set method=shredding --set package_count=86 --set destruction_cents=575.00 --set destroyed_on=2027-06-25
manifestline --db demo.db entity create ftz_gate_pass --set ftz_admission=ftz_admission-000001 --set code=FGP-91 --set vehicle_plate=PSD-4471 --set gate_fee_cents=18.00 --set pass_on=2027-06-03
manifestline --db demo.db entity transition ftz_admission ftz_admission-000001 admitted
manifestline --db demo.db report run free-trade-zone-pipeline
manifestline --db demo.db report run free-trade-zone-value-by-zone
manifestline --db demo.db report run free-trade-zone-operation-costs
```

## 80. Ballast water (ballast_water)

Worked ballast-water records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ballast_water_plan --set reference=BWP-400 --set vessel_name="MV Nile Star" --set method=d2_treatment --set tank_count=12 --set capacity_cbm=18400 --set plan_cents=2600.00 --set approved_on=2027-07-01
manifestline --db demo.db entity create ballast_treatment_run --set ballast_water_plan=ballast_water_plan-000001 --set code=BTR-36 --set system_type=uv --set volume_cbm=6200 --set energy_kwh=1480 --set treatment_cents=415.00 --set run_on=2027-07-09
manifestline --db demo.db entity create ballast_sampling_record --set ballast_water_plan=ballast_water_plan-000001 --set code=BSR-52 --set tank_name="No.3 port" --set organisms_per_cbm=4 --set sample_fee_cents=289.00 --set sampled_on=2027-07-11
manifestline --db demo.db entity create ballast_discharge_log --set ballast_water_plan=ballast_water_plan-000001 --set code=BDL-67 --set port_name=Alexandria --set volume_cbm=5400 --set discharge_cents=198.00 --set discharged_on=2027-07-12
manifestline --db demo.db entity create ballast_exemption_request --set ballast_water_plan=ballast_water_plan-000001 --set code=BER-8 --set route_name="Alexandria to Limassol" --set risk_score_bp=1250 --set application_cents=640.00 --set submitted_on=2027-07-05
manifestline --db demo.db entity create ballast_tank_inspection --set ballast_water_plan=ballast_water_plan-000001 --set code=BTI-74 --set tank_name=forepeak --set coating_condition=fair --set defect_count=3 --set inspection_cents=527.50 --set inspected_on=2027-07-15
manifestline --db demo.db entity create ballast_record_book_entry --set ballast_water_plan=ballast_water_plan-000001 --set code=BRB-101 --set officer_name="Chief Officer R. Amin" --set entry_count=26 --set admin_cents=24.00 --set entered_on=2027-07-13
manifestline --db demo.db entity create ballast_uptake_record --set ballast_water_plan=ballast_water_plan-000001 --set code=BUR-29 --set port_name="Port Said" --set volume_cbm=7100 --set uptake_cents=163.00 --set uptake_on=2027-07-07
manifestline --db demo.db entity transition ballast_water_plan ballast_water_plan-000001 approved
manifestline --db demo.db report run ballast-water-pipeline
manifestline --db demo.db report run ballast-water-plan-cost-by-method
manifestline --db demo.db report run ballast-water-treatment-costs
```

## 81. Crew change (crew_change)

Worked crew-change records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create crew_change_request --set reference=CCR-500 --set vessel_name="MV Nile Star" --set port_name="Port Said" --set joining_count=7 --set leaving_count=7 --set agency_cents=1840.00 --set change_on=2027-08-14
manifestline --db demo.db entity create crew_visa_application --set crew_change_request=crew_change_request-000001 --set code=CVA-33 --set seafarer_name="J. Santos" --set nationality=PH --set visa_type=transit --set visa_cents=145.00 --set submitted_on=2027-08-02
manifestline --db demo.db entity create crew_travel_order --set crew_change_request=crew_change_request-000001 --set code=CTO-48 --set mode=flight --set passenger_count=7 --set fare_cents=3920.00 --set travel_on=2027-08-13
manifestline --db demo.db entity create crew_medical_certificate --set crew_change_request=crew_change_request-000001 --set code=CMC-21 --set seafarer_name="A. Rahman" --set clinic_name="Harbour Clinic" --set exam_cents=98.00 --set examined_on=2027-08-04 --set expires_on=2029-08-03
manifestline --db demo.db entity create crew_sign_on_record --set crew_change_request=crew_change_request-000001 --set code=CSO-77 --set seafarer_name="M. Okafor" --set rank_name="second engineer" --set advance_cents=600.00 --set signed_on=2027-08-14
manifestline --db demo.db entity create crew_sign_off_record --set crew_change_request=crew_change_request-000001 --set code=CSF-78 --set seafarer_name="P. Novak" --set rank_name="chief officer" --set balance_cents=8450.00 --set signed_off_on=2027-08-14
manifestline --db demo.db entity create crew_handover_note --set crew_change_request=crew_change_request-000001 --set code=CHN-12 --set department=engine --set open_item_count=11 --set briefing_minutes=150 --set handover_cents=0.00 --set briefed_on=2027-08-15
manifestline --db demo.db entity create crew_repatriation_case --set crew_change_request=crew_change_request-000001 --set code=CRC-9 --set reason=medical --set ticket_cents=1185.00 --set hotel_nights=2 --set opened_on=2027-08-16
manifestline --db demo.db entity transition crew_change_request crew_change_request-000001 approved
manifestline --db demo.db report run crew-change-pipeline
manifestline --db demo.db report run crew-change-agency-by-port
manifestline --db demo.db report run crew-change-travel-costs
```

## 82. Defence freight (defence_freight)

Worked defence-freight records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create defence_consignment --set reference=DFC-600 --set cargo_category=vehicles --set classification=restricted --set unit_count=18 --set freight_cents=12400.00 --set move_on=2027-09-06
manifestline --db demo.db entity create defence_movement_order --set defence_consignment=defence_consignment-000001 --set code=DMO-24 --set route_name="depot to embarkation port" --set convoy_vehicles=9 --set movement_cents=4860.00 --set starts_on=2027-09-06
manifestline --db demo.db entity create defence_escort_plan --set defence_consignment=defence_consignment-000001 --set code=DEP-15 --set escort_level=combined --set personnel_count=24 --set escort_cents=3100.00 --set deployed_on=2027-09-06
manifestline --db demo.db entity create defence_security_clearance --set defence_consignment=defence_consignment-000001 --set code=DSC-40 --set holder_name="K. Ibrahim" --set clearance_level=restricted --set vetting_cents=420.00 --set granted_on=2027-08-28
manifestline --db demo.db entity create defence_packing_inspection --set defence_consignment=defence_consignment-000001 --set code=DPI-56 --set standard=mil_std --set crate_count=132 --set defect_count=1 --set inspection_cents=684.00 --set inspected_on=2027-09-03
manifestline --db demo.db entity create defence_route_clearance --set defence_consignment=defence_consignment-000001 --set code=DRC-31 --set bridge_limit_grams=45000000 --set route_kilometres=286 --set survey_cents=975.00 --set surveyed_on=2027-09-01
manifestline --db demo.db entity create defence_custody_transfer --set defence_consignment=defence_consignment-000001 --set code=DCT-63 --set receiving_unit="logistics battalion" --set seal_count=18 --set transfer_cents=126.00 --set transferred_on=2027-09-08
manifestline --db demo.db entity create defence_delivery_receipt --set defence_consignment=defence_consignment-000001 --set code=DDR-70 --set received_units=18 --set shortage_units=0 --set receipt_cents=84.00 --set received_on=2027-09-10
manifestline --db demo.db entity transition defence_consignment defence_consignment-000001 cleared
manifestline --db demo.db report run defence-freight-pipeline
manifestline --db demo.db report run defence-freight-by-category
manifestline --db demo.db report run defence-freight-escort-costs
```

## 83. Marine and allied positions, analytics and checks

The worked records from the inland-waterway through defence-freight
sections feed cross-record positions, network analytics, reconciliation
checks and the marine calculators.

```bash
manifestline --db demo.db service barge-voyage-position barge_voyage-000001
manifestline --db demo.db service short-sea-sailing-position short_sea_sailing-000001
manifestline --db demo.db service ferry-sailing-position ferry_sailing-000001
manifestline --db demo.db service intermodal-journey-position intermodal_journey-000001
manifestline --db demo.db service agency-port-call-position agency_port_call-000001
manifestline --db demo.db service bunker-delivery-position bunker_delivery-000001
manifestline --db demo.db service salvage-case-position salvage_case-000001
manifestline --db demo.db service offshore-supply-run-position offshore_supply_run-000001
manifestline --db demo.db service towage-job-position towage_job-000001
manifestline --db demo.db service pilotage-assignment-position pilotage_assignment-000001
manifestline --db demo.db service empty-repositioning-plan-position empty_repositioning_plan-000001
manifestline --db demo.db service pallet-pool-account-position pallet_pool_account-000001
manifestline --db demo.db service hazmat-consignment-position hazmat_consignment-000001
manifestline --db demo.db service transit-declaration-position transit_declaration-000001
manifestline --db demo.db service ftz-admission-position ftz_admission-000001
manifestline --db demo.db service ballast-water-plan-position ballast_water_plan-000001
manifestline --db demo.db service crew-change-request-position crew_change_request-000001
manifestline --db demo.db service defence-consignment-position defence_consignment-000001
manifestline --db demo.db analytics inland-waterway-health
manifestline --db demo.db analytics short-sea-network-health
manifestline --db demo.db analytics ferry-network-health
manifestline --db demo.db analytics intermodal-network-health
manifestline --db demo.db analytics ship-agency-health
manifestline --db demo.db analytics bunkering-health
manifestline --db demo.db analytics marine-salvage-health
manifestline --db demo.db analytics offshore-supply-health
manifestline --db demo.db analytics towage-health
manifestline --db demo.db analytics pilotage-health
manifestline --db demo.db analytics empty-repositioning-health
manifestline --db demo.db analytics pallet-pooling-health
manifestline --db demo.db analytics dangerous-goods-health
manifestline --db demo.db analytics customs-transit-health
manifestline --db demo.db analytics free-trade-zone-health
manifestline --db demo.db analytics ballast-water-health
manifestline --db demo.db analytics crew-change-health
manifestline --db demo.db analytics defence-freight-health
manifestline --db demo.db check list
manifestline --db demo.db calc run barge-tonne-km --set tonnes=1200 --set kilometres=340 --set rate_cents=2 --set lock_cents=45000
manifestline --db demo.db calc run short-sea-slot --set slots=40 --set base_cents=125000 --set bunker_bp=350 --set peak_bp=500
manifestline --db demo.db calc run ro-ro-lane-metres --set vehicles=18 --set length_mm=12500 --set gap_mm=600
```

## 84. Cement and aggregates (cement_aggregates)

Worked cement-aggregates records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cement_consignment --set reference=CCA-710 --set material=ready_mix --set grade=c30 --set load_grams=28400000 --set freight_cents=9650.00 --set pour_on=2027-10-06
manifestline --db demo.db entity create cement_silo_allocation --set cement_consignment=cement_consignment-000001 --set code=CSA-18 --set silo_name="silo four" --set capacity_grams=90000000 --set allocated_grams=42000000 --set handling_cents=1875.00 --set allocated_on=2027-10-04
manifestline --db demo.db entity create aggregate_quarry_dispatch --set cement_consignment=cement_consignment-000001 --set code=AQD-42 --set quarry_name="north quarry" --set stone_size_mm=20 --set truck_count=14 --set dispatch_cents=6420.00 --set dispatch_on=2027-10-05
manifestline --db demo.db entity create cement_mixer_rotation --set cement_consignment=cement_consignment-000001 --set code=CMR-09 --set mix_type=high_strength --set mixer_count=6 --set rotation_minutes=95 --set hire_cents=3480.00 --set rotation_on=2027-10-06
manifestline --db demo.db entity create aggregate_quality_test --set cement_consignment=cement_consignment-000001 --set code=AQT-77 --set test_type=compressive --set sample_grams=15000 --set result_bp=9650 --set test_cents=524.00 --set tested_on=2027-10-07
manifestline --db demo.db entity create cement_bagging_run --set cement_consignment=cement_consignment-000001 --set code=CBR-31 --set bag_count=2400 --set bag_weight_grams=25000 --set pallet_count=48 --set bagging_cents=2760.00 --set bagged_on=2027-10-08
manifestline --db demo.db entity create aggregate_weighbridge_ticket --set cement_consignment=cement_consignment-000001 --set code=AWT-55 --set vehicle_plate=TRK-4821 --set gross_grams=44000000 --set tare_grams=13800000 --set weighing_cents=96.00 --set weighed_on=2027-10-05
manifestline --db demo.db entity create cement_pour_schedule --set cement_consignment=cement_consignment-000001 --set code=CPS-26 --set site_name="riverside tower" --set pump_count=2 --set pour_cubic_metres=186 --set pour_cents=12950.00 --set pour_starts_on=2027-10-09
manifestline --db demo.db entity transition cement_consignment cement_consignment-000001 batched
manifestline --db demo.db report run cement-aggregates-pipeline
manifestline --db demo.db report run cement-aggregates-by-material
manifestline --db demo.db report run cement-aggregates-silo-costs
```

## 85. Film production (film_production)

Worked film-production records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create film_shipment --set reference=FLM-320 --set department=camera --set case_count=34 --set freight_cents=11850.00 --set call_on=2027-11-02
manifestline --db demo.db entity create film_camera_package --set film_shipment=film_shipment-000001 --set code=FCP-12 --set camera_body="ARRI Alexa 35" --set format=digital --set lens_count=9 --set rental_cents=8450.00 --set checkout_on=2027-11-02
manifestline --db demo.db entity create film_location_permit --set film_shipment=film_shipment-000001 --set code=FLP-48 --set location_name="harbourfront square" --set jurisdiction="city council" --set crew_count=86 --set permit_cents=2650.00 --set valid_from=2027-11-04
manifestline --db demo.db entity create film_costume_rail --set film_shipment=film_shipment-000001 --set code=FCR-27 --set period=period --set garment_count=142 --set rail_length_mm=4200 --set laundry_cents=738.00 --set fitted_on=2027-11-01
manifestline --db demo.db entity create film_generator_hire --set film_shipment=film_shipment-000001 --set code=FGH-63 --set output_kw=120 --set cable_length_mm=85000 --set hire_cents=3920.00 --set delivered_on=2027-11-03
manifestline --db demo.db entity create film_stunt_rigging --set film_shipment=film_shipment-000001 --set code=FSR-19 --set rig_type=wire --set performer_count=5 --set rigging_cents=5175.00 --set rehearsal_on=2027-11-05
manifestline --db demo.db entity create film_dailies_transfer --set film_shipment=film_shipment-000001 --set code=FDT-84 --set codec=raw --set card_count=18 --set transfer_minutes=240 --set transfer_cents=456.00 --set recorded_on=2027-11-06
manifestline --db demo.db entity create film_set_catering_run --set film_shipment=film_shipment-000001 --set code=FSC-36 --set meal_type=lunch --set meal_count=118 --set dietary_count=23 --set catering_cents=2945.00 --set service_on=2027-11-06
manifestline --db demo.db entity transition film_shipment film_shipment-000001 packed
manifestline --db demo.db report run film-production-pipeline
manifestline --db demo.db report run film-production-by-department
manifestline --db demo.db report run film-production-camera-costs
```

## 86. Sports event (sports_event)

Worked sports-event records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create sports_event_consignment --set reference=SPT-540 --set discipline=athletics --set crate_count=58 --set freight_cents=13420.00 --set event_on=2027-08-15
manifestline --db demo.db entity create sports_timing_system --set sports_event_consignment=sports_event_consignment-000001 --set code=STS-21 --set system_type=photo_finish --set lane_count=9 --set sensor_count=36 --set timing_cents=6920.00 --set installed_on=2027-08-14
manifestline --db demo.db entity create sports_broadcast_compound --set sports_event_consignment=sports_event_consignment-000001 --set code=SBC-44 --set camera_positions=27 --set cable_length_mm=240000 --set compound_cents=9180.00 --set build_on=2027-08-12
manifestline --db demo.db entity create sports_anti_doping_kit --set sports_event_consignment=sports_event_consignment-000001 --set code=SAD-68 --set sample_type=both --set sample_count=42 --set kit_weight_grams=18500 --set courier_cents=674.00 --set collected_on=2027-08-15
manifestline --db demo.db entity create sports_medal_ceremony --set sports_event_consignment=sports_event_consignment-000001 --set code=SMC-15 --set medal_count=36 --set podium_width_mm=3600 --set ceremony_cents=1585.00 --set ceremony_on=2027-08-16
manifestline --db demo.db entity create sports_ticket_scanner_batch --set sports_event_consignment=sports_event_consignment-000001 --set code=STB-73 --set scanner_count=84 --set gate_count=12 --set scanner_cents=4410.00 --set deployed_on=2027-08-15
manifestline --db demo.db entity create sports_pitch_preparation --set sports_event_consignment=sports_event_consignment-000001 --set code=SPP-29 --set surface=hybrid --set grass_height_mm=24 --set line_count=18 --set preparation_cents=2290.00 --set prepared_on=2027-08-14
manifestline --db demo.db entity create sports_athlete_transport --set sports_event_consignment=sports_event_consignment-000001 --set code=SAT-57 --set route_name="village to stadium" --set athlete_count=64 --set vehicle_count=4 --set transport_cents=3180.00 --set departs_on=2027-08-15
manifestline --db demo.db entity transition sports_event_consignment sports_event_consignment-000001 packed
manifestline --db demo.db report run sports-event-pipeline
manifestline --db demo.db report run sports-event-by-discipline
manifestline --db demo.db report run sports-event-timing-costs
```

## 87. Orchestra touring (orchestra_touring)

Worked orchestra-touring records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create orchestra_tour_consignment --set reference=ORC-260 --set ensemble=full_orchestra --set case_count=96 --set freight_cents=15280.00 --set tour_on=2027-09-19
manifestline --db demo.db entity create orchestra_instrument_case --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=OIC-33 --set instrument="double bass" --set case_weight_grams=28500 --set case_length_mm=1950 --set handling_cents=864.00 --set packed_on=2027-09-18
manifestline --db demo.db entity create orchestra_stage_riser --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=OSR-47 --set riser_count=18 --set riser_height_mm=400 --set hire_cents=1965.00 --set assembled_on=2027-09-19
manifestline --db demo.db entity create orchestra_sheet_music_set --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=OSM-81 --set work_title="Symphony No. 9" --set part_count=64 --set page_count=1120 --set printing_cents=583.00 --set distributed_on=2027-09-18
manifestline --db demo.db entity create orchestra_acoustic_shell --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=OAS-25 --set panel_count=14 --set panel_height_mm=6200 --set install_cents=4280.00 --set installed_on=2027-09-19
manifestline --db demo.db entity create orchestra_musician_transfer --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=OMT-59 --set hotel_name="grand hotel" --set musician_count=78 --set coach_count=2 --set transfer_cents=2740.00 --set departs_on=2027-09-19
manifestline --db demo.db entity create orchestra_rehearsal_booking --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=ORB-16 --set hall_name="concert hall" --set session=dress --set chair_count=92 --set hall_cents=3150.00 --set rehearsal_on=2027-09-19
manifestline --db demo.db entity create orchestra_tuning_service --set orchestra_tour_consignment=orchestra_tour_consignment-000001 --set code=OTS-70 --set technician="M. Alvarez" --set piano_count=2 --set deviation_bp=35 --set tuning_cents=420.00 --set tuned_on=2027-09-19
manifestline --db demo.db entity transition orchestra_tour_consignment orchestra_tour_consignment-000001 packed
manifestline --db demo.db report run orchestra-touring-pipeline
manifestline --db demo.db report run orchestra-touring-by-ensemble
manifestline --db demo.db report run orchestra-touring-instrument-costs
```

## 88. Motorsport logistics (motorsport_logistics)

Worked motorsport-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create motorsport_consignment --set reference=MSP-410 --set series=endurance --set cargo_kind=race_car --set crate_count=26 --set freight_cents=98400.00 --set ship_on=2027-06-14
manifestline --db demo.db entity create motorsport_carnet --set motorsport_consignment=motorsport_consignment-000001 --set code=MCA-18 --set issuing_chamber="motorsport federation office" --set vehicle_count=4 --set border_crossings=6 --set guarantee_cents=25000.00 --set valid_until=2027-12-31
manifestline --db demo.db entity create motorsport_tyre_set --set motorsport_consignment=motorsport_consignment-000001 --set code=MTY-72 --set compound=medium --set set_count=14 --set tread_depth_mm=7 --set tyre_cents=19600.00 --set fitted_on=2027-06-18
manifestline --db demo.db entity create motorsport_pit_kit --set motorsport_consignment=motorsport_consignment-000001 --set code=MPK-33 --set kit_kind=pit_wall --set case_count=18 --set case_weight_grams=1240000 --set kit_cents=8450.00 --set packed_on=2027-06-13
manifestline --db demo.db entity create motorsport_fuel_rig --set motorsport_consignment=motorsport_consignment-000001 --set code=MFR-09 --set fuel_grade=race_102 --set drum_count=12 --set litres_count=2400 --set ullage_bp=450 --set rig_cents=6720.00 --set filled_on=2027-06-15
manifestline --db demo.db entity create motorsport_spares_case --set motorsport_consignment=motorsport_consignment-000001 --set code=MSC-54 --set part_family=gearbox --set part_count=9 --set case_weight_grams=386000 --set case_cents=11250.00 --set dispatched_on=2027-06-14
manifestline --db demo.db entity create motorsport_catering_load --set motorsport_consignment=motorsport_consignment-000001 --set code=MCL-21 --set service_style=hospitality --set covers_count=180 --set coolbox_count=16 --set catering_cents=4380.00 --set service_on=2027-06-19
manifestline --db demo.db entity create motorsport_return_leg --set motorsport_consignment=motorsport_consignment-000001 --set code=MRL-47 --set return_mode=air --set pallet_count=22 --set damage_count=0 --set return_cents=72100.00 --set departs_on=2027-06-22
manifestline --db demo.db entity transition motorsport_consignment motorsport_consignment-000001 packed
manifestline --db demo.db report run motorsport-logistics-pipeline
manifestline --db demo.db report run motorsport-logistics-by-series
manifestline --db demo.db report run motorsport-logistics-tyre-costs
```

## 89. Satellite freight (satellite_freight)

Worked satellite-freight records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create satellite_consignment --set reference=SAT-220 --set mission_class=leo --set payload_kind=satellite --set module_count=3 --set freight_cents=486000.00 --set ship_on=2027-10-04
manifestline --db demo.db entity create satellite_cleanroom_pack --set satellite_consignment=satellite_consignment-000001 --set code=SCP-11 --set cleanliness=iso6 --set bag_count=5 --set humidity_bp=3200 --set pack_cents=9150.00 --set sealed_on=2027-10-02
manifestline --db demo.db entity create satellite_shock_logger --set satellite_consignment=satellite_consignment-000001 --set code=SSL-28 --set logger_position="base ring aft face" --set sample_count=86400 --set alarm_count=2 --set logger_cents=1840.00 --set armed_on=2027-10-03
manifestline --db demo.db entity create satellite_propellant_drum --set satellite_consignment=satellite_consignment-000001 --set code=SPD-36 --set propellant=xenon --set drum_count=2 --set drum_weight_grams=84000 --set propellant_cents=33750.00 --set certified_on=2027-09-27
manifestline --db demo.db entity create satellite_ground_kit --set satellite_consignment=satellite_consignment-000001 --set code=SGK-44 --set kit_kind=antenna --set antenna_diameter_mm=7400 --set crate_count=7 --set kit_cents=26800.00 --set installed_on=2027-10-11
manifestline --db demo.db entity create satellite_launch_slot --set satellite_consignment=satellite_consignment-000001 --set code=SLS-63 --set vehicle=rideshare --set mass_grams=485000 --set fairing_diameter_mm=2600 --set slot_cents=195000.00 --set launch_on=2027-11-18
manifestline --db demo.db entity create satellite_thermal_cover --set satellite_consignment=satellite_consignment-000001 --set code=STC-17 --set material=mli --set panel_count=24 --set thickness_mm=12 --set cover_cents=12600.00 --set fitted_on=2027-09-30
manifestline --db demo.db entity create satellite_recovery_plan --set satellite_consignment=satellite_consignment-000001 --set code=SRP-52 --set scenario=transport_accident --set crew_count=9 --set response_minutes=45 --set plan_cents=3900.00 --set exercised_on=2027-09-24
manifestline --db demo.db entity transition satellite_consignment satellite_consignment-000001 cleanroom_packed
manifestline --db demo.db report run satellite-freight-pipeline
manifestline --db demo.db report run satellite-freight-by-mission-class
manifestline --db demo.db report run satellite-freight-launch-slot-costs
```

## 90. Battery logistics (battery_logistics)

Worked battery-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create traction_battery_consignment --set reference=BAT-530 --set chemistry=lfp --set form_factor=pack --set unit_count=48 --set freight_cents=12400.00 --set ship_on=2027-08-09
manifestline --db demo.db entity create traction_battery_soc_check --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BSC-14 --set pack_count=48 --set target_soc_bp=3000 --set measured_soc_bp=2840 --set check_cents=960.00 --set measured_on=2027-08-07
manifestline --db demo.db entity create traction_battery_thermal_case --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BTC-29 --set case_kind=steel --set insulation_mm=40 --set vent_count=4 --set case_cents=3150.00 --set packed_on=2027-08-08
manifestline --db demo.db entity create traction_battery_quarantine --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BTQ-08 --set damage_kind=swelling --set quarantined_units=3 --set sensor_count=6 --set quarantine_cents=1420.00 --set isolated_on=2027-08-06
manifestline --db demo.db entity create traction_battery_recycling_batch --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BRC-41 --set recycler_name="North Loop Recycling" --set batch_weight_grams=2850000 --set recovery_bp=9200 --set recycling_cents=4280.00 --set collected_on=2027-08-16
manifestline --db demo.db entity create traction_battery_second_life --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BSL-66 --set grade=b --set module_count=36 --set capacity_bp=7800 --set assessment_cents=2160.00 --set tested_on=2027-08-12
manifestline --db demo.db entity create traction_battery_fire_kit --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BFK-19 --set agent=vermiculite --set canister_count=8 --set blanket_length_mm=3000 --set kit_cents=880.00 --set inspected_on=2027-08-05
manifestline --db demo.db entity create traction_battery_return_shipment --set traction_battery_consignment=traction_battery_consignment-000001 --set code=BRS-73 --set return_reason=warranty --set pallet_count=6 --set refund_bp=6500 --set return_cents=2640.00 --set collected_on=2027-08-20
manifestline --db demo.db entity transition traction_battery_consignment traction_battery_consignment-000001 inspected
manifestline --db demo.db report run battery-logistics-pipeline
manifestline --db demo.db report run battery-logistics-by-chemistry
manifestline --db demo.db report run battery-logistics-second-life-costs
```

## 91. Hydrogen logistics (hydrogen_logistics)

Worked hydrogen-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create hydrogen_consignment --set reference=HYD-610 --set carrier_form=compressed_gas --set end_use=refuelling --set vessel_count=18 --set freight_cents=18600.00 --set ship_on=2027-07-12
manifestline --db demo.db entity create hydrogen_tube_trailer_inspection --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HTT-23 --set tube_count=9 --set wall_thickness_mm=18 --set defect_count=1 --set inspection_cents=1740.00 --set inspected_on=2027-07-08
manifestline --db demo.db entity create hydrogen_liquefaction_batch --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HLB-31 --set feed_grams=4200000 --set boiloff_bp=35 --set tank_count=2 --set liquefaction_cents=6930.00 --set liquefied_on=2027-07-10
manifestline --db demo.db entity create hydrogen_refuelling_delivery --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HRD-48 --set station_name="Harbour Road refuelling station" --set dispensed_grams=380000 --set hose_count=2 --set delivery_cents=1290.00 --set delivered_on=2027-07-13
manifestline --db demo.db entity create hydrogen_leak_test --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HLT-57 --set method=helium_sniffer --set joint_count=42 --set leak_rate_bp=2 --set test_cents=860.00 --set tested_on=2027-07-09
manifestline --db demo.db entity create hydrogen_boiloff_record --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HBR-16 --set vented_grams=12500 --set recovery_bp=8800 --set vent_count=3 --set handling_cents=410.00 --set recorded_on=2027-07-14
manifestline --db demo.db entity create hydrogen_cylinder_bundle --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HCB-84 --set valve_kind=cga350 --set cylinder_count=16 --set bundle_weight_grams=960000 --set bundle_cents=2380.00 --set filled_on=2027-07-11
manifestline --db demo.db entity create hydrogen_purity_certificate --set hydrogen_consignment=hydrogen_consignment-000001 --set code=HPC-39 --set grade=fuel_cell --set sample_count=4 --set impurity_bp=5 --set certificate_cents=620.00 --set sampled_on=2027-07-09
manifestline --db demo.db entity transition hydrogen_consignment hydrogen_consignment-000001 filled
manifestline --db demo.db report run hydrogen-logistics-pipeline
manifestline --db demo.db report run hydrogen-logistics-by-carrier-form
manifestline --db demo.db report run hydrogen-logistics-bundle-costs
```

## 92. Carbon capture (carbon_capture)

Worked carbon-capture records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create co2_capture_consignment --set reference=CC-410 --set source_type=post_combustion --set capture_medium=amine --set shipment_grams=18400000 --set freight_cents=9650.00 --set load_on=2027-10-04
manifestline --db demo.db entity create co2_pipeline_booking --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CPB-18 --set pipeline_name="north trunk line" --set inlet_purity_bp=9850 --set booked_grams=17500000 --set booking_cents=4120.00 --set window_on=2027-10-05
manifestline --db demo.db entity create co2_purity_assay --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CPA-27 --set assay_method=chromatography --set impurity_count=3 --set assay_cents=284.00 --set sampled_on=2027-10-03
manifestline --db demo.db entity create co2_storage_injection --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CSI-09 --set well_name="saline aquifer well 4" --set well_depth_mm=2450000 --set injected_grams=17900000 --set injection_cents=5380.00 --set injected_on=2027-10-09
manifestline --db demo.db entity create co2_monitoring_survey --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CMS-33 --set survey_type=seismic --set sensor_count=240 --set plume_radius_mm=1850000 --set survey_cents=1275.00 --set surveyed_on=2027-10-12
manifestline --db demo.db entity create co2_credit_issuance --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CCI-51 --set registry_name="voluntary carbon registry" --set credit_count=18400 --set vintage_year=2027 --set issuance_cents=692.00 --set issued_on=2027-11-02
manifestline --db demo.db entity create co2_leak_response --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CLR-06 --set severity=minor --set vented_grams=42000 --set response_cents=913.00 --set detected_on=2027-10-07
manifestline --db demo.db entity create co2_compressor_service --set co2_capture_consignment=co2_capture_consignment-000001 --set code=CCS-44 --set compressor_tag="booster compressor B2" --set downtime_hours=36 --set seal_kit_count=4 --set service_cents=1568.00 --set serviced_on=2027-10-15
manifestline --db demo.db entity transition co2_capture_consignment co2_capture_consignment-000001 loaded
manifestline --db demo.db report run carbon-capture-pipeline
manifestline --db demo.db report run carbon-capture-by-source
manifestline --db demo.db report run carbon-capture-injection-costs
```

## 93. Hospital equipment (hospital_equipment)

Worked hospital-equipment records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create hospital_equipment_consignment --set reference=HE-720 --set equipment_category=imaging --set priority=urgent --set unit_count=6 --set freight_cents=12450.00 --set delivery_on=2027-09-14
manifestline --db demo.db entity create hospital_installation_plan --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HIP-21 --set ward_name="radiology suite 2" --set engineer_count=5 --set installation_cents=6840.00 --set install_on=2027-09-16
manifestline --db demo.db entity create hospital_sterilisation_cycle --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HSC-88 --set method=autoclave --set load_count=42 --set sterilisation_cents=193.00 --set cycle_on=2027-09-17
manifestline --db demo.db entity create hospital_calibration_record --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HCR-37 --set device_tag="patient monitor PM-114" --set tolerance_bp=150 --set calibration_cents=427.00 --set calibrated_on=2027-09-18
manifestline --db demo.db entity create hospital_maintenance_contract --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HMC-12 --set provider_name="MedServe engineering" --set cover_level=comprehensive --set visit_count=24 --set contract_cents=18900.00 --set starts_on=2027-10-01
manifestline --db demo.db entity create hospital_loan_unit --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HLU-59 --set borrowing_ward="intensive care unit" --set loan_days=21 --set deposit_cents=2500.00 --set loaned_on=2027-09-20
manifestline --db demo.db entity create hospital_decommissioning --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HDC-30 --set disposal_route=resale --set asset_count=11 --set recovered_cents=3175.00 --set removed_on=2027-09-25
manifestline --db demo.db entity create hospital_acceptance_test --set hospital_equipment_consignment=hospital_equipment_consignment-000001 --set code=HAT-64 --set test_standard=iec60601 --set fault_count=2 --set test_cents=958.00 --set tested_on=2027-09-15
manifestline --db demo.db entity transition hospital_equipment_consignment hospital_equipment_consignment-000001 dispatched
manifestline --db demo.db report run hospital-equipment-pipeline
manifestline --db demo.db report run hospital-equipment-by-category
manifestline --db demo.db report run hospital-equipment-contract-costs
```

## 94. Laboratory samples (laboratory_samples)

Worked laboratory-samples records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create lab_sample_consignment --set reference=LS-315 --set sample_type=blood --set hazard_class=biohazard --set vial_count=480 --set freight_cents=2860.00 --set dispatch_on=2027-08-23
manifestline --db demo.db entity create lab_accession_record --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LAR-41 --set bench_name="haematology bench 3" --set aliquot_count=960 --set accession_cents=374.00 --set accessioned_on=2027-08-24
manifestline --db demo.db entity create lab_assay_run --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LAS-77 --set assay_type=pcr --set replicate_count=384 --set assay_cents=5126.00 --set run_on=2027-08-25
manifestline --db demo.db entity create lab_cold_chain_log --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LCL-19 --set logger_tag="temperature logger T-08" --set excursion_minutes=0 --set cold_chain_cents=128.00 --set logged_on=2027-08-24
manifestline --db demo.db entity create lab_reagent_lot --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LRL-52 --set reagent_name="extraction buffer kit" --set lot_grams=12500 --set reagent_cents=2439.00 --set expires_on=2028-02-29
manifestline --db demo.db entity create lab_custody_handover --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LCH-26 --set courier_name="Northgate medical couriers" --set seal_count=8 --set handover_cents=219.00 --set handed_on=2027-08-23
manifestline --db demo.db entity create lab_retention_disposal --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LRD-68 --set disposal_method=incineration --set retained_days=90 --set disposal_cents=461.00 --set disposed_on=2027-11-22
manifestline --db demo.db entity create lab_result_report --set lab_sample_consignment=lab_sample_consignment-000001 --set code=LRR-93 --set reporting_scientist="Dr. L. Haddad" --set finding_count=17 --set report_cents=685.00 --set issued_on=2027-08-27
manifestline --db demo.db entity transition lab_sample_consignment lab_sample_consignment-000001 collected
manifestline --db demo.db report run laboratory-samples-pipeline
manifestline --db demo.db report run laboratory-samples-by-type
manifestline --db demo.db report run laboratory-samples-assay-costs
```

## 95. Retail seasonal (retail_seasonal)

Worked retail-seasonal records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create seasonal_retail_consignment --set reference=SR-540 --set season=christmas --set channel=stores --set carton_count=3200 --set freight_cents=17300.00 --set launch_on=2027-11-15
manifestline --db demo.db entity create seasonal_store_allocation --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SSA-14 --set region_name="northern region" --set allocated_cartons=840 --set allocation_cents=2960.00 --set allocated_on=2027-10-20
manifestline --db demo.db entity create seasonal_display_unit --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SDU-38 --set display_type=gondola_end --set store_count=126 --set display_cents=4410.00 --set installed_on=2027-11-10
manifestline --db demo.db entity create seasonal_markdown_plan --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SMP-47 --set trigger=end_of_season --set markdown_bp=4000 --set markdown_cents=9180.00 --set starts_on=2027-12-27
manifestline --db demo.db entity create seasonal_pop_up_site --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SPS-22 --set site_name="harbour market hall" --set trading_days=38 --set rent_cents=12500.00 --set opens_on=2027-11-20
manifestline --db demo.db entity create seasonal_returns_batch --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SRB-71 --set return_reason=unsold --set returned_units=1950 --set handling_cents=1834.00 --set returned_on=2028-01-12
manifestline --db demo.db entity create seasonal_staffing_rota --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SSR-85 --set store_name="city centre flagship" --set seasonal_hires=34 --set training_hours=272 --set rota_cents=7640.00 --set starts_on=2027-11-01
manifestline --db demo.db entity create seasonal_packaging_run --set seasonal_retail_consignment=seasonal_retail_consignment-000001 --set code=SPR-60 --set pack_format=gift_set --set pack_count=48000 --set packaging_cents=5296.00 --set packed_on=2027-10-28
manifestline --db demo.db entity transition seasonal_retail_consignment seasonal_retail_consignment-000001 produced
manifestline --db demo.db report run retail-seasonal-pipeline
manifestline --db demo.db report run retail-seasonal-by-season
manifestline --db demo.db report run retail-seasonal-display-costs
```

## 96. Yacht transport (yacht_transport)

Worked yacht-transport records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create yacht_shipment --set reference=YT-410 --set vessel_type=motor_yacht --set hull_material=grp --set length_mm=18400 --set beam_mm=5200 --set displacement_grams=28500000 --set freight_cents=38500.00 --set sail_on=2027-10-04
manifestline --db demo.db entity create yacht_cradle_plan --set yacht_shipment=yacht_shipment-000001 --set code=YCP-18 --set cradle_type=steel_frame --set support_count=8 --set pad_count=24 --set cradle_cents=6400.00 --set fitted_on=2027-10-01
manifestline --db demo.db entity create yacht_rigging_plan --set yacht_shipment=yacht_shipment-000001 --set code=YRP-07 --set rig_scope=full_rig --set mast_length_mm=24300 --set spar_count=6 --set rigging_cents=4850.00 --set dismantled_on=2027-09-29
manifestline --db demo.db entity create yacht_marine_survey --set yacht_shipment=yacht_shipment-000001 --set code=YMS-33 --set survey_scope=full_condition --set defect_count=3 --set moisture_bp=1240 --set survey_cents=1950.00 --set surveyed_on=2027-09-25
manifestline --db demo.db entity create yacht_customs_entry --set yacht_shipment=yacht_shipment-000001 --set code=YCE-52 --set regime=temporary_admission --set declared_value_cents=920000.00 --set duty_bp=0 --set entry_cents=880.00 --set lodged_on=2027-10-02
manifestline --db demo.db entity create yacht_berth_booking --set yacht_shipment=yacht_shipment-000001 --set code=YBB-21 --set marina_name="Port Adriano" --set berth_length_mm=20000 --set shore_power_amps=63 --set berth_cents=1425.00 --set arrives_on=2027-10-18
manifestline --db demo.db entity create yacht_crew_delivery --set yacht_shipment=yacht_shipment-000001 --set code=YCD-09 --set skipper_name="M. Alvarez" --set crew_count=3 --set passage_days=6 --set delivery_cents=7200.00 --set departs_on=2027-10-12
manifestline --db demo.db entity create yacht_handover_inspection --set yacht_shipment=yacht_shipment-000001 --set code=YHI-44 --set condition=minor_wear --set snag_count=5 --set fuel_bp=7800 --set handover_cents=360.00 --set inspected_on=2027-10-19
manifestline --db demo.db entity transition yacht_shipment yacht_shipment-000001 prepared
manifestline --db demo.db report run yacht-transport-pipeline
manifestline --db demo.db report run yacht-transport-by-vessel-type
manifestline --db demo.db report run yacht-transport-cradle-costs
```

## 97. Aircraft engines (aircraft_engines)

Worked aircraft-engine records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create aero_engine_consignment --set reference=AE-720 --set engine_family=turbofan --set thrust_class=narrowbody --set module_count=5 --set dry_weight_grams=2400000 --set freight_cents=27500.00 --set ships_on=2027-11-08
manifestline --db demo.db entity create aero_engine_stand_allocation --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AES-14 --set stand_type=transport_stand --set stand_weight_grams=1450000 --set caster_count=4 --set stand_cents=3900.00 --set allocated_on=2027-11-03
manifestline --db demo.db entity create aero_engine_borescope_report --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AEB-28 --set inspection_stage=pre_dispatch --set blade_defect_count=2 --set ports_inspected=18 --set borescope_cents=2650.00 --set scoped_on=2027-11-01
manifestline --db demo.db entity create aero_engine_preservation_record --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AEP-61 --set method=oil_inhibition --set humidity_bp=3200 --set desiccant_bags=40 --set preservation_cents=1180.00 --set preserved_on=2027-11-05
manifestline --db demo.db entity create aero_engine_export_clearance --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AEC-37 --set control_regime=dual_use --set licence_valid_days=365 --set screening_hits=0 --set clearance_cents=940.00 --set licensed_on=2027-10-27
manifestline --db demo.db entity create aero_engine_shock_monitor --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AEM-83 --set device_type=shock_tilt --set tilt_threshold_bp=4500 --set battery_bp=9600 --set monitor_cents=475.00 --set fitted_on=2027-11-07
manifestline --db demo.db entity create aero_engine_test_cell_slot --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AET-19 --set test_type=acceptance --set run_minutes=95 --set fuel_burn_grams=1850000 --set test_cents=12400.00 --set tested_on=2027-11-15
manifestline --db demo.db entity create aero_engine_release_note --set aero_engine_consignment=aero_engine_consignment-000001 --set code=AER-46 --set release_form=dual_release --set certifying_staff="J. Okafor" --set page_count=12 --set release_cents=285.00 --set issued_on=2027-11-16
manifestline --db demo.db entity transition aero_engine_consignment aero_engine_consignment-000001 prepared
manifestline --db demo.db report run aircraft-engines-pipeline
manifestline --db demo.db report run aircraft-engines-by-family
manifestline --db demo.db report run aircraft-engines-stand-costs
```

## 98. Crane hire (crane_hire)

Worked crane-hire records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create crane_hire_booking --set reference=CH-305 --set crane_class=mobile --set capacity_grams=130000000 --set boom_length_mm=60000 --set hire_cents=48500.00 --set starts_on=2027-12-06
manifestline --db demo.db entity create crane_hire_site_assessment --set crane_hire_booking=crane_hire_booking-000001 --set code=CHS-22 --set access_route="north gate, hardstanding B" --set ground_pressure_kpa=180 --set overhead_obstructions=2 --set assessment_cents=1650.00 --set surveyed_on=2027-11-29
manifestline --db demo.db entity create crane_hire_operator_assignment --set crane_hire_booking=crane_hire_booking-000001 --set code=CHO-58 --set operator_name="D. Murphy" --set licence_class=cpcs_blue --set shift_hours=10 --set operator_cents=685.00 --set shift_on=2027-12-06
manifestline --db demo.db entity create crane_hire_ground_check --set crane_hire_booking=crane_hire_booking-000001 --set code=CHG-31 --set mat_type=steel_plate --set mat_count=6 --set settlement_mm=4 --set ground_cents=920.00 --set checked_on=2027-12-03
manifestline --db demo.db entity create crane_hire_rigging_kit --set crane_hire_booking=crane_hire_booking-000001 --set code=CHR-74 --set sling_type=chain --set sling_count=4 --set rated_load_grams=20000000 --set rigging_cents=540.00 --set issued_on=2027-12-06
manifestline --db demo.db entity create crane_hire_exclusion_zone --set crane_hire_booking=crane_hire_booking-000001 --set code=CHZ-17 --set zone_radius_mm=35000 --set barrier_count=42 --set marshal_count=3 --set zone_cents=385.00 --set marked_on=2027-12-06
manifestline --db demo.db entity create crane_hire_wind_watch --set crane_hire_booking=crane_hire_booking-000001 --set code=CHW-40 --set anemometer_height_mm=52000 --set gust_limit_kmh=38 --set peak_gust_kmh=29 --set watch_cents=240.00 --set watched_on=2027-12-06
manifestline --db demo.db entity create crane_hire_offhire_record --set crane_hire_booking=crane_hire_booking-000001 --set code=CHD-66 --set damage_items=1 --set fuel_bp=6400 --set overtime_hours=3 --set offhire_cents=1275.00 --set returned_on=2027-12-11
manifestline --db demo.db entity transition crane_hire_booking crane_hire_booking-000001 quoted
manifestline --db demo.db report run crane-hire-pipeline
manifestline --db demo.db report run crane-hire-by-class
manifestline --db demo.db report run crane-hire-operator-costs
```

## 99. Modular housing (modular_housing)

Worked modular-housing records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create modular_home_shipment --set reference=MH-118 --set home_type=detached --set module_count=4 --set module_length_mm=12800 --set freight_cents=19600.00 --set dispatch_on=2028-01-17
manifestline --db demo.db entity create modular_module_manifest --set modular_home_shipment=modular_home_shipment-000001 --set code=MMM-25 --set room_type=kitchen --set fixture_count=18 --set module_weight_grams=14200000 --set manifest_cents=460.00 --set sealed_on=2028-01-14
manifestline --db demo.db entity create modular_foundation_readiness --set modular_home_shipment=modular_home_shipment-000001 --set code=MFR-39 --set foundation_type=screw_pile --set level_tolerance_mm=3 --set anchor_count=28 --set readiness_cents=1320.00 --set surveyed_on=2028-01-10
manifestline --db demo.db entity create modular_set_day_plan --set modular_home_shipment=modular_home_shipment-000001 --set code=MSD-12 --set lift_sequence="modules 1-4, west to east" --set crane_hours=9 --set crew_count=11 --set set_cents=8450.00 --set set_on=2028-01-19
manifestline --db demo.db entity create modular_escort_permit --set modular_home_shipment=modular_home_shipment-000001 --set code=MEP-47 --set route_class=wide_load --set escort_vehicles=2 --set route_kilometres=164 --set permit_cents=780.00 --set valid_on=2028-01-17
manifestline --db demo.db entity create modular_utility_hookup --set modular_home_shipment=modular_home_shipment-000001 --set code=MUH-63 --set utility=electricity --set meter_reading_count=12480 --set trench_length_mm=18500 --set hookup_cents=2140.00 --set connected_on=2028-01-24
manifestline --db demo.db entity create modular_weatherproofing_check --set modular_home_shipment=modular_home_shipment-000001 --set code=MWC-29 --set membrane_type=epdm --set joint_count=16 --set moisture_bp=980 --set weatherproofing_cents=965.00 --set checked_on=2028-01-21
manifestline --db demo.db entity create modular_handover_pack --set modular_home_shipment=modular_home_shipment-000001 --set code=MHP-54 --set warranty_years=10 --set manual_count=6 --set key_count=8 --set handover_cents=315.00 --set issued_on=2028-01-28
manifestline --db demo.db entity transition modular_home_shipment modular_home_shipment-000001 fabricated
manifestline --db demo.db report run modular-housing-pipeline
manifestline --db demo.db report run modular-housing-by-home-type
manifestline --db demo.db report run modular-housing-set-costs
```

## 100. Specialist positions, analytics, checks and calculators

The worked records from the cement through hydrogen sections feed
cross-record positions, network analytics, reconciliation checks and
the specialist calculators.

```bash
manifestline --db demo.db service cement-consignment-position cement_consignment-000001
manifestline --db demo.db service film-shipment-position film_shipment-000001
manifestline --db demo.db service sports-event-consignment-position sports_event_consignment-000001
manifestline --db demo.db service orchestra-tour-consignment-position orchestra_tour_consignment-000001
manifestline --db demo.db service motorsport-consignment-position motorsport_consignment-000001
manifestline --db demo.db service satellite-consignment-position satellite_consignment-000001
manifestline --db demo.db service traction-battery-consignment-position traction_battery_consignment-000001
manifestline --db demo.db service hydrogen-consignment-position hydrogen_consignment-000001
manifestline --db demo.db analytics cement-aggregates-health
manifestline --db demo.db analytics film-production-health
manifestline --db demo.db analytics sports-event-health
manifestline --db demo.db analytics orchestra-touring-health
manifestline --db demo.db analytics motorsport-logistics-health
manifestline --db demo.db analytics satellite-freight-health
manifestline --db demo.db analytics battery-logistics-health
manifestline --db demo.db analytics hydrogen-logistics-health
manifestline --db demo.db check list
manifestline --db demo.db calc run cement-aggregate-load --set grams=28400000 --set rate_cents=3 --set moisture_bp=250 --set washout_cents=45000
manifestline --db demo.db calc run film-equipment-trucks --set trucks=6 --set days=12 --set day_cents=185000 --set permit_bp=400
manifestline --db demo.db calc run sports-event-freight --set crates=58 --set crate_cents=42000 --set screening_cents=96000 --set rush_bp=750
```

## 101. Specialist2 positions and analytics

The worked records from the carbon capture through modular housing
sections feed the second set of cross-record positions and analytics.

```bash
manifestline --db demo.db service co2-capture-consignment-position co2_capture_consignment-000001
manifestline --db demo.db service hospital-equipment-consignment-position hospital_equipment_consignment-000001
manifestline --db demo.db service lab-sample-consignment-position lab_sample_consignment-000001
manifestline --db demo.db service seasonal-retail-consignment-position seasonal_retail_consignment-000001
manifestline --db demo.db service yacht-shipment-position yacht_shipment-000001
manifestline --db demo.db service aero-engine-consignment-position aero_engine_consignment-000001
manifestline --db demo.db service crane-hire-booking-position crane_hire_booking-000001
manifestline --db demo.db service modular-home-shipment-position modular_home_shipment-000001
manifestline --db demo.db analytics carbon-capture-health
manifestline --db demo.db analytics hospital-equipment-health
manifestline --db demo.db analytics laboratory-samples-health
manifestline --db demo.db analytics retail-seasonal-health
manifestline --db demo.db analytics yacht-transport-health
manifestline --db demo.db analytics aircraft-engines-health
manifestline --db demo.db analytics crane-hire-health
manifestline --db demo.db analytics modular-housing-health
```

## 102. Offshore wind logistics (offshore_wind_logistics)

Worked offshore-wind-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create offshore_wind_campaign --set reference=OWC-610 \
  --set turbine_model=vestas_v236 --set site_zone=north_sea --set turbine_count=24 \
  --set freight_cents=48200.00 --set sail_on=2027-08-03
manifestline --db demo.db entity create offshore_wind_blade_lift \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWB-23 \
  --set crane_kind=jackup_crane --set blade_length_mm=115000 --set lift_weight_grams=42000000 \
  --set sling_count=4 --set lift_cents=2860.00 --set lifted_on=2027-08-05
manifestline --db demo.db entity create offshore_wind_nacelle_delivery \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWN-31 \
  --set deck_name="Main deck bay 2" --set nacelle_weight_grams=412000000 \
  --set sea_fastening_count=12 --set delivery_cents=5340.00 --set berthed_on=2027-08-06
manifestline --db demo.db entity create offshore_wind_foundation_install \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWF-48 \
  --set pile_diameter_mm=8000 --set grout_grams=96000000 --set hammer_blow_count=2840 \
  --set install_cents=9180.00 --set piled_on=2027-08-07
manifestline --db demo.db entity create offshore_wind_crew_transfer_run \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWT-57 \
  --set vessel_name="Wave Sentinel" --set passenger_count=18 --set transfer_height_mm=4200 \
  --set run_cents=640.00 --set sailed_on=2027-08-08
manifestline --db demo.db entity create offshore_wind_cable_pull_in \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWP-16 \
  --set cable_length_mm=85000000 --set conductor_count=3 --set armour_wire_count=96 \
  --set pull_in_cents=4120.00 --set pulled_on=2027-08-09
manifestline --db demo.db entity create offshore_wind_scour_protection \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWS-84 \
  --set rock_grams=124000000 --set layer_thickness_mm=750 --set barge_load_count=6 \
  --set placement_cents=2980.00 --set dumped_on=2027-08-10
manifestline --db demo.db entity create offshore_wind_weather_window \
  --set offshore_wind_campaign=offshore_wind_campaign-000001 --set code=OWW-39 \
  --set limit_kind=wave_height --set wave_limit_mm=2000 --set window_hour_count=36 \
  --set standby_cents=870.00 --set forecast_on=2027-08-04
manifestline --db demo.db entity transition offshore_wind_campaign \
  offshore_wind_campaign-000001 mobilised
manifestline --db demo.db report run offshore-wind-logistics-pipeline
manifestline --db demo.db report run offshore-wind-logistics-by-turbine-model
manifestline --db demo.db report run offshore-wind-logistics-blade-lift-costs
manifestline --db demo.db analytics offshore-wind-logistics-health
```

## 103. Subsea cable logistics (subsea_cable_logistics)

Worked subsea-cable-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create subsea_cable_project --set reference=SCL-720 \
  --set cable_kind=hvdc --set route_zone=north_sea --set segment_count=14 \
  --set freight_cents=69400.00 --set sail_on=2027-09-02
manifestline --db demo.db entity create subsea_cable_route_survey \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCR-21 \
  --set survey_vessel="Meridian Surveyor" --set track_length_mm=420000000 --set sample_count=86 \
  --set survey_cents=3760.00 --set surveyed_on=2027-09-03
manifestline --db demo.db entity create subsea_cable_drum_load \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCD-32 \
  --set drum_kind=carousel --set cable_length_mm=48000000 --set drum_count=3 \
  --set loading_cents=2140.00 --set loaded_on=2027-09-04
manifestline --db demo.db entity create subsea_cable_lay_operation \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCLAY-47 \
  --set burial_depth_mm=1500 --set cable_weight_grams=92000000 --set joint_count=5 \
  --set lay_cents=8420.00 --set laid_on=2027-09-06
manifestline --db demo.db entity create subsea_cable_jointing \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCJ-58 --set joint_kind=field \
  --set fibre_count=48 --set splice_loss_bp=12 --set jointing_cents=1680.00 \
  --set jointed_on=2027-09-07
manifestline --db demo.db entity create subsea_cable_shore_landing \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCS-19 \
  --set beach_name="Kestrel Bay" --set duct_count=4 --set pull_length_mm=1800000 \
  --set landing_cents=2970.00 --set landed_on=2027-09-08
manifestline --db demo.db entity create subsea_cable_repair_mobilisation \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCM-66 --set grapnel_count=3 \
  --set recovered_length_mm=26000000 --set repair_cents=6230.00 --set mobilised_on=2027-09-09
manifestline --db demo.db entity create subsea_cable_armour_inspection \
  --set subsea_cable_project=subsea_cable_project-000001 --set code=SCA-73 --set wire_count=112 \
  --set corrosion_bp=340 --set inspection_cents=940.00 --set inspected_on=2027-09-05
manifestline --db demo.db entity transition subsea_cable_project \
  subsea_cable_project-000001 surveyed
manifestline --db demo.db report run subsea-cable-logistics-pipeline
manifestline --db demo.db report run subsea-cable-logistics-by-cable-kind
manifestline --db demo.db report run subsea-cable-logistics-drum-load-costs
manifestline --db demo.db analytics subsea-cable-logistics-health
```

## 104. Canal transit operations (canal_transit_operations)

Worked canal-transit-operations records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create canal_transit_booking --set reference=CTB-830 \
  --set vessel_kind=container --set canal_name=suez --set hold_count=9 \
  --set freight_cents=124500.00 --set transit_on=2027-10-04
manifestline --db demo.db entity create canal_transit_lockage \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTL-24 \
  --set lock_name="North lock" --set chamber_length_mm=366000 --set gate_count=4 \
  --set lockage_cents=1820.00 --set locked_on=2027-10-05
manifestline --db demo.db entity create canal_transit_pilot_assignment \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTP-35 \
  --set pilot_grade=senior --set pilot_count=2 --set boarding_height_mm=6800 \
  --set pilotage_cents=960.00 --set boarded_on=2027-10-05
manifestline --db demo.db entity create canal_transit_tug_escort \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTT-44 \
  --set tug_name="Harbour Guardian" --set tug_count=3 --set towline_length_mm=45000 \
  --set escort_cents=1430.00 --set escorted_on=2027-10-05
manifestline --db demo.db entity create canal_transit_convoy_slot \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTC-51 \
  --set slot_kind=northbound --set vessel_count=11 --set slot_fee_cents=580.00 \
  --set slot_on=2027-10-04
manifestline --db demo.db entity create canal_transit_draft_survey \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTD-62 --set draft_mm=15200 \
  --set sounding_count=64 --set survey_cents=470.00 --set surveyed_on=2027-10-03
manifestline --db demo.db entity create canal_transit_toll_settlement \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTS-77 \
  --set currency_kind=sdr --set chargeable_tonnage_count=62100 --set toll_cents=9120.00 \
  --set issued_on=2027-10-06
manifestline --db demo.db entity create canal_transit_delay_notice \
  --set canal_transit_booking=canal_transit_booking-000001 --set code=CTN-88 \
  --set cause_kind=congestion --set delay_hour_count=7 --set demurrage_cents=1290.00 \
  --set raised_on=2027-10-05
manifestline --db demo.db entity transition canal_transit_booking \
  canal_transit_booking-000001 scheduled
manifestline --db demo.db report run canal-transit-operations-pipeline
manifestline --db demo.db report run canal-transit-operations-by-vessel-kind
manifestline --db demo.db report run canal-transit-operations-pilot-costs
manifestline --db demo.db analytics canal-transit-operations-health
```

## 105. Polar shipping (polar_shipping)

Worked polar-shipping records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create polar_voyage --set reference=POL-940 \
  --set vessel_class=pc5 --set route_zone=northeast_passage --set container_count=420 \
  --set freight_cents=238000.00 --set sail_on=2027-11-02
manifestline --db demo.db entity create polar_ice_escort --set polar_voyage=polar_voyage-000001 \
  --set code=PIE-26 --set escort_vessel="Northern Light" --set ice_thickness_mm=1800 \
  --set channel_width_mm=45000 --set escort_cents=6840.00 --set escorted_on=2027-11-05
manifestline --db demo.db entity create polar_cold_weather_kit \
  --set polar_voyage=polar_voyage-000001 --set code=PCK-37 --set kit_kind=survival \
  --set suit_count=28 --set kit_weight_grams=1840000 --set kit_cents=920.00 \
  --set packed_on=2027-11-01
manifestline --db demo.db entity create polar_ice_chart_briefing \
  --set polar_voyage=polar_voyage-000001 --set code=PIC-49 --set chart_count=14 \
  --set concentration_bp=7200 --set briefing_cents=310.00 --set issued_on=2027-11-03
manifestline --db demo.db entity create polar_fuel_cache --set polar_voyage=polar_voyage-000001 \
  --set code=PFC-53 --set fuel_grams=480000000 --set drum_count=240 --set cache_cents=3560.00 \
  --set staged_on=2027-11-04
manifestline --db demo.db entity create polar_crew_medical_screen \
  --set polar_voyage=polar_voyage-000001 --set code=PCM-61 \
  --set clinic_name="Tromso maritime clinic" --set crew_count=26 --set screening_cents=540.00 \
  --set screened_on=2027-10-30
manifestline --db demo.db entity create polar_resupply_drop --set polar_voyage=polar_voyage-000001 \
  --set code=PRD-72 --set drop_weight_grams=3200000 --set pallet_count=6 --set drop_cents=1480.00 \
  --set dropped_on=2027-11-07
manifestline --db demo.db entity create polar_hull_ice_inspection \
  --set polar_voyage=polar_voyage-000001 --set code=PHI-85 --set plate_count=132 \
  --set coating_thickness_mm=2 --set inspection_cents=1170.00 --set inspected_on=2027-10-31
manifestline --db demo.db entity transition polar_voyage \
  polar_voyage-000001 provisioned
manifestline --db demo.db report run polar-shipping-pipeline
manifestline --db demo.db report run polar-shipping-by-vessel-class
manifestline --db demo.db report run polar-shipping-kit-costs
manifestline --db demo.db analytics polar-shipping-health
```

## 106. Livestock shipping (livestock_shipping)

Worked livestock-shipping records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create livestock_consignment --set reference=LV-730 --set species=cattle --set route_mode=sea --set head_count=840 --set freight_cents=48250.00 --set load_on=2027-09-06
manifestline --db demo.db entity create livestock_health_certificate --set livestock_consignment=livestock_consignment-000001 --set code=LHC-41 --set vet_name="Dr. M. Okafor" --set animal_count=840 --set vaccination_bp=9850 --set certificate_cents=1260.00 --set examined_on=2027-09-03
manifestline --db demo.db entity create livestock_deck_plan --set livestock_consignment=livestock_consignment-000001 --set code=LDP-18 --set deck_count=6 --set pen_count=84 --set bedding_grams=12600000 --set fitting_cents=8940.00 --set fitted_on=2027-09-05
manifestline --db demo.db entity create livestock_feed_reserve --set livestock_consignment=livestock_consignment-000001 --set code=LFR-27 --set feed_kind=hay --set reserve_grams=42000000 --set daily_ration_grams=1800000 --set reserve_cents=7350.00 --set stored_on=2027-09-04
manifestline --db demo.db entity create livestock_welfare_inspection --set livestock_consignment=livestock_consignment-000001 --set code=LWI-63 --set inspector_name="S. Hartley" --set mortality_bp=12 --set injury_count=3 --set inspection_cents=1480.00 --set inspected_on=2027-09-07
manifestline --db demo.db entity create livestock_quarantine_hold --set livestock_consignment=livestock_consignment-000001 --set code=LQH-09 --set station_name="Northport animal station" --set hold_days=14 --set tested_count=840 --set vet_present=true --set hold_cents=9620.00 --set imposed_on=2027-09-13
manifestline --db demo.db entity create livestock_watering_log --set livestock_consignment=livestock_consignment-000001 --set code=LWL-35 --set tank_count=12 --set water_grams=96000000 --set chlorination_bp=50 --set watering_cents=2140.00 --set logged_on=2027-09-08
manifestline --db demo.db entity create livestock_disembarkation_record --set livestock_consignment=livestock_consignment-000001 --set code=LDR-52 --set berth_name="Berth 7 livestock ramp" --set landed_count=837 --set short_count=3 --set handling_cents=3860.00 --set landed_on=2027-09-18
manifestline --db demo.db entity transition livestock_consignment livestock_consignment-000001 loaded
manifestline --db demo.db report run livestock-shipping-pipeline
manifestline --db demo.db report run livestock-shipping-by-species
manifestline --db demo.db report run livestock-shipping-deck-costs
manifestline --db demo.db analytics livestock-shipping-health
```

## 107. Fertilizer logistics (fertilizer_logistics)

Worked fertilizer-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create fertilizer_consignment --set reference=FZ-815 --set product_kind=urea --set form=granular --set load_grams=24000000000 --set freight_cents=31200.00 --set ship_on=2027-10-11
manifestline --db demo.db entity create fertilizer_blending_run --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FBR-44 --set nutrient_bp=4600 --set batch_grams=8000000000 --set blending_cents=4860.00 --set blended_on=2027-10-08
manifestline --db demo.db entity create fertilizer_bagging_line --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FBL-19 --set bag_count=480000 --set bag_weight_grams=50000 --set seal_failure_bp=8 --set bagging_cents=9240.00 --set bagged_on=2027-10-09
manifestline --db demo.db entity create fertilizer_silo_allocation --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FSA-71 --set silo_name="Silo 4 north terminal" --set allocated_grams=12000000000 --set moisture_bp=420 --set allocation_cents=2680.00 --set allocated_on=2027-10-10
manifestline --db demo.db entity create fertilizer_nutrient_assay --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FNA-58 --set method=titration --set nitrogen_bp=4620 --set sample_count=12 --set assay_cents=940.00 --set sampled_on=2027-10-07
manifestline --db demo.db entity create fertilizer_caking_treatment --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FCT-26 --set coating_kind=oil --set dosage_bp=85 --set treated_grams=16000000000 --set treatment_cents=4120.00 --set treated_on=2027-10-09
manifestline --db demo.db entity create fertilizer_hazard_label_batch --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FHL-83 --set hazard_class=environmental --set label_count=480000 --set language_count=3 --set ghs_compliant=true --set label_cents=1560.00 --set printed_on=2027-10-10
manifestline --db demo.db entity create fertilizer_spreader_delivery --set fertilizer_consignment=fertilizer_consignment-000001 --set code=FSD-37 --set farm_name="Elm Farm cooperative" --set delivered_grams=45000000 --set spread_width_mm=24000 --set delivery_cents=1870.00 --set delivered_on=2027-10-16
manifestline --db demo.db entity transition fertilizer_consignment fertilizer_consignment-000001 blended
manifestline --db demo.db report run fertilizer-logistics-pipeline
manifestline --db demo.db report run fertilizer-logistics-by-product-kind
manifestline --db demo.db report run fertilizer-logistics-bagging-costs
manifestline --db demo.db analytics fertilizer-logistics-health
```

## 108. Sugar bulk trade (sugar_bulk_trade)

Worked sugar-bulk-trade records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create sugar_consignment --set reference=SG-492 --set grade=raw --set packing=bulk --set load_grams=32000000000 --set freight_cents=42800.00 --set sail_on=2027-11-03
manifestline --db demo.db entity create sugar_polarisation_test --set sugar_consignment=sugar_consignment-000001 --set code=SPT-64 --set method=polarimetry --set polarisation_bp=9850 --set sample_count=18 --set test_cents=1120.00 --set tested_on=2027-10-30
manifestline --db demo.db entity create sugar_hold_inspection --set sugar_consignment=sugar_consignment-000001 --set code=SHI-21 --set hold_count=5 --set residue_bp=35 --set defect_count=2 --set inspection_cents=1640.00 --set inspected_on=2027-11-01
manifestline --db demo.db entity create sugar_moisture_assay --set sugar_consignment=sugar_consignment-000001 --set code=SMA-47 --set method=oven --set moisture_bp=420 --set sample_count=24 --set assay_cents=680.00 --set assayed_on=2027-10-31
manifestline --db demo.db entity create sugar_warehouse_receipt --set sugar_consignment=sugar_consignment-000001 --set code=SWR-88 --set warehouse_name="South dock warehouse 2" --set stored_grams=18000000000 --set stack_count=36 --set bonded=true --set storage_cents=5420.00 --set issued_on=2027-11-19
manifestline --db demo.db entity create sugar_refinery_intake --set sugar_consignment=sugar_consignment-000001 --set code=SRI-15 --set refinery_name="Riverside refinery" --set intake_grams=14000000000 --set melt_loss_bp=180 --set intake_cents=6890.00 --set received_on=2027-11-22
manifestline --db demo.db entity create sugar_sampling_survey --set sugar_consignment=sugar_consignment-000001 --set code=SSS-73 --set surveyor_name="Harbour surveyors Ltd" --set sample_count=60 --set shortage_bp=25 --set survey_cents=2030.00 --set surveyed_on=2027-11-18
manifestline --db demo.db entity create sugar_bagging_contract --set sugar_consignment=sugar_consignment-000001 --set code=SBC-29 --set bag_count=640000 --set bag_weight_grams=50000 --set stitch_failure_bp=6 --set contract_cents=7780.00 --set signed_on=2027-11-20
manifestline --db demo.db entity transition sugar_consignment sugar_consignment-000001 loaded
manifestline --db demo.db report run sugar-bulk-trade-pipeline
manifestline --db demo.db report run sugar-bulk-trade-by-grade
manifestline --db demo.db report run sugar-bulk-trade-warehouse-costs
manifestline --db demo.db analytics sugar-bulk-trade-health
```

## 109. Plastic resin logistics (plastic_resin_logistics)

Worked plastic-resin-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create resin_consignment --set reference=PR-660 --set polymer_kind=polyethylene --set form=pellets --set load_grams=19500000000 --set freight_cents=27450.00 --set ship_on=2027-12-02
manifestline --db demo.db entity create resin_silo_storage --set resin_consignment=resin_consignment-000001 --set code=RSS-42 --set silo_name="Resin silo 9" --set stored_grams=9000000000 --set contamination_bp=15 --set storage_cents=2310.00 --set stored_on=2027-12-05
manifestline --db demo.db entity create resin_melt_flow_test --set resin_consignment=resin_consignment-000001 --set code=RMT-57 --set method=melt_index --set viscosity_bp=1240 --set sample_count=10 --set test_cents=890.00 --set tested_on=2027-11-29
manifestline --db demo.db entity create resin_bagging_run --set resin_consignment=resin_consignment-000001 --set code=RBR-24 --set bag_count=390000 --set bag_weight_grams=25000 --set film_thickness_mm=120 --set bagging_cents=6550.00 --set bagged_on=2027-12-01
manifestline --db demo.db entity create resin_contamination_check --set resin_consignment=resin_consignment-000001 --set code=RCC-76 --set inspector_name="J. Lindqvist" --set foreign_particle_count=4 --set contamination_bp=18 --set check_cents=970.00 --set checked_on=2027-11-30
manifestline --db demo.db entity create resin_recycled_content_claim --set resin_consignment=resin_consignment-000001 --set code=RRC-31 --set claim_kind=post_consumer --set recycled_bp=3500 --set evidence_count=14 --set claim_cents=760.00 --set claimed_on=2027-11-28
manifestline --db demo.db entity create resin_tanker_wash --set resin_consignment=resin_consignment-000001 --set code=RTW-68 --set tanker_tag="Tanker TK-214" --set wash_water_grams=28000000 --set residue_bp=3 --set food_grade=true --set wash_cents=1180.00 --set washed_on=2027-12-01
manifestline --db demo.db entity create resin_converter_delivery --set resin_consignment=resin_consignment-000001 --set code=RCD-93 --set converter_name="Northgate moulding works" --set delivered_grams=2600000000 --set pallet_count=104 --set delivery_cents=1430.00 --set delivered_on=2027-12-09
manifestline --db demo.db entity transition resin_consignment resin_consignment-000001 packed
manifestline --db demo.db report run plastic-resin-logistics-pipeline
manifestline --db demo.db report run plastic-resin-logistics-by-polymer-kind
manifestline --db demo.db report run plastic-resin-logistics-bagging-costs
manifestline --db demo.db analytics plastic-resin-logistics-health
```

## 110. Tyre logistics (tyre_logistics)

Worked tyre-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create tyre_consignment --set reference=TYR-710 --set tyre_class=passenger --set season=all_season --set pallet_count=26 --set freight_cents=12400.00 --set ship_on=2027-08-03
manifestline --db demo.db entity create tyre_batch_inspection --set tyre_consignment=tyre_consignment-000001 --set code=TBI-41 --set method=shearography --set sample_count=120 --set tread_depth_mm=8 --set defect_count=3 --set inspection_cents=920.00 --set inspected_on=2027-08-01
manifestline --db demo.db entity create tyre_retread_run --set tyre_consignment=tyre_consignment-000001 --set code=TRR-18 --set casing_count=340 --set tread_rubber_grams=2850000 --set reject_bp=180 --set retread_cents=4100.00 --set cured_on=2027-08-05
manifestline --db demo.db entity create tyre_warehouse_allocation --set tyre_consignment=tyre_consignment-000001 --set code=TWA-27 --set warehouse_name="Northgate tyre depot" --set bay_count=14 --set pallet_positions=86 --set occupancy_bp=7400 --set allocation_cents=670.00 --set allocated_on=2027-08-02
manifestline --db demo.db entity create tyre_disposal_certificate --set tyre_consignment=tyre_consignment-000001 --set code=TDC-09 --set recycler_name="Circular Rubber Recovery" --set scrap_grams=9200000 --set recovery_bp=8600 --set disposal_cents=1350.00 --set certified_on=2027-08-07
manifestline --db demo.db entity create tyre_pressure_sensor_batch --set tyre_consignment=tyre_consignment-000001 --set code=TPS-63 --set valve_kind=metal --set sensor_count=480 --set battery_bp=9200 --set sensor_cents=1540.00 --set tested_on=2027-08-04
manifestline --db demo.db entity create tyre_fleet_fitting --set tyre_consignment=tyre_consignment-000001 --set code=TFF-52 --set fleet_name="Harbour Logistics fleet" --set wheel_count=64 --set stud_count=640 --set fitting_cents=880.00 --set fitted_on=2027-08-06
manifestline --db demo.db entity create tyre_warranty_claim --set tyre_consignment=tyre_consignment-000001 --set code=TWC-34 --set claim_kind=treadwear --set claimed_count=12 --set wear_bp=6800 --set claim_cents=460.00 --set filed_on=2027-08-08
manifestline --db demo.db entity transition tyre_consignment tyre_consignment-000001 loaded
manifestline --db demo.db report run tyre-logistics-pipeline
manifestline --db demo.db report run tyre-logistics-by-tyre-class
manifestline --db demo.db report run tyre-logistics-inspection-costs
manifestline --db demo.db analytics tyre-logistics-health
```

## 111. Equine transport (equine_transport)

Worked equine-transport records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create equine_consignment --set reference=EQN-420 --set horse_class=racehorse --set journey_kind=competition --set horse_count=6 --set freight_cents=23800.00 --set ship_on=2027-09-10
manifestline --db demo.db entity create equine_vet_check --set equine_consignment=equine_consignment-000001 --set code=EVC-28 --set check_kind=export --set examined_count=6 --set sample_count=12 --set check_cents=720.00 --set examined_on=2027-09-08
manifestline --db demo.db entity create equine_stable_allocation --set equine_consignment=equine_consignment-000001 --set code=ESA-17 --set stable_name="Meadowbrook transit stables" --set stall_count=8 --set bedding_grams=640000 --set occupancy_bp=7500 --set allocation_cents=540.00 --set allocated_on=2027-09-09
manifestline --db demo.db entity create equine_feed_supply --set equine_consignment=equine_consignment-000001 --set code=EFS-44 --set feed_kind=haylage --set bale_count=18 --set feed_grams=540000 --set wastage_bp=320 --set supply_cents=380.00 --set loaded_on=2027-09-10
manifestline --db demo.db entity create equine_groom_roster --set equine_consignment=equine_consignment-000001 --set code=EGR-12 --set groom_count=3 --set shift_count=9 --set night_watch=true --set roster_cents=960.00 --set starts_on=2027-09-10
manifestline --db demo.db entity create equine_ramp_loading --set equine_consignment=equine_consignment-000001 --set code=ERL-31 --set ramp_kind=side --set loaded_count=6 --set ramp_width_mm=2400 --set loading_cents=290.00 --set loaded_on=2027-09-10
manifestline --db demo.db entity create equine_watering_stop --set equine_consignment=equine_consignment-000001 --set code=EWS-22 --set stop_name="Northbound services layby" --set bucket_count=12 --set water_grams=180000 --set stop_cents=140.00 --set stopped_on=2027-09-11
manifestline --db demo.db entity create equine_passport_check --set equine_consignment=equine_consignment-000001 --set code=EPC-47 --set document_kind=passport --set page_count=32 --set discrepancy_count=1 --set verification_cents=210.00 --set submitted_on=2027-09-07
manifestline --db demo.db entity transition equine_consignment equine_consignment-000001 loaded
manifestline --db demo.db report run equine-transport-pipeline
manifestline --db demo.db report run equine-transport-by-horse-class
manifestline --db demo.db report run equine-transport-vet-check-costs
manifestline --db demo.db analytics equine-transport-health
```

## 112. Floriculture logistics (floriculture_logistics)

Worked floriculture-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create floriculture_consignment --set reference=FLO-830 --set flower_kind=rose --set channel=auction --set stem_count=48000 --set freight_cents=16400.00 --set ship_on=2027-10-14
manifestline --db demo.db entity create floriculture_quality_grade --set floriculture_consignment=floriculture_consignment-000001 --set code=FQG-36 --set grade=premium --set bunch_count=2400 --set defect_bp=210 --set grading_cents=580.00 --set graded_on=2027-10-12
manifestline --db demo.db entity create floriculture_cold_room --set floriculture_consignment=floriculture_consignment-000001 --set code=FCR-19 --set room_name="Aalsmeer cold room four" --set crate_count=320 --set humidity_bp=8500 --set storage_cents=470.00 --set stored_on=2027-10-13
manifestline --db demo.db entity create floriculture_bunching_run --set floriculture_consignment=floriculture_consignment-000001 --set code=FBR-58 --set stems_per_bunch=10 --set run_bunch_count=4800 --set sleeve_count=4650 --set bunching_cents=1120.00 --set bunched_on=2027-10-13
manifestline --db demo.db entity create floriculture_auction_lot --set floriculture_consignment=floriculture_consignment-000001 --set code=FAL-74 --set auction_name="Royal Flora auction clock" --set lot_count=96 --set reserve_cents=1850.00 --set commission_bp=450 --set auction_fee_cents=930.00 --set listed_on=2027-10-14
manifestline --db demo.db entity create floriculture_vase_life_test --set floriculture_consignment=floriculture_consignment-000001 --set code=FVT-25 --set sample_count=60 --set vase_days=9 --set wilting_bp=1400 --set test_cents=340.00 --set observed_on=2027-10-11
manifestline --db demo.db entity create floriculture_delivery_round --set floriculture_consignment=floriculture_consignment-000001 --set code=FDR-66 --set florist_name="Petal and Stem florists" --set drop_count=14 --set bucket_count=210 --set delivery_cents=760.00 --set delivered_on=2027-10-15
manifestline --db demo.db entity create floriculture_phytosanitary_certificate --set floriculture_consignment=floriculture_consignment-000001 --set code=FPC-41 --set pest_kind=none_found --set sample_count=80 --set infestation_bp=0 --set certificate_cents=260.00 --set applied_on=2027-10-12
manifestline --db demo.db entity transition floriculture_consignment floriculture_consignment-000001 cooled
manifestline --db demo.db report run floriculture-logistics-pipeline
manifestline --db demo.db report run floriculture-logistics-by-flower-kind
manifestline --db demo.db report run floriculture-logistics-grading-costs
manifestline --db demo.db analytics floriculture-logistics-health
```

## 113. Seafood cold chain (seafood_cold_chain)

Worked seafood-cold-chain records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create seafood_consignment --set reference=SEA-540 --set species=salmon --set product_form=fillet --set crate_count=420 --set freight_cents=19200.00 --set ship_on=2027-11-18
manifestline --db demo.db entity create seafood_temperature_check --set seafood_consignment=seafood_consignment-000001 --set code=STC-33 --set probe_kind=core --set sample_count=36 --set excursion_bp=90 --set check_cents=440.00 --set checked_on=2027-11-17
manifestline --db demo.db entity create seafood_ice_supply --set seafood_consignment=seafood_consignment-000001 --set code=SIS-21 --set ice_kind=flake --set bag_count=180 --set ice_grams=4500000 --set melt_bp=1200 --set supply_cents=510.00 --set loaded_on=2027-11-18
manifestline --db demo.db entity create seafood_grading_run --set seafood_consignment=seafood_consignment-000001 --set code=SGR-49 --set grade=premium --set fish_count=1250 --set downgrade_bp=260 --set grading_cents=880.00 --set graded_on=2027-11-17
manifestline --db demo.db entity create seafood_live_tank --set seafood_consignment=seafood_consignment-000001 --set code=SLT-15 --set tank_count=4 --set water_grams=2400000 --set oxygen_bp=8800 --set tank_cents=670.00 --set stocked_on=2027-11-18
manifestline --db demo.db entity create seafood_traceability_label --set seafood_consignment=seafood_consignment-000001 --set code=STL-72 --set catch_area="North Sea catch area" --set label_count=420 --set scan_count=398 --set label_cents=190.00 --set printed_on=2027-11-18
manifestline --db demo.db entity create seafood_market_delivery --set seafood_consignment=seafood_consignment-000001 --set code=SMD-88 --set market_name="Billingsgate wholesale market" --set delivered_crates=420 --set shortfall_count=3 --set delivery_cents=980.00 --set delivered_on=2027-11-19
manifestline --db demo.db entity create seafood_hygiene_audit --set seafood_consignment=seafood_consignment-000001 --set code=SHA-27 --set audit_kind=haccp --set finding_count=2 --set score_bp=9400 --set audit_cents=730.00 --set audited_on=2027-11-16
manifestline --db demo.db entity transition seafood_consignment seafood_consignment-000001 chilled
manifestline --db demo.db report run seafood-cold-chain-pipeline
manifestline --db demo.db report run seafood-cold-chain-by-species
manifestline --db demo.db report run seafood-cold-chain-temperature-check-costs
manifestline --db demo.db analytics seafood-cold-chain-health
```

## 114. Beverage logistics (beverage_logistics)

Worked beverage-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create beverage_consignment --set reference=BEV-710 --set beverage_kind=beer --set channel=on_trade --set case_count=640 --set freight_cents=21400.00 --set ship_on=2027-08-03
manifestline --db demo.db entity create beverage_temperature_log --set beverage_consignment=beverage_consignment-000001 --set code=BTL-41 --set logger_kind=telemetry --set reading_count=288 --set excursion_bp=120 --set logging_cents=340.00 --set recorded_on=2027-08-04
manifestline --db demo.db entity create beverage_keg_pool --set beverage_consignment=beverage_consignment-000001 --set code=BKP-72 --set keg_kind=steel --set keg_count=120 --set keg_diameter_mm=408 --set deposit_cents=3600.00 --set washed_on=2027-08-02
manifestline --db demo.db entity create beverage_bottle_inspection --set beverage_consignment=beverage_consignment-000001 --set code=BBI-19 --set line_name="Line 4 bottling hall" --set bottle_count=9600 --set chipped_count=23 --set inspection_cents=1180.00 --set inspected_on=2027-08-01
manifestline --db demo.db entity create beverage_route_delivery --set beverage_consignment=beverage_consignment-000001 --set code=BRD-56 --set outlet_name="Riverside tavern" --set crate_count=84 --set empties_count=61 --set delivery_cents=970.00 --set delivered_on=2027-08-05
manifestline --db demo.db entity create beverage_excise_stamp_batch --set beverage_consignment=beverage_consignment-000001 --set code=BES-88 --set stamp_kind=neck --set stamp_count=12000 --set duty_cents=4860.00 --set applied_on=2027-08-02
manifestline --db demo.db entity create beverage_cold_chain_audit --set beverage_consignment=beverage_consignment-000001 --set code=BCA-27 --set auditor_name="Northgate assurance" --set checkpoint_count=14 --set compliance_bp=9650 --set audit_cents=1520.00 --set audited_on=2027-08-06
manifestline --db demo.db entity create beverage_breakage_claim --set beverage_consignment=beverage_consignment-000001 --set code=BBC-63 --set cause=handling --set broken_count=37 --set claim_cents=745.00 --set reported_on=2027-08-07
manifestline --db demo.db entity transition beverage_consignment beverage_consignment-000001 picked
manifestline --db demo.db report run beverage-logistics-pipeline
manifestline --db demo.db report run beverage-logistics-by-beverage-kind
manifestline --db demo.db report run beverage-logistics-keg-costs
manifestline --db demo.db analytics beverage-logistics-health
```

## 115. Cosmetics logistics (cosmetics_logistics)

Worked cosmetics-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cosmetics_consignment --set reference=COS-320 --set product_family=skincare --set temperature_class=cool --set carton_count=420 --set freight_cents=13250.00 --set ship_on=2027-09-08
manifestline --db demo.db entity create cosmetics_expiry_check --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CEC-14 --set warehouse_name="Eastvale beauty hub" --set batch_count=58 --set near_expiry_count=6 --set check_cents=890.00 --set checked_on=2027-09-06
manifestline --db demo.db entity create cosmetics_sample_kit --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CSK-47 --set campaign_name="Autumn glow launch" --set kit_count=2400 --set sample_count=9600 --set kit_cents=2880.00 --set packed_on=2027-09-07
manifestline --db demo.db entity create cosmetics_hazmat_declaration --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CHD-29 --set hazard_kind=aerosol --set aerosol_count=1800 --set flammable_bp=4200 --set declaration_cents=640.00 --set declared_on=2027-09-05
manifestline --db demo.db entity create cosmetics_fragile_packing --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CFP-51 --set glass_jar_count=720 --set cushion_mm=25 --set packing_cents=1040.00 --set packed_on=2027-09-07
manifestline --db demo.db entity create cosmetics_label_compliance --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CLC-76 --set market=eu --set label_count=15000 --set language_count=9 --set review_cents=1210.00 --set reviewed_on=2027-09-04
manifestline --db demo.db entity create cosmetics_return_inspection --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CRI-33 --set reason=damaged --set returned_count=143 --set opened_count=31 --set handling_cents=570.00 --set received_on=2027-09-09
manifestline --db demo.db entity create cosmetics_temperature_excursion --set cosmetics_consignment=cosmetics_consignment-000001 --set code=CTE-68 --set storage_zone="Zone C cool room" --set affected_count=96 --set excursion_bp=850 --set assessment_cents=730.00 --set detected_on=2027-09-10
manifestline --db demo.db entity transition cosmetics_consignment cosmetics_consignment-000001 packed
manifestline --db demo.db report run cosmetics-logistics-pipeline
manifestline --db demo.db report run cosmetics-logistics-by-product-family
manifestline --db demo.db report run cosmetics-logistics-sample-kit-costs
manifestline --db demo.db analytics cosmetics-logistics-health
```

## 116. Footwear logistics (footwear_logistics)

Worked footwear-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create footwear_consignment --set reference=FTW-540 --set footwear_kind=running --set season=autumn --set pair_count=8400 --set freight_cents=16800.00 --set ship_on=2027-10-11
manifestline --db demo.db entity create footwear_size_run_plan --set footwear_consignment=footwear_consignment-000001 --set code=FSR-21 --set size_count=13 --set target_pair_count=8400 --set shortage_bp=240 --set planning_cents=460.00 --set planned_on=2027-10-08
manifestline --db demo.db entity create footwear_carton_qc --set footwear_consignment=footwear_consignment-000001 --set code=FCQ-39 --set factory_name="Portside shoe works" --set carton_count=700 --set defect_count=18 --set qc_cents=1320.00 --set inspected_on=2027-10-09
manifestline --db demo.db entity create footwear_moisture_test --set footwear_consignment=footwear_consignment-000001 --set code=FMT-57 --set method=probe --set sample_count=64 --set moisture_bp=980 --set test_cents=580.00 --set tested_on=2027-10-09
manifestline --db demo.db entity create footwear_store_allocation --set footwear_consignment=footwear_consignment-000001 --set code=FSA-84 --set store_name="High Street flagship" --set allocated_pair_count=1260 --set allocation_cents=2140.00 --set allocated_on=2027-10-10
manifestline --db demo.db entity create footwear_pairing_check --set footwear_consignment=footwear_consignment-000001 --set code=FPC-46 --set checked_pair_count=8400 --set mismatch_count=27 --set checking_cents=790.00 --set checked_on=2027-10-10
manifestline --db demo.db entity create footwear_return_grading --set footwear_consignment=footwear_consignment-000001 --set code=FRG-62 --set resale_grade=b --set returned_pair_count=318 --set grading_cents=660.00 --set received_on=2027-10-12
manifestline --db demo.db entity create footwear_leather_treatment --set footwear_consignment=footwear_consignment-000001 --set code=FLT-75 --set treatment_kind=waterproof --set upper_count=2400 --set treatment_cents=1490.00 --set treated_on=2027-10-08
manifestline --db demo.db entity transition footwear_consignment footwear_consignment-000001 sorted
manifestline --db demo.db report run footwear-logistics-pipeline
manifestline --db demo.db report run footwear-logistics-by-footwear-kind
manifestline --db demo.db report run footwear-logistics-allocation-costs
manifestline --db demo.db analytics footwear-logistics-health
```

## 117. Rail wagon leasing (rail_wagon_leasing)

Worked rail-wagon-leasing records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create rail_wagon_lease --set reference=RWL-190 --set wagon_kind=tank --set lease_term=annual --set wagon_count=36 --set freight_cents=48600.00 --set ship_on=2027-11-15
manifestline --db demo.db entity create rail_wagon_inspection --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWI-44 --set depot_name="North yard depot" --set bogie_count=72 --set defect_count=5 --set inspection_cents=2860.00 --set inspected_on=2027-11-12
manifestline --db demo.db entity create rail_wagon_maintenance_job --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWM-71 --set job_kind=brake --set parts_count=148 --set maintenance_cents=6120.00 --set started_on=2027-11-13
manifestline --db demo.db entity create rail_wagon_hire_invoice --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWH-26 --set billing_period=2027-11 --set hire_day_count=1080 --set invoice_cents=19440.00 --set issued_on=2027-11-30
manifestline --db demo.db entity create rail_wagon_relocation --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWR-58 --set route_name="North yard to port siding" --set shunting_count=9 --set relocation_cents=3380.00 --set moved_on=2027-11-16
manifestline --db demo.db entity create rail_wagon_damage_report --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWD-83 --set cause=loading --set damage_count=3 --set repair_cents=4250.00 --set reported_on=2027-11-17
manifestline --db demo.db entity create rail_wagon_cleaning_certificate --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWC-37 --set cleaning_kind=steam --set residue_bp=45 --set cleaning_cents=1980.00 --set cleaned_on=2027-11-14
manifestline --db demo.db entity create rail_wagon_availability_slot --set rail_wagon_lease=rail_wagon_lease-000001 --set code=RWA-65 --set slot_count=12 --set idle_day_count=84 --set reservation_cents=960.00 --set offered_on=2027-11-18
manifestline --db demo.db entity transition rail_wagon_lease rail_wagon_lease-000001 inspected
manifestline --db demo.db report run rail-wagon-leasing-pipeline
manifestline --db demo.db report run rail-wagon-leasing-by-wagon-kind
manifestline --db demo.db report run rail-wagon-leasing-maintenance-costs
manifestline --db demo.db analytics rail-wagon-leasing-health
```

## 118. Chassis pooling (chassis_pooling)

Worked chassis-pooling records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create chassis_pool_agreement --set reference=CHP-410 \
    --set pool_model=cooperative --set region=central --set chassis_count=240 \
    --set freight_cents=12400.00 --set start_on=2027-08-03
manifestline --db demo.db entity create chassis_pool_unit \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPU-71 \
    --set size_kind=forty --set axle_count=2 --set tare_grams=3200000 --set daily_rate_cents=45.00 \
    --set registered_on=2027-08-04
manifestline --db demo.db entity create chassis_pool_inspection \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPI-19 \
    --set tyre_count=8 --set tread_depth_mm=9 --set defect_count=1 --set inspection_cents=185.00 \
    --set inspected_on=2027-08-05
manifestline --db demo.db entity create chassis_pool_dispatch \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPD-63 \
    --set driver_name="Marta Ellison" --set trip_count=3 --set loaded_grams=18400000 \
    --set dispatch_cents=392.00 --set released_on=2027-08-06
manifestline --db demo.db entity create chassis_pool_repair \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPR-27 \
    --set repair_kind=brake --set part_count=6 --set downtime_bp=1250 --set repair_cents=864.00 \
    --set reported_on=2027-08-07
manifestline --db demo.db entity create chassis_pool_billing \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPB-88 \
    --set rental_day_count=21 --set utilisation_bp=7640 --set billing_cents=945.00 \
    --set issued_on=2027-08-08
manifestline --db demo.db entity create chassis_pool_reposition \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPM-34 \
    --set origin_name="Northgate interchange" --set unit_count=14 --set empty_bp=4300 \
    --set reposition_cents=578.00 --set moved_on=2027-08-09
manifestline --db demo.db entity create chassis_pool_utilisation_snapshot \
    --set chassis_pool_agreement=chassis_pool_agreement-000001 --set code=CPS-52 \
    --set available_count=96 --set dispatched_count=118 --set utilisation_bp=7910 \
    --set reporting_cents=72.00 --set captured_on=2027-08-10
manifestline --db demo.db entity transition chassis_pool_agreement \
    chassis_pool_agreement-000001 active
manifestline --db demo.db report run chassis-pooling-pipeline
manifestline --db demo.db report run chassis-pooling-by-pool-model
manifestline --db demo.db report run chassis-pooling-unit-costs
manifestline --db demo.db analytics chassis-pooling-health
```

## 119. Inland container depot (inland_container_depot)

Worked inland-container-depot records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create inland_depot_consignment --set reference=ICD-720 \
    --set container_kind=dry --set transport_mode=rail --set container_count=36 \
    --set freight_cents=19800.00 --set arrival_on=2027-09-02
manifestline --db demo.db entity create inland_depot_gate_move \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDG-41 \
    --set gate_name="Gate four" --set slot_count=5 --set dwell_bp=1860 --set gate_cents=264.00 \
    --set moved_on=2027-09-03
manifestline --db demo.db entity create inland_depot_yard_slot \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDY-17 \
    --set block_name="Block C row nine" --set capacity_count=48 --set clearance_mm=6500 \
    --set slot_cents=312.00 --set allocated_on=2027-09-04
manifestline --db demo.db entity create inland_depot_lift \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDL-58 \
    --set crane_kind=reach_stacker --set lift_count=12 --set load_grams=21600000 \
    --set lift_cents=728.00 --set lifted_on=2027-09-05
manifestline --db demo.db entity create inland_depot_customs_hold \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDH-23 \
    --set hold_reason=scanning --set document_count=7 --set examination_bp=2500 \
    --set hold_cents=449.00 --set placed_on=2027-09-06
manifestline --db demo.db entity create inland_depot_reefer_check \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDR-66 \
    --set probe_count=4 --set excursion_bp=180 --set plug_count=9 --set check_cents=158.00 \
    --set checked_on=2027-09-07
manifestline --db demo.db entity create inland_depot_repair_estimate \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDE-31 \
    --set damage_kind=door --set panel_count=3 --set steel_grams=84000 --set estimate_cents=967.00 \
    --set estimated_on=2027-09-08
manifestline --db demo.db entity create inland_depot_storage_invoice \
    --set inland_depot_consignment=inland_depot_consignment-000001 --set code=IDS-79 \
    --set storage_day_count=17 --set free_day_count=5 --set occupancy_bp=6830 \
    --set storage_cents=534.00 --set issued_on=2027-09-09
manifestline --db demo.db entity transition inland_depot_consignment \
    inland_depot_consignment-000001 received
manifestline --db demo.db report run inland-container-depot-pipeline
manifestline --db demo.db report run inland-container-depot-by-container-kind
manifestline --db demo.db report run inland-container-depot-lift-costs
manifestline --db demo.db analytics inland-container-depot-health
```

## 120. Dry dock operations (dry_dock_operations)

Worked dry-dock-operations records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create drydock_booking --set reference=DDO-150 \
    --set vessel_kind=bulk_carrier --set dock_kind=graving --set displacement_grams=42000000000 \
    --set freight_cents=84500.00 --set dock_on=2027-10-04
manifestline --db demo.db entity create drydock_blocking_plan \
    --set drydock_booking=drydock_booking-000001 --set code=DDB-12 --set block_count=84 \
    --set block_height_mm=1800 --set timber_grams=9600000 --set blocking_cents=4120.00 \
    --set placed_on=2027-10-05
manifestline --db demo.db entity create drydock_hull_survey \
    --set drydock_booking=drydock_booking-000001 --set code=DDH-47 --set plate_count=132 \
    --set wastage_bp=640 --set reading_count=480 --set survey_cents=2860.00 \
    --set surveyed_on=2027-10-06
manifestline --db demo.db entity create drydock_coating_run \
    --set drydock_booking=drydock_booking-000001 --set code=DDC-29 --set coating_kind=antifouling \
    --set panel_count=58 --set paint_grams=1240000 --set coating_cents=6930.00 \
    --set coated_on=2027-10-07
manifestline --db demo.db entity create drydock_propeller_repair \
    --set drydock_booking=drydock_booking-000001 --set code=DDP-73 --set blade_count=5 \
    --set pitch_mm=6200 --set bronze_grams=380000 --set repair_cents=5180.00 \
    --set removed_on=2027-10-08
manifestline --db demo.db entity create drydock_ballast_discharge \
    --set drydock_booking=drydock_booking-000001 --set code=DDA-36 --set tank_count=11 \
    --set discharge_grams=890000000 --set treatment_bp=9650 --set discharge_cents=1740.00 \
    --set pumped_on=2027-10-09
manifestline --db demo.db entity create drydock_scaffold_permit \
    --set drydock_booking=drydock_booking-000001 --set code=DDS-64 --set bay_count=26 \
    --set platform_height_mm=14500 --set tie_count=140 --set permit_cents=920.00 \
    --set issued_on=2027-10-10
manifestline --db demo.db entity create drydock_refloat_check \
    --set drydock_booking=drydock_booking-000001 --set code=DDR-85 --set gate_count=2 \
    --set leak_bp=45 --set pump_count=6 --set check_cents=1370.00 --set checked_on=2027-10-11
manifestline --db demo.db entity transition drydock_booking \
    drydock_booking-000001 surveyed
manifestline --db demo.db report run dry-dock-operations-pipeline
manifestline --db demo.db report run dry-dock-operations-by-vessel-kind
manifestline --db demo.db report run dry-dock-operations-coating-costs
manifestline --db demo.db analytics dry-dock-operations-health
```

## 121. Vessel chartering (vessel_chartering)

Worked vessel-chartering records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create vessel_charter_fixture --set reference=VCH-905 \
    --set charter_kind=time --set vessel_kind=bulk --set deadweight_grams=58000000000 \
    --set freight_cents=67200.00 --set laycan_on=2027-11-08
manifestline --db demo.db entity create vessel_charter_hire_statement \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VHS-44 \
    --set hire_day_count=30 --set offhire_bp=320 --set invoice_count=2 --set hire_cents=13500.00 \
    --set issued_on=2027-11-09
manifestline --db demo.db entity create vessel_charter_offhire_event \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VOE-18 \
    --set cause=breakdown --set lost_day_count=3 --set deduction_bp=10000 \
    --set offhire_cents=1350.00 --set reported_on=2027-11-10
manifestline --db demo.db entity create vessel_charter_bunker_survey \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VBS-57 \
    --set tank_count=14 --set bunker_grams=920000000 --set sounding_count=28 \
    --set survey_cents=980.00 --set sounded_on=2027-11-11
manifestline --db demo.db entity create vessel_charter_speed_claim \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VSC-26 \
    --set voyage_count=4 --set speed_shortfall_bp=480 --set weather_day_count=6 \
    --set claim_cents=2840.00 --set lodged_on=2027-11-12
manifestline --db demo.db entity create vessel_charter_delivery_notice \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VDN-69 \
    --set port_name="Port of Kestrel" --set tender_count=1 --set waiting_bp=720 \
    --set notice_cents=365.00 --set sent_on=2027-11-13
manifestline --db demo.db entity create vessel_charter_redelivery_survey \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VRS-82 \
    --set hold_count=7 --set damage_count=2 --set photo_count=96 --set redelivery_cents=1120.00 \
    --set inspected_on=2027-11-14
manifestline --db demo.db entity create vessel_charter_commission \
    --set vessel_charter_fixture=vessel_charter_fixture-000001 --set code=VCM-33 \
    --set broker_name="Harbourline Brokers" --set commission_bp=125 --set invoice_count=3 \
    --set commission_cents=840.00 --set invoiced_on=2027-11-15
manifestline --db demo.db entity transition vessel_charter_fixture \
    vessel_charter_fixture-000001 fixed
manifestline --db demo.db report run vessel-chartering-pipeline
manifestline --db demo.db report run vessel-chartering-by-charter-kind
manifestline --db demo.db report run vessel-chartering-hire-costs
manifestline --db demo.db analytics vessel-chartering-health
```

## 122. Port state control (port_state_control)

Worked port-state-control records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create port_state_inspection --set reference=PSC-410 --set regime=paris_mou --set vessel_kind=bulk_carrier --set inspector_count=3 --set freight_cents=12400.00 --set inspected_on=2027-08-03
manifestline --db demo.db entity create port_state_deficiency --set port_state_inspection=port_state_inspection-000001 --set code=PSD-17 --set category=machinery --set detainable=true --set item_count=4 --set rectification_cents=960.00 --set found_on=2027-08-03
manifestline --db demo.db entity create port_state_detention_order --set port_state_inspection=port_state_inspection-000001 --set code=PDO-12 --set ground=fire_safety --set berth_name="North Quay berth 4" --set detention_days=6 --set detention_cents=3150.00 --set issued_on=2027-08-04
manifestline --db demo.db entity create port_state_rectification --set port_state_inspection=port_state_inspection-000001 --set code=PSR-29 --set contractor_name="Harbour Marine Repairs" --set crew_count=8 --set parts_grams=145000 --set repair_cents=4820.00 --set completed_on=2027-08-09
manifestline --db demo.db entity create port_state_reinspection --set port_state_inspection=port_state_inspection-000001 --set code=PRI-35 --set scope=detention_followup --set check_count=27 --set fee_cents=740.00 --set reinspected_on=2027-08-10
manifestline --db demo.db entity create port_state_appeal --set port_state_inspection=port_state_inspection-000001 --set code=PSA-08 --set appellant_name="MV Aurora owners" --set grounds=technical --set hearing_count=2 --set legal_cents=2280.00 --set filed_on=2027-08-06
manifestline --db demo.db entity create port_state_targeting_profile --set port_state_inspection=port_state_inspection-000001 --set code=PST-44 --set risk=high --set targeting_score_bp=8200 --set prior_deficiency_count=11 --set assessment_cents=350.00 --set assessed_on=2027-08-02
manifestline --db demo.db entity create port_state_certificate_check --set port_state_inspection=port_state_inspection-000001 --set code=PCC-21 --set certificate_kind=marpol --set page_count=14 --set certificate_valid=true --set check_cents=420.00 --set checked_on=2027-08-03
manifestline --db demo.db entity transition port_state_inspection port_state_inspection-000001 boarded
manifestline --db demo.db report run port-state-control-pipeline
manifestline --db demo.db report run port-state-control-by-regime
manifestline --db demo.db report run port-state-control-detention-costs
manifestline --db demo.db analytics port-state-control-health
```

## 123. Oil spill response (oil_spill_response)

Worked oil-spill-response records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create oil_spill_incident --set reference=OIL-720 --set oil_kind=crude --set source=vessel --set spill_grams=840000000 --set freight_cents=29500.00 --set reported_on=2027-08-05
manifestline --db demo.db entity create oil_spill_boom_deployment --set oil_spill_incident=oil_spill_incident-000001 --set code=OSB-18 --set boom_kind=harbour --set boom_length_mm=1200000 --set section_count=24 --set deployment_cents=3860.00 --set deployed_on=2027-08-05
manifestline --db demo.db entity create oil_spill_skimmer_run --set oil_spill_incident=oil_spill_incident-000001 --set code=OSS-27 --set skimmer_kind=weir --set recovered_grams=126000000 --set recovery_bp=1500 --set run_cents=5140.00 --set run_on=2027-08-06
manifestline --db demo.db entity create oil_spill_dispersant_application --set oil_spill_incident=oil_spill_incident-000001 --set code=OSD-09 --set product_name="SeaClean dispersant" --set dispersant_grams=4500000 --set coverage_bp=6200 --set sortie_count=3 --set application_cents=2670.00 --set applied_on=2027-08-07
manifestline --db demo.db entity create oil_spill_shoreline_survey --set oil_spill_incident=oil_spill_incident-000001 --set code=OSH-33 --set shoreline_kind=marsh --set oiled_length_mm=3400000 --set sample_count=48 --set survey_cents=1180.00 --set surveyed_on=2027-08-08
manifestline --db demo.db entity create oil_spill_wildlife_rescue --set oil_spill_incident=oil_spill_incident-000001 --set code=OSW-51 --set species_group=seabird --set animal_count=132 --set released_count=97 --set rescue_cents=2030.00 --set rescued_on=2027-08-09
manifestline --db demo.db entity create oil_spill_waste_disposal --set oil_spill_incident=oil_spill_incident-000001 --set code=OWD-64 --set waste_kind=oiled_sand --set waste_grams=96000000 --set load_count=18 --set disposal_cents=3420.00 --set disposed_on=2027-08-12
manifestline --db demo.db entity create oil_spill_claim --set oil_spill_incident=oil_spill_incident-000001 --set code=OSC-77 --set claimant_name="North Bay fishers cooperative" --set claim_kind=fisheries --set evidence_count=26 --set claimed_cents=18400.00 --set filed_on=2027-08-15
manifestline --db demo.db entity transition oil_spill_incident oil_spill_incident-000001 contained
manifestline --db demo.db report run oil-spill-response-pipeline
manifestline --db demo.db report run oil-spill-response-by-oil-kind
manifestline --db demo.db report run oil-spill-response-recovery-costs
manifestline --db demo.db analytics oil-spill-response-health
```

## 124. Shore power operations (shore_power_operations)

Worked shore-power-operations records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create shore_power_connection --set reference=SHO-260 --set supply_kind=ac_60hz --set vessel_kind=cruise --set cable_count=4 --set freight_cents=16800.00 --set connect_on=2027-08-07
manifestline --db demo.db entity create shore_power_meter_reading --set shore_power_connection=shore_power_connection-000001 --set code=SPM-41 --set meter_name="Berth 7 main meter" --set energy_units_count=48200 --set load_factor_bp=7350 --set reading_cents=2910.00 --set read_on=2027-08-08
manifestline --db demo.db entity create shore_power_cable_inspection --set shore_power_connection=shore_power_connection-000001 --set code=SCI-15 --set cable_kind=flexible --set insulation_mm=48 --set defect_count=2 --set inspection_cents=680.00 --set inspected_on=2027-08-06
manifestline --db demo.db entity create shore_power_substation_maintenance --set shore_power_connection=shore_power_connection-000001 --set code=SSM-22 --set asset_name="Quay substation 2" --set transformer_count=3 --set load_bp=6100 --set maintenance_cents=1540.00 --set maintained_on=2027-08-11
manifestline --db demo.db entity create shore_power_tariff_contract --set shore_power_connection=shore_power_connection-000001 --set code=SPT-30 --set tariff_kind=peak --set discount_bp=850 --set berth_count=6 --set contract_cents=7200.00 --set signed_on=2027-08-01
manifestline --db demo.db entity create shore_power_fault_report --set shore_power_connection=shore_power_connection-000001 --set code=SPF-58 --set fault_kind=connector_damage --set fault_count=3 --set repair_cents=970.00 --set reported_on=2027-08-08
manifestline --db demo.db entity create shore_power_emissions_saving --set shore_power_connection=shore_power_connection-000001 --set code=SPE-66 --set pollutant=co2 --set avoided_grams=128000000 --set saving_bp=9200 --set verification_cents=450.00 --set calculated_on=2027-08-09
manifestline --db demo.db entity create shore_power_berth_upgrade --set shore_power_connection=shore_power_connection-000001 --set code=SPU-74 --set upgrade_kind=capacity_increase --set contractor_name="VoltHarbour Contractors" --set capacity_units_count=12 --set upgrade_cents=24500.00 --set completed_on=2027-09-20
manifestline --db demo.db entity transition shore_power_connection shore_power_connection-000001 cable_connected
manifestline --db demo.db report run shore-power-operations-pipeline
manifestline --db demo.db report run shore-power-operations-by-supply-kind
manifestline --db demo.db report run shore-power-operations-metering-costs
manifestline --db demo.db analytics shore-power-operations-health
```

## 125. LNG terminal operations (lng_terminal_operations)

Worked lng-terminal-operations records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create lng_cargo --set reference=LNG-880 --set trade_kind=term --set operation=import --set parcel_grams=62000000000 --set freight_cents=48500.00 --set arrival_on=2027-08-09
manifestline --db demo.db entity create lng_storage_tank --set lng_cargo=lng_cargo-000001 --set code=LST-11 --set tank_kind=full_containment --set capacity_grams=80000000000 --set heel_bp=420 --set storage_cents=6120.00 --set gauged_on=2027-08-10
manifestline --db demo.db entity create lng_regasification_run --set lng_cargo=lng_cargo-000001 --set code=LRG-19 --set vaporiser_kind=open_rack --set sendout_grams=54000000000 --set vaporiser_count=6 --set regasification_cents=4380.00 --set run_on=2027-08-14
manifestline --db demo.db entity create lng_loading_arm_inspection --set lng_cargo=lng_cargo-000001 --set code=LAI-24 --set arm_kind=liquid --set seal_count=8 --set defect_count=1 --set inspection_cents=830.00 --set inspected_on=2027-08-08
manifestline --db demo.db entity create lng_boiloff_gas_record --set lng_cargo=lng_cargo-000001 --set code=LBG-37 --set disposition=reliquefied --set boiloff_grams=310000000 --set recovery_bp=9650 --set handling_cents=1260.00 --set recorded_on=2027-08-12
manifestline --db demo.db entity create lng_truck_loading --set lng_cargo=lng_cargo-000001 --set code=LTL-45 --set haulier_name="ColdRoute Tankers" --set loaded_grams=19000000 --set truck_count=1 --set loading_cents=540.00 --set loaded_on=2027-08-13
manifestline --db demo.db entity create lng_gas_quality_test --set lng_cargo=lng_cargo-000001 --set code=LGQ-52 --set sample_kind=cargo --set methane_bp=9240 --set sample_count=5 --set test_cents=610.00 --set tested_on=2027-08-10
manifestline --db demo.db entity create lng_berth_compatibility --set lng_cargo=lng_cargo-000001 --set code=LBC-68 --set vessel_name="MV Aurora Gas" --set manifold_mm=406 --set mooring_count=14 --set assessment_cents=920.00 --set assessed_on=2027-08-04
manifestline --db demo.db entity transition lng_cargo lng_cargo-000001 berthed
manifestline --db demo.db report run lng-terminal-operations-pipeline
manifestline --db demo.db report run lng-terminal-operations-by-trade-kind
manifestline --db demo.db report run lng-terminal-operations-sendout-costs
manifestline --db demo.db analytics lng-terminal-operations-health
```

## 126. Aluminium logistics (aluminium_logistics)

Worked aluminium-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create aluminium_consignment --set reference=ALU-720 --set product_form=coil --set alloy_series=series_5000 --set bundle_count=24 --set freight_cents=21400.00 --set ship_on=2027-08-16
manifestline --db demo.db entity create aluminium_ingot_bundle --set aluminium_consignment=aluminium_consignment-000001 --set code=AIB-41 --set temper=aged --set ingot_count=36 --set bundle_weight_grams=918000000 --set strap_count=6 --set bundle_cents=4860.00 --set packed_on=2027-08-14
manifestline --db demo.db entity create aluminium_coil_inspection --set aluminium_consignment=aluminium_consignment-000001 --set code=ACI-27 --set gauge_mm=3 --set coil_width_mm=1250 --set defect_count=2 --set inspection_cents=940.00 --set inspected_on=2027-08-13
manifestline --db demo.db entity create aluminium_extrusion_pack --set aluminium_consignment=aluminium_consignment-000001 --set code=AEP-58 --set profile_name="Curtain wall mullion" --set profile_length_mm=6000 --set pack_count=14 --set pack_weight_grams=28400000 --set packing_cents=1730.00 --set packed_on=2027-08-15
manifestline --db demo.db entity create aluminium_scrap_bale --set aluminium_consignment=aluminium_consignment-000001 --set code=ASB-19 --set scrap_grade=prompt --set bale_weight_grams=640000000 --set contamination_bp=180 --set bale_count=9 --set bale_cents=2210.00 --set baled_on=2027-08-12
manifestline --db demo.db entity create aluminium_anodising_batch --set aluminium_consignment=aluminium_consignment-000001 --set code=AAB-63 --set finish=bronze --set rack_count=11 --set batch_weight_grams=9750000 --set colour_fast=true --set anodising_cents=1480.00 --set treated_on=2027-08-17
manifestline --db demo.db entity create aluminium_warehouse_receipt --set aluminium_consignment=aluminium_consignment-000001 --set code=AWR-34 --set warehouse_name="Northgate metals store" --set pallet_count=18 --set stored_weight_grams=412000000 --set storage_cents=870.00 --set received_on=2027-08-18
manifestline --db demo.db entity create aluminium_mill_certificate --set aluminium_consignment=aluminium_consignment-000001 --set code=AMC-72 --set test_kind=tensile --set sample_count=5 --set elongation_bp=1420 --set certificate_cents=560.00 --set sampled_on=2027-08-11
manifestline --db demo.db entity transition aluminium_consignment aluminium_consignment-000001 loaded
manifestline --db demo.db report run aluminium-logistics-pipeline
manifestline --db demo.db report run aluminium-logistics-by-product-form
manifestline --db demo.db report run aluminium-logistics-bundle-costs
manifestline --db demo.db analytics aluminium-logistics-health
```

## 127. Cotton trade (cotton_trade)

Worked cotton-trade records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cotton_contract --set reference=COT-415 --set staple_class=long --set origin_region=west_africa --set bale_count=480 --set freight_cents=13250.00 --set ship_on=2027-09-06
manifestline --db demo.db entity create cotton_bale_lot --set cotton_contract=cotton_contract-000001 --set code=CBL-22 --set grade=strict_middling --set gin_name="Riverbend gin" --set bale_count=120 --set lot_weight_grams=261000000 --set moisture_bp=780 --set lot_cents=3580.00 --set baled_on=2027-09-02
manifestline --db demo.db entity create cotton_fibre_test --set cotton_contract=cotton_contract-000001 --set code=CFT-47 --set instrument=hvi --set strength_bp=3150 --set sample_count=8 --set test_cents=490.00 --set tested_on=2027-09-03
manifestline --db demo.db entity create cotton_gin_run --set cotton_contract=cotton_contract-000001 --set code=CGR-31 --set gin_stand_count=6 --set seed_cotton_grams=840000000 --set lint_turnout_bp=3850 --set ginning_cents=1960.00 --set run_on=2027-09-01
manifestline --db demo.db entity create cotton_warehouse_receipt --set cotton_contract=cotton_contract-000001 --set code=CWR-56 --set warehouse_name="Delta cotton warehouse" --set bale_count=240 --set receipt_weight_grams=522000000 --set fire_watch=true --set storage_cents=1120.00 --set received_on=2027-09-04
manifestline --db demo.db entity create cotton_export_licence --set cotton_contract=cotton_contract-000001 --set code=CEL-18 --set destination_country=Vietnam --set quota_grams=1044000000 --set duty_bp=250 --set licence_cents=380.00 --set issued_on=2027-09-05
manifestline --db demo.db entity create cotton_phytosanitary_certificate --set cotton_contract=cotton_contract-000001 --set code=CPC-64 --set pest_risk=low --set bale_count=120 --set fumigant_grams=9600 --set certificate_cents=270.00 --set inspected_on=2027-09-03
manifestline --db demo.db entity create cotton_price_fixation --set cotton_contract=cotton_contract-000001 --set code=CPF-39 --set exchange=ice --set basis_cents=14.50 --set contract_count=12 --set fixation_cents=610.00 --set fixed_on=2027-08-30
manifestline --db demo.db entity transition cotton_contract cotton_contract-000001 allocated
manifestline --db demo.db report run cotton-trade-pipeline
manifestline --db demo.db report run cotton-trade-by-staple-class
manifestline --db demo.db report run cotton-trade-lot-costs
manifestline --db demo.db analytics cotton-trade-health
```

## 128. Glass and ceramics logistics (glass_ceramics_logistics)

Worked glass-ceramics-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create glass_ceramic_consignment --set reference=GLC-530 --set product_family=ceramic_tile --set fragility=fragile --set crate_count=42 --set freight_cents=8450.00 --set ship_on=2027-08-23
manifestline --db demo.db entity create glass_ceramic_crate_pack --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GCP-26 --set packing_kind=timber_crate --set crate_count=42 --set pack_weight_grams=38600000 --set packing_cents=2140.00 --set packed_on=2027-08-21
manifestline --db demo.db entity create glass_ceramic_breakage_inspection --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GBI-43 --set pane_count=180 --set broken_count=3 --set breakage_bp=167 --set inspection_cents=680.00 --set inspected_on=2027-08-20
manifestline --db demo.db entity create glass_ceramic_kiln_batch --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GKB-17 --set kiln_name="Kiln four roller hearth" --set tile_count=9600 --set batch_weight_grams=72100000 --set firing_cents=3290.00 --set fired_on=2027-08-19
manifestline --db demo.db entity create glass_ceramic_glazing_run --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GGR-52 --set glaze_colour="Sage matte" --set piece_count=2400 --set glaze_grams=486000 --set glazing_cents=1560.00 --set glazed_on=2027-08-18
manifestline --db demo.db entity create glass_ceramic_pane_cutting_order --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GCO-35 --set thickness_mm=8 --set pane_width_mm=1500 --set pane_count=64 --set cutting_cents=920.00 --set cut_on=2027-08-22
manifestline --db demo.db entity create glass_ceramic_sanitaryware_test --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GST-61 --set test_kind=water_absorption --set sample_count=6 --set absorption_bp=42 --set test_cents=540.00 --set tested_on=2027-08-20
manifestline --db demo.db entity create glass_ceramic_showroom_delivery --set glass_ceramic_consignment=glass_ceramic_consignment-000001 --set code=GSD-48 --set showroom_name="Harbour tiles showroom" --set piece_count=320 --set delivery_weight_grams=9200000 --set white_glove=true --set delivery_cents=780.00 --set delivered_on=2027-08-24
manifestline --db demo.db entity transition glass_ceramic_consignment glass_ceramic_consignment-000001 packed
manifestline --db demo.db report run glass-ceramics-logistics-pipeline
manifestline --db demo.db report run glass-ceramics-logistics-by-product-family
manifestline --db demo.db report run glass-ceramics-logistics-crate-costs
manifestline --db demo.db analytics glass-ceramics-logistics-health
```

## 129. Cruise ship supply (cruise_ship_supply)

Worked cruise-ship-supply records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cruise_supply_order --set reference=CRU-840 --set supply_category=provisions --set service_window=turnaround --set pallet_count=36 --set freight_cents=16750.00 --set deliver_on=2027-09-12
manifestline --db demo.db entity create cruise_supply_provision_lot --set cruise_supply_order=cruise_supply_order-000001 --set code=CPL-29 --set storage_zone=chilled --set case_count=640 --set lot_weight_grams=14800000 --set lot_cents=9270.00 --set picked_on=2027-09-11
manifestline --db demo.db entity create cruise_supply_cold_chain_check --set cruise_supply_order=cruise_supply_order-000001 --set code=CCC-44 --set sensor_count=24 --set excursion_bp=85 --set check_cents=430.00 --set checked_on=2027-09-11
manifestline --db demo.db entity create cruise_supply_bonded_store_issue --set cruise_supply_order=cruise_supply_order-000001 --set code=CBS-57 --set store_name="Bonded store deck four" --set bottle_count=480 --set issue_weight_grams=612000 --set issue_cents=3860.00 --set issued_on=2027-09-12
manifestline --db demo.db entity create cruise_supply_water_bunkering --set cruise_supply_order=cruise_supply_order-000001 --set code=CWB-16 --set berth_name="Berth twelve west" --set hose_count=2 --set delivered_grams=420000000 --set bunkering_cents=1180.00 --set bunkered_on=2027-09-12
manifestline --db demo.db entity create cruise_supply_waste_offload --set cruise_supply_order=cruise_supply_order-000001 --set code=CWO-68 --set waste_kind=glass --set skip_count=7 --set waste_grams=3800000 --set offload_cents=960.00 --set offloaded_on=2027-09-12
manifestline --db demo.db entity create cruise_supply_crew_transfer --set cruise_supply_order=cruise_supply_order-000001 --set code=CCT-33 --set transfer_kind=joining --set crew_count=28 --set baggage_grams=560000 --set escort_required=true --set transfer_cents=740.00 --set transfer_on=2027-09-12
manifestline --db demo.db entity create cruise_supply_spare_part_delivery --set cruise_supply_order=cruise_supply_order-000001 --set code=CSP-51 --set part_name="Bow thruster seal kit" --set part_count=4 --set part_weight_grams=92000 --set delivery_cents=1290.00 --set delivered_on=2027-09-11
manifestline --db demo.db entity transition cruise_supply_order cruise_supply_order-000001 confirmed
manifestline --db demo.db report run cruise-ship-supply-pipeline
manifestline --db demo.db report run cruise-ship-supply-by-supply-category
manifestline --db demo.db report run cruise-ship-supply-lot-costs
manifestline --db demo.db analytics cruise-ship-supply-health
```

## 130. Agricultural machinery logistics (agricultural_machinery_logistics)

Worked agricultural-machinery-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create farm_machinery_consignment --set reference=AGM-341 --set machine_kind=tractor --set unit_count=22 --set freight_cents=26400.00 --set ship_on=2028-07-03
manifestline --db demo.db entity create farm_machinery_unit_preparation --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMUP-15 --set depot_name="Export machinery depot" --set unit_count=22 --set preparation_cents=1860.00 --set prepared_on=2028-06-30
manifestline --db demo.db entity create farm_machinery_wheel_set --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMWS-24 --set tyre_size=650/65R38 --set set_count=22 --set set_weight_grams=96800000 --set crating_cents=1340.00 --set crated_on=2028-07-01
manifestline --db demo.db entity create farm_machinery_header_trailer_load --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMHT-33 --set header_width_mm=9200 --set load_weight_grams=184000000 --set transport_cents=2470.00 --set loaded_on=2028-07-02
manifestline --db demo.db entity create farm_machinery_plant_health_inspection --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMPH-42 --set soil_residue_bp=4 --set seed_count=0 --set inspection_cents=620.00 --set inspected_on=2028-06-29
manifestline --db demo.db entity create farm_machinery_battery_isolation --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMBI-51 --set battery_count=44 --set terminal_covers=true --set isolation_cents=280.00 --set isolated_on=2028-07-01
manifestline --db demo.db entity create farm_machinery_dealer_delivery --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMDD-60 --set dealer_name="Valley farm equipment" --set unit_count=6 --set delivery_cents=1580.00 --set delivered_on=2028-07-09
manifestline --db demo.db entity create farm_machinery_spare_parts_kit --set farm_machinery_consignment=farm_machinery_consignment-000001 --set code=FMSP-69 --set kit_kind=filters --set kit_count=22 --set kit_weight_grams=13200000 --set kit_cents=840.00 --set packed_on=2028-07-01
manifestline --db demo.db entity transition farm_machinery_consignment farm_machinery_consignment-000001 loaded
manifestline --db demo.db report run agricultural-machinery-logistics-pipeline
manifestline --db demo.db report run agricultural-machinery-logistics-by-machine-kind
manifestline --db demo.db report run agricultural-machinery-logistics-spare-parts-kit-costs
manifestline --db demo.db analytics agricultural-machinery-logistics-health
```

## 131. Clinical trial logistics (clinical_trial_logistics)

Worked clinical-trial-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create clinical_trial_shipment --set reference=CTL-734 --set material_kind=investigational_product --set temperature_band=refrigerated --set shipper_count=64 --set freight_cents=28600.00 --set ship_on=2029-02-05
manifestline --db demo.db entity create clinical_trial_kit_pack --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTKP-16 --set kit_count=320 --set pack_weight_grams=96000000 --set blinded=true --set packing_cents=2140.00 --set packed_on=2029-02-02
manifestline --db demo.db entity create clinical_trial_temperature_excursion --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTTE-25 --set peak_temp_c=11 --set excursion_hours=4 --set affected_kits=18 --set assessment_cents=670.00 --set detected_on=2029-02-08
manifestline --db demo.db entity create clinical_trial_depot_receipt --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTDR-34 --set depot_name="Regional trial depot" --set pallet_count=12 --set stored_weight_grams=384000000 --set storage_cents=1320.00 --set received_on=2029-02-09
manifestline --db demo.db entity create clinical_trial_site_delivery --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTSD-43 --set site_name="University hospital site seven" --set kit_count=40 --set delivery_cents=980.00 --set delivered_on=2029-02-12
manifestline --db demo.db entity create clinical_trial_return_shipment --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTRS-52 --set return_kind=unused_product --set shipper_count=9 --set return_cents=870.00 --set collected_on=2029-05-14
manifestline --db demo.db entity create clinical_trial_import_licence --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTIL-61 --set destination_country=Germany --set licence_cents=540.00 --set issued_on=2029-01-28
manifestline --db demo.db entity create clinical_trial_chain_of_custody --set clinical_trial_shipment=clinical_trial_shipment-000001 --set code=CTCC-70 --set handoff_count=7 --set custody_cents=260.00 --set opened_on=2029-02-05
manifestline --db demo.db entity transition clinical_trial_shipment clinical_trial_shipment-000001 packed
manifestline --db demo.db report run clinical-trial-logistics-pipeline
manifestline --db demo.db report run clinical-trial-logistics-by-material-kind
manifestline --db demo.db report run clinical-trial-logistics-return-costs
manifestline --db demo.db analytics clinical-trial-logistics-health
```

## 132. Edible oil logistics (edible_oil_logistics)

Worked edible-oil-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create edible_oil_shipment --set reference=EDO-214 --set oil_kind=sunflower --set parcel_form=bulk_tanker --set parcel_grams=12500000000 --set freight_cents=34200.00 --set load_on=2027-11-08
manifestline --db demo.db entity create edible_oil_tank_survey --set edible_oil_shipment=edible_oil_shipment-000001 --set code=ETS-16 --set tank_name="Port tank seven" --set previous_cargo="Crude degummed soybean oil" --set residue_bp=12 --set survey_cents=880.00 --set surveyed_on=2027-11-06
manifestline --db demo.db entity create edible_oil_quality_certificate --set edible_oil_shipment=edible_oil_shipment-000001 --set code=EQC-29 --set free_fatty_acid_bp=84 --set moisture_bp=18 --set peroxide_value=3 --set certificate_cents=640.00 --set sampled_on=2027-11-07
manifestline --db demo.db entity create edible_oil_heating_order --set edible_oil_shipment=edible_oil_shipment-000001 --set code=EHO-38 --set heating_medium=steam_coil --set target_temp_c=42 --set heating_hours=36 --set heating_cents=1760.00 --set ordered_on=2027-11-05
manifestline --db demo.db entity create edible_oil_shore_tank_allocation --set edible_oil_shipment=edible_oil_shipment-000001 --set code=ESA-47 --set terminal_name="South quay oil terminal" --set allocated_grams=12500000000 --set ullage_mm=1840 --set storage_cents=2310.00 --set allocated_on=2027-11-09
manifestline --db demo.db entity create edible_oil_flexitank_loading --set edible_oil_shipment=edible_oil_shipment-000001 --set code=EFL-55 --set container_count=18 --set loaded_grams=432000000 --set valve_checked=true --set loading_cents=1190.00 --set loaded_on=2027-11-08
manifestline --db demo.db entity create edible_oil_blending_batch --set edible_oil_shipment=edible_oil_shipment-000001 --set code=EBB-63 --set blend_name="Frying blend forty sixty" --set component_count=3 --set batch_grams=2100000000 --set blending_cents=1540.00 --set blended_on=2027-11-10
manifestline --db demo.db entity create edible_oil_sustainability_declaration --set edible_oil_shipment=edible_oil_shipment-000001 --set code=ESD-71 --set scheme=iscc --set certified_share_bp=8600 --set declaration_cents=470.00 --set issued_on=2027-11-07
manifestline --db demo.db entity transition edible_oil_shipment edible_oil_shipment-000001 pumped
manifestline --db demo.db report run edible-oil-logistics-pipeline
manifestline --db demo.db report run edible-oil-logistics-by-oil-kind
manifestline --db demo.db report run edible-oil-logistics-heating-costs
manifestline --db demo.db analytics edible-oil-logistics-health
```

## 133. Flexitank liquid logistics (flexitank_liquid_logistics)

Worked flexitank-liquid-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create flexitank_shipment --set reference=FLX-267 --set liquid_kind=base_oil --set tank_count=36 --set freight_cents=19700.00 --set load_on=2028-08-07
manifestline --db demo.db entity create flexitank_installation --set flexitank_shipment=flexitank_shipment-000001 --set code=FTI-18 --set container_count=36 --set bulkhead_fitted=true --set installation_cents=1620.00 --set fitted_on=2028-08-05
manifestline --db demo.db entity create flexitank_loading_record --set flexitank_shipment=flexitank_shipment-000001 --set code=FTLR-27 --set loaded_grams=864000000 --set fill_share_bp=9650 --set loading_cents=1480.00 --set loaded_on=2028-08-07
manifestline --db demo.db entity create flexitank_container_suitability_check --set flexitank_shipment=flexitank_shipment-000001 --set code=FTCS-36 --set checked_count=36 --set defect_count=2 --set check_cents=570.00 --set checked_on=2028-08-04
manifestline --db demo.db entity create flexitank_heating_pad_order --set flexitank_shipment=flexitank_shipment-000001 --set code=FTHP-45 --set pad_count=36 --set target_temp_c=55 --set heating_cents=990.00 --set ordered_on=2028-08-06
manifestline --db demo.db entity create flexitank_discharge_record --set flexitank_shipment=flexitank_shipment-000001 --set code=FTDR-54 --set discharged_grams=851000000 --set heel_grams=13000000 --set discharge_cents=1210.00 --set discharged_on=2028-09-02
manifestline --db demo.db entity create flexitank_disposal_certificate --set flexitank_shipment=flexitank_shipment-000001 --set code=FTDC-63 --set disposal_kind=recycled --set tank_count=36 --set disposal_cents=760.00 --set collected_on=2028-09-03
manifestline --db demo.db entity create flexitank_leak_incident --set flexitank_shipment=flexitank_shipment-000001 --set code=FTLI-72 --set leaked_grams=420000 --set cleanup_cents=880.00 --set reported_on=2028-08-19
manifestline --db demo.db entity transition flexitank_shipment flexitank_shipment-000001 fitted
manifestline --db demo.db report run flexitank-liquid-logistics-pipeline
manifestline --db demo.db report run flexitank-liquid-logistics-by-liquid-kind
manifestline --db demo.db report run flexitank-liquid-logistics-disposal-costs
manifestline --db demo.db analytics flexitank-liquid-logistics-health
```

## 134. Frozen meat logistics (frozen_meat_logistics)

Worked frozen-meat-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create frozen_meat_consignment --set reference=FRM-482 --set meat_kind=beef --set cut_form=boxed_cuts --set carton_count=1840 --set freight_cents=29600.00 --set ship_on=2027-12-03
manifestline --db demo.db entity create frozen_meat_carton_lot --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FCL-21 --set lot_form=vacuum_pack --set carton_count=460 --set lot_weight_grams=920000000 --set lot_cents=3880.00 --set packed_on=2027-11-30
manifestline --db demo.db entity create frozen_meat_veterinary_certificate --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FVC-34 --set abattoir_name="Prairie export abattoir" --set establishment_count=2 --set certificate_cents=910.00 --set inspected_on=2027-12-01
manifestline --db demo.db entity create frozen_meat_blast_freezing_run --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FBF-42 --set tunnel_name="Blast tunnel three" --set carton_count=460 --set run_hours=22 --set freezing_cents=1320.00 --set run_on=2027-11-29
manifestline --db demo.db entity create frozen_meat_cold_store_receipt --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FCS-53 --set cold_store_name="Harbour cold store nine" --set pallet_count=84 --set stored_weight_grams=1680000000 --set storage_cents=2040.00 --set received_on=2027-12-04
manifestline --db demo.db entity create frozen_meat_temperature_excursion --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FTE-60 --set peak_temp_c=9 --set excursion_hours=5 --set affected_cartons=38 --set assessment_cents=580.00 --set detected_on=2027-12-05
manifestline --db demo.db entity create frozen_meat_halal_certification --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FHC-68 --set certifier_name="National halal authority" --set slaughter_day_count=4 --set certification_cents=760.00 --set audited_on=2027-11-28
manifestline --db demo.db entity create frozen_meat_quota_licence --set frozen_meat_consignment=frozen_meat_consignment-000001 --set code=FQL-77 --set quota_kind=tariff_rate --set quota_grams=2500000000 --set in_quota_duty_bp=2000 --set licence_cents=430.00 --set issued_on=2027-11-27
manifestline --db demo.db entity transition frozen_meat_consignment frozen_meat_consignment-000001 loaded
manifestline --db demo.db report run frozen-meat-logistics-pipeline
manifestline --db demo.db report run frozen-meat-logistics-by-meat-kind
manifestline --db demo.db report run frozen-meat-logistics-lot-costs
manifestline --db demo.db analytics frozen-meat-logistics-health
```

## 135. General average adjustment (general_average_adjustment)

Worked general-average-adjustment records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create general_average_case --set reference=GAA-104 --set casualty_kind=fire --set vessel_name="MV Coral Trader" --set bill_count=842 --set freight_cents=48600.00 --set declared_on=2028-10-02
manifestline --db demo.db entity create general_average_bond --set general_average_case=general_average_case-000001 --set code=GAB-21 --set bond_kind=insurer_guarantee --set contributory_value_cents=1250000.00 --set bond_cents=940.00 --set received_on=2028-10-09
manifestline --db demo.db entity create general_average_expenditure --set general_average_case=general_average_case-000001 --set code=GAE-30 --set expense_kind=salvage --set claimed_cents=284000.00 --set allowed_cents=261000.00 --set claimed_on=2028-10-16
manifestline --db demo.db entity create general_average_contribution --set general_average_case=general_average_case-000001 --set code=GAC-39 --set contributor_kind=cargo --set contribution_bp=812 --set contribution_cents=38400.00 --set assessed_on=2029-01-15
manifestline --db demo.db entity create general_average_salvage_award --set general_average_case=general_average_case-000001 --set code=GASA-48 --set salvor_name="Ocean rescue consortium" --set salved_value_cents=6400000.00 --set award_cents=512000.00 --set awarded_on=2028-12-11
manifestline --db demo.db entity create general_average_cargo_valuation --set general_average_case=general_average_case-000001 --set code=GACV-57 --set invoice_count=842 --set valued_cents=19850000.00 --set valuation_cents=1760.00 --set valued_on=2028-11-20
manifestline --db demo.db entity create general_average_adjustment_statement --set general_average_case=general_average_case-000001 --set code=GAAS-66 --set adjuster_name="Harbour average adjusters" --set page_count=214 --set statement_cents=4280.00 --set issued_on=2029-01-10
manifestline --db demo.db entity create general_average_cash_deposit --set general_average_case=general_average_case-000001 --set code=GACD-75 --set deposit_cents=96000.00 --set interest_bp=240 --set handling_cents=380.00 --set received_on=2028-10-12
manifestline --db demo.db entity transition general_average_case general_average_case-000001 adjusting
manifestline --db demo.db report run general-average-adjustment-pipeline
manifestline --db demo.db report run general-average-adjustment-by-casualty-kind
manifestline --db demo.db report run general-average-adjustment-bond-costs
manifestline --db demo.db analytics general-average-adjustment-health
```

## 136. Granite and marble logistics (granite_marble_logistics)

Worked granite-marble-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create stone_consignment --set reference=STN-418 --set stone_kind=granite --set product_form=slab --set crate_count=46 --set freight_cents=21300.00 --set ship_on=2028-05-08
manifestline --db demo.db entity create stone_slab_crate --set stone_consignment=stone_consignment-000001 --set code=SSC-19 --set finish=polished --set slab_count=12 --set crate_weight_grams=864000000 --set crating_cents=1870.00 --set crated_on=2028-05-05
manifestline --db demo.db entity create stone_block_quarry_lot --set stone_consignment=stone_consignment-000001 --set code=SBQL-28 --set quarry_name="Highland granite quarry" --set block_count=18 --set lot_weight_grams=4860000000 --set lot_cents=4120.00 --set extracted_on=2028-04-24
manifestline --db demo.db entity create stone_slab_inspection --set stone_consignment=stone_consignment-000001 --set code=SSI-37 --set slab_length_mm=3200 --set slab_width_mm=1900 --set crack_count=1 --set inspection_cents=540.00 --set inspected_on=2028-05-04
manifestline --db demo.db entity create stone_gang_saw_run --set stone_consignment=stone_consignment-000001 --set code=SGSR-46 --set saw_name="Gang saw line two" --set slab_count=84 --set blade_count=62 --set sawing_cents=2360.00 --set run_on=2028-04-29
manifestline --db demo.db entity create stone_resin_treatment_batch --set stone_consignment=stone_consignment-000001 --set code=SRTB-55 --set resin_kind=epoxy --set slab_count=36 --set treatment_cents=920.00 --set treated_on=2028-05-02
manifestline --db demo.db entity create stone_aframe_transport_order --set stone_consignment=stone_consignment-000001 --set code=SATO-64 --set carrier_name="Heavy stone haulage" --set aframe_count=9 --set load_weight_grams=2160000000 --set transport_cents=3180.00 --set loaded_on=2028-05-07
manifestline --db demo.db entity create stone_warehouse_receipt --set stone_consignment=stone_consignment-000001 --set code=SWR-73 --set warehouse_name="Stone yard warehouse" --set crate_count=46 --set stored_weight_grams=3312000000 --set storage_cents=1260.00 --set received_on=2028-05-09
manifestline --db demo.db entity transition stone_consignment stone_consignment-000001 loaded
manifestline --db demo.db report run granite-marble-logistics-pipeline
manifestline --db demo.db report run granite-marble-logistics-by-stone-kind
manifestline --db demo.db report run granite-marble-logistics-crate-costs
manifestline --db demo.db analytics granite-marble-logistics-health
```

## 137. Leather hide logistics (leather_hide_logistics)

Worked leather-hide-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create leather_hide_consignment --set reference=LTH-194 --set hide_kind=bovine --set process_stage=wet_blue --set pallet_count=72 --set freight_cents=14100.00 --set ship_on=2028-04-10
manifestline --db demo.db entity create leather_hide_pallet_lot --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LHPL-17 --set grade_name="Selection grade two" --set hide_count=540 --set lot_weight_grams=486000000 --set lot_cents=2980.00 --set packed_on=2028-04-07
manifestline --db demo.db entity create leather_hide_grading_inspection --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LHGI-26 --set defect_count=17 --set thickness_mm=2 --set inspection_cents=660.00 --set inspected_on=2028-04-06
manifestline --db demo.db entity create leather_wet_blue_drum_batch --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LWDB-35 --set tannery_name="Riverside tannery" --set hide_count=1080 --set chrome_content_bp=390 --set tanning_cents=2240.00 --set tanned_on=2028-04-02
manifestline --db demo.db entity create leather_salted_hide_cure --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LSHC-44 --set salt_grams=54000000 --set cure_days=21 --set curing_cents=970.00 --set salted_on=2028-03-18
manifestline --db demo.db entity create leather_chrome_compliance_test --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LCCT-53 --set hexavalent_chrome_bp=1 --set sample_count=10 --set test_cents=580.00 --set tested_on=2028-04-05
manifestline --db demo.db entity create leather_warehouse_receipt --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LWR-62 --set warehouse_name="Tannery district warehouse" --set pallet_count=72 --set stored_weight_grams=1944000000 --set storage_cents=1030.00 --set received_on=2028-04-11
manifestline --db demo.db entity create leather_traceability_declaration --set leather_hide_consignment=leather_hide_consignment-000001 --set code=LTD-71 --set farm_count=86 --set traced_share_bp=8800 --set declaration_cents=490.00 --set verified_on=2028-04-04
manifestline --db demo.db entity transition leather_hide_consignment leather_hide_consignment-000001 loaded
manifestline --db demo.db report run leather-hide-logistics-pipeline
manifestline --db demo.db report run leather-hide-logistics-by-hide-kind
manifestline --db demo.db report run leather-hide-logistics-pallet-lot-costs
manifestline --db demo.db analytics leather-hide-logistics-health
```

## 138. Natural rubber logistics (natural_rubber_logistics)

Worked natural-rubber-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create natural_rubber_consignment --set reference=NRB-208 --set rubber_grade=tsr20 --set pack_form=bale --set bale_count=1260 --set freight_cents=16900.00 --set ship_on=2028-02-07
manifestline --db demo.db entity create natural_rubber_bale_lot --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRBL-14 --set wrap_kind=polythene --set bale_count=315 --set lot_weight_grams=1058400000 --set lot_cents=3420.00 --set packed_on=2028-02-04
manifestline --db demo.db entity create natural_rubber_dirt_content_test --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRDT-23 --set dirt_content_bp=11 --set volatile_matter_bp=62 --set sample_count=9 --set test_cents=510.00 --set tested_on=2028-02-03
manifestline --db demo.db entity create natural_rubber_latex_tank_loading --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRLT-32 --set dry_rubber_content_bp=6020 --set loaded_grams=480000000 --set ammonia_preserved=true --set loading_cents=1280.00 --set loaded_on=2028-02-06
manifestline --db demo.db entity create natural_rubber_smokehouse_run --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRSR-41 --set smokehouse_name="Estate smokehouse four" --set sheet_count=2400 --set run_hours=96 --set smoking_cents=1960.00 --set run_on=2028-01-30
manifestline --db demo.db entity create natural_rubber_warehouse_receipt --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRWR-50 --set warehouse_name="Port rubber warehouse" --set pallet_count=84 --set stored_weight_grams=4233600000 --set storage_cents=1420.00 --set received_on=2028-02-08
manifestline --db demo.db entity create natural_rubber_deforestation_declaration --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRDD-59 --set plot_count=137 --set geolocated_share_bp=9400 --set declaration_cents=680.00 --set verified_on=2028-02-02
manifestline --db demo.db entity create natural_rubber_price_fixation --set natural_rubber_consignment=natural_rubber_consignment-000001 --set code=NRPF-67 --set exchange=sicom --set contract_count=24 --set fixation_cents=590.00 --set fixed_on=2028-02-01
manifestline --db demo.db entity transition natural_rubber_consignment natural_rubber_consignment-000001 baled
manifestline --db demo.db report run natural-rubber-logistics-pipeline
manifestline --db demo.db report run natural-rubber-logistics-by-rubber-grade
manifestline --db demo.db report run natural-rubber-logistics-bale-lot-costs
manifestline --db demo.db analytics natural-rubber-logistics-health
```

## 139. Nickel logistics (nickel_logistics)

Worked nickel-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create nickel_consignment --set reference=NIC-310 --set product_form=cathode --set purity_grade=class_one --set drum_count=96 --set freight_cents=18750.00 --set ship_on=2027-10-04
manifestline --db demo.db entity create nickel_cathode_bundle --set nickel_consignment=nickel_consignment-000001 --set code=NCB-18 --set bundle_form=full_plate --set plate_count=42 --set bundle_weight_grams=151200000 --set bundle_cents=3940.00 --set packed_on=2027-10-02
manifestline --db demo.db entity create nickel_assay_certificate --set nickel_consignment=nickel_consignment-000001 --set code=NAC-27 --set laboratory_name="Harbour assay office" --set nickel_content_bp=9972 --set cobalt_content_bp=41 --set sample_count=6 --set assay_cents=720.00 --set sampled_on=2027-10-01
manifestline --db demo.db entity create nickel_drum_pack --set nickel_consignment=nickel_consignment-000001 --set code=NDP-33 --set drum_kind=steel_open_head --set drum_count=96 --set pack_weight_grams=24000000 --set moisture_barrier=true --set packing_cents=1410.00 --set packed_on=2027-10-03
manifestline --db demo.db entity create nickel_ferronickel_lot --set nickel_consignment=nickel_consignment-000001 --set code=NFL-44 --set furnace_name="Kestrel smelter line two" --set lot_weight_grams=880000000 --set nickel_grade_bp=2840 --set ingot_count=220 --set lot_cents=5120.00 --set cast_on=2027-09-28
manifestline --db demo.db entity create nickel_bonded_warehouse_receipt --set nickel_consignment=nickel_consignment-000001 --set code=NBW-52 --set warehouse_name="Exchange metals shed" --set pallet_count=30 --set stored_weight_grams=151200000 --set warrant_issued=true --set storage_cents=980.00 --set received_on=2027-10-05
manifestline --db demo.db entity create nickel_price_fixation --set nickel_consignment=nickel_consignment-000001 --set code=NPF-61 --set exchange=lme --set quotational_period=monthly_average --set contract_count=18 --set fixation_cents=840.00 --set fixed_on=2027-09-30
manifestline --db demo.db entity create nickel_security_escort --set nickel_consignment=nickel_consignment-000001 --set code=NSE-70 --set escort_firm="Meridian secure transit" --set guard_count=4 --set route_km=612 --set sealed_load=true --set escort_cents=2650.00 --set escorted_on=2027-10-04
manifestline --db demo.db entity transition nickel_consignment nickel_consignment-000001 loaded
manifestline --db demo.db report run nickel-logistics-pipeline
manifestline --db demo.db report run nickel-logistics-by-product-form
manifestline --db demo.db report run nickel-logistics-bundle-costs
manifestline --db demo.db analytics nickel-logistics-health
```

## 140. Ship recycling operations (ship_recycling_operations)

Worked ship-recycling-operations records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ship_recycling_project --set reference=SRP-088 --set vessel_kind=bulk_carrier --set yard_name="Green tide recycling yard" --set lightweight_grams=18400000000 --set freight_cents=17400.00 --set contracted_on=2029-01-08
manifestline --db demo.db entity create ship_recycling_inventory --set ship_recycling_project=ship_recycling_project-000001 --set code=SRI-17 --set hazard_count=214 --set asbestos_grams=3800000 --set inventory_cents=1960.00 --set surveyed_on=2029-01-15
manifestline --db demo.db entity create ship_recycling_steel_lot --set ship_recycling_project=ship_recycling_project-000001 --set code=SRSL-26 --set steel_form=rerollable --set lot_weight_grams=2400000000 --set lot_cents=6840.00 --set cut_on=2029-03-12
manifestline --db demo.db entity create ship_recycling_equipment_resale --set ship_recycling_project=ship_recycling_project-000001 --set code=SRER-35 --set equipment_kind=generator --set unit_count=3 --set resale_cents=4720.00 --set removed_on=2029-02-19
manifestline --db demo.db entity create ship_recycling_waste_disposal --set ship_recycling_project=ship_recycling_project-000001 --set code=SRWD-44 --set waste_kind=oily_sludge --set waste_grams=124000000 --set disposal_cents=2380.00 --set collected_on=2029-02-26
manifestline --db demo.db entity create ship_recycling_gas_free_certificate --set ship_recycling_project=ship_recycling_project-000001 --set code=SRGF-53 --set tank_count=18 --set oxygen_bp=2090 --set certificate_cents=710.00 --set tested_on=2029-01-22
manifestline --db demo.db entity create ship_recycling_delivery_voyage --set ship_recycling_project=ship_recycling_project-000001 --set code=SRDV-62 --set delivery_crew_count=14 --set voyage_days=23 --set delivery_cents=5240.00 --set sailed_on=2029-01-29
manifestline --db demo.db entity create ship_recycling_completion_statement --set ship_recycling_project=ship_recycling_project-000001 --set code=SRCS-71 --set recovery_bp=9640 --set statement_cents=390.00 --set issued_on=2029-06-18
manifestline --db demo.db entity transition ship_recycling_project ship_recycling_project-000001 beached
manifestline --db demo.db report run ship-recycling-operations-pipeline
manifestline --db demo.db report run ship-recycling-operations-by-vessel-kind
manifestline --db demo.db report run ship-recycling-operations-steel-lot-costs
manifestline --db demo.db analytics ship-recycling-operations-health
```

## 141. Shipping emissions trading (shipping_emissions_trading)

Worked shipping-emissions-trading records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create emissions_voyage_account --set reference=ETS-612 --set scheme=eu_ets --set vessel_name="MV Northern Gale" --set voyage_count=48 --set freight_cents=31200.00 --set opened_on=2028-11-06
manifestline --db demo.db entity create emissions_allowance_purchase --set emissions_voyage_account=emissions_voyage_account-000001 --set code=EAP-19 --set allowance_kind=spot --set allowance_count=12400 --set purchase_cents=964000.00 --set executed_on=2028-11-13
manifestline --db demo.db entity create emissions_monitoring_report --set emissions_voyage_account=emissions_voyage_account-000001 --set code=EMR-28 --set fuel_grams=3840000000 --set co2_grams=11960000000 --set report_cents=840.00 --set submitted_on=2029-01-20
manifestline --db demo.db entity create emissions_fuel_intensity_pool --set emissions_voyage_account=emissions_voyage_account-000001 --set code=EFIP-37 --set pool_name="North sea compliance pool" --set vessel_count=12 --set surplus_bp=340 --set pooling_cents=1260.00 --set formed_on=2028-12-04
manifestline --db demo.db entity create emissions_surcharge_invoice --set emissions_voyage_account=emissions_voyage_account-000001 --set code=ESI-46 --set customer_name="Acme exports" --set surcharge_bp=275 --set invoice_cents=4120.00 --set issued_on=2028-11-20
manifestline --db demo.db entity create emissions_verifier_engagement --set emissions_voyage_account=emissions_voyage_account-000001 --set code=EVE-55 --set verifier_name="Maritime assurance group" --set audit_day_count=6 --set engagement_cents=2180.00 --set engaged_on=2028-11-27
manifestline --db demo.db entity create emissions_allowance_surrender --set emissions_voyage_account=emissions_voyage_account-000001 --set code=EAS-64 --set allowance_count=11960 --set shortfall_count=0 --set surrender_cents=460.00 --set submitted_on=2029-03-18
manifestline --db demo.db entity create emissions_biofuel_claim --set emissions_voyage_account=emissions_voyage_account-000001 --set code=EBC-73 --set fuel_kind=hvo --set saving_bp=8200 --set claim_cents=1540.00 --set claimed_on=2028-12-15
manifestline --db demo.db entity transition emissions_voyage_account emissions_voyage_account-000001 monitored
manifestline --db demo.db report run shipping-emissions-trading-pipeline
manifestline --db demo.db report run shipping-emissions-trading-by-scheme
manifestline --db demo.db report run shipping-emissions-trading-allowance-purchase-costs
manifestline --db demo.db analytics shipping-emissions-trading-health
```

## 142. Solar panel logistics (solar_panel_logistics)

Worked solar-panel-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create solar_panel_consignment --set reference=SOL-529 --set module_kind=bifacial --set pallet_count=58 --set module_count=1856 --set freight_cents=22800.00 --set ship_on=2028-06-05
manifestline --db demo.db entity create solar_panel_pallet_lot --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SPPL-16 --set module_count=464 --set lot_weight_grams=139200000 --set corner_protected=true --set lot_cents=2640.00 --set packed_on=2028-06-02
manifestline --db demo.db entity create solar_panel_flash_test --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SPFT-25 --set rated_watts=550 --set measured_watts=546 --set sample_count=24 --set test_cents=730.00 --set tested_on=2028-06-01
manifestline --db demo.db entity create solar_panel_microcrack_inspection --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SPMI-34 --set imaged_count=464 --set cracked_count=3 --set inspection_cents=880.00 --set inspected_on=2028-06-03
manifestline --db demo.db entity create solar_inverter_crate --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SIC-43 --set inverter_kind=string --set unit_count=14 --set crate_weight_grams=98000000 --set crating_cents=1170.00 --set packed_on=2028-06-02
manifestline --db demo.db entity create solar_mounting_structure_bundle --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SMSB-52 --set structure_kind=single_axis_tracker --set bundle_count=26 --set bundle_weight_grams=312000000 --set bundle_cents=2030.00 --set bundled_on=2028-06-04
manifestline --db demo.db entity create solar_panel_warehouse_receipt --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SPWR-61 --set warehouse_name="Renewables logistics hub" --set pallet_count=58 --set stored_weight_grams=556800000 --set storage_cents=1090.00 --set received_on=2028-06-06
manifestline --db demo.db entity create solar_panel_warranty_registration --set solar_panel_consignment=solar_panel_consignment-000001 --set code=SPWRG-70 --set serial_count=1856 --set warranty_years=25 --set registration_cents=310.00 --set registered_on=2028-06-05
manifestline --db demo.db entity transition solar_panel_consignment solar_panel_consignment-000001 loaded
manifestline --db demo.db report run solar-panel-logistics-pipeline
manifestline --db demo.db report run solar-panel-logistics-by-module-kind
manifestline --db demo.db report run solar-panel-logistics-inverter-crate-costs
manifestline --db demo.db analytics solar-panel-logistics-health
```

## 143. Spice trade logistics (spice_trade_logistics)

Worked spice-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create spice_consignment --set reference=SPC-356 --set spice_kind=black_pepper --set pack_form=jute_bag --set bag_count=880 --set freight_cents=12400.00 --set ship_on=2028-03-06
manifestline --db demo.db entity create spice_bag_lot --set spice_consignment=spice_consignment-000001 --set code=SBL-12 --set grade_name="Bold grade five fifty" --set bag_count=220 --set lot_weight_grams=550000000 --set lot_cents=2760.00 --set packed_on=2028-03-03
manifestline --db demo.db entity create spice_steam_sterilisation_run --set spice_consignment=spice_consignment-000001 --set code=SSS-21 --set plant_name="Highlands sterilisation plant" --set batch_grams=440000000 --set run_hours=14 --set sterilisation_cents=1580.00 --set run_on=2028-03-01
manifestline --db demo.db entity create spice_residue_test --set spice_consignment=spice_consignment-000001 --set code=SRT-30 --set analyte_count=420 --set detection_bp=3 --set sample_count=8 --set test_cents=940.00 --set tested_on=2028-03-02
manifestline --db demo.db entity create spice_grinding_batch --set spice_consignment=spice_consignment-000001 --set code=SGB-39 --set mesh_size_mm=1 --set batch_grams=180000000 --set volatile_oil_bp=310 --set grinding_cents=1210.00 --set ground_on=2028-03-04
manifestline --db demo.db entity create spice_auction_lot --set spice_consignment=spice_consignment-000001 --set code=SAL-48 --set auction_centre="Hill district spice exchange" --set bag_count=140 --set lot_weight_grams=98000000 --set hammer_cents=3650.00 --set auctioned_on=2028-02-27
manifestline --db demo.db entity create spice_warehouse_receipt --set spice_consignment=spice_consignment-000001 --set code=SWR-57 --set warehouse_name="Aroma bonded warehouse" --set pallet_count=56 --set stored_weight_grams=2200000000 --set storage_cents=890.00 --set received_on=2028-03-07
manifestline --db demo.db entity create spice_origin_certificate --set spice_consignment=spice_consignment-000001 --set code=SOC-66 --set origin_region="Western highlands" --set farm_count=214 --set certificate_cents=340.00 --set issued_on=2028-03-02
manifestline --db demo.db entity transition spice_consignment spice_consignment-000001 packed
manifestline --db demo.db report run spice-trade-logistics-pipeline
manifestline --db demo.db report run spice-trade-logistics-by-spice-kind
manifestline --db demo.db report run spice-trade-logistics-bag-lot-costs
manifestline --db demo.db analytics spice-trade-logistics-health
```

## 144. Tobacco leaf logistics (tobacco_leaf_logistics)

Worked tobacco-leaf-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create tobacco_leaf_consignment --set reference=TOB-127 --set leaf_kind=flue_cured --set pack_form=case --set case_count=640 --set freight_cents=15800.00 --set ship_on=2028-01-12
manifestline --db demo.db entity create tobacco_leaf_case_pack --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TCP-15 --set grade_name="Orange leaf grade two" --set case_count=160 --set pack_weight_grams=320000000 --set packing_cents=1670.00 --set packed_on=2028-01-09
manifestline --db demo.db entity create tobacco_leaf_moisture_test --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TMT-24 --set moisture_bp=1240 --set sample_count=12 --set test_cents=390.00 --set tested_on=2028-01-08
manifestline --db demo.db entity create tobacco_leaf_redrying_run --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TRR-31 --set plant_name="Riverbend redrying plant" --set throughput_grams=640000000 --set run_hours=48 --set redrying_cents=2890.00 --set run_on=2028-01-05
manifestline --db demo.db entity create tobacco_leaf_auction_lot --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TAL-46 --set auction_floor="Central auction floor" --set bale_count=210 --set lot_weight_grams=210000000 --set hammer_cents=4410.00 --set auctioned_on=2028-01-03
manifestline --db demo.db entity create tobacco_leaf_fumigation_treatment --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TFT-58 --set fumigant=phosphine --set exposure_hours=120 --set treatment_cents=820.00 --set treated_on=2028-01-10
manifestline --db demo.db entity create tobacco_leaf_bonded_warehouse_receipt --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TBW-64 --set warehouse_name="Bonded leaf warehouse" --set case_count=640 --set stored_weight_grams=1280000000 --set storage_cents=1180.00 --set received_on=2028-01-13
manifestline --db demo.db entity create tobacco_leaf_excise_movement --set tobacco_leaf_consignment=tobacco_leaf_consignment-000001 --set code=TEM-73 --set guarantee_cents=9600.00 --set duty_bp=1450 --set movement_cents=520.00 --set declared_on=2028-01-11
manifestline --db demo.db entity transition tobacco_leaf_consignment tobacco_leaf_consignment-000001 packed
manifestline --db demo.db report run tobacco-leaf-logistics-pipeline
manifestline --db demo.db report run tobacco-leaf-logistics-by-leaf-kind
manifestline --db demo.db report run tobacco-leaf-logistics-case-pack-costs
manifestline --db demo.db analytics tobacco-leaf-logistics-health
```

## 145. Wool trade logistics (wool_trade_logistics)

Worked wool-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create wool_consignment --set reference=WOL-173 --set wool_kind=merino --set micron_class=superfine --set bale_count=420 --set freight_cents=13200.00 --set ship_on=2028-09-04
manifestline --db demo.db entity create wool_bale_lot --set wool_consignment=wool_consignment-000001 --set code=WBL-14 --set brand_name="High country merino" --set bale_count=105 --set lot_weight_grams=189000000 --set lot_cents=2440.00 --set packed_on=2028-09-01
manifestline --db demo.db entity create wool_core_test_certificate --set wool_consignment=wool_consignment-000001 --set code=WCTC-23 --set yield_bp=6840 --set vegetable_matter_bp=120 --set sample_count=16 --set test_cents=670.00 --set tested_on=2028-08-31
manifestline --db demo.db entity create wool_auction_lot --set wool_consignment=wool_consignment-000001 --set code=WAL-32 --set sale_centre="Southern wool exchange" --set bale_count=84 --set lot_weight_grams=151200000 --set hammer_cents=3980.00 --set auctioned_on=2028-08-29
manifestline --db demo.db entity create wool_scouring_run --set wool_consignment=wool_consignment-000001 --set code=WSR-41 --set scour_name="Riverbend wool scour" --set greasy_grams=756000000 --set clean_grams=517000000 --set scouring_cents=2310.00 --set run_on=2028-09-06
manifestline --db demo.db entity create wool_mulesing_declaration --set wool_consignment=wool_consignment-000001 --set code=WMD-50 --set status_kind=non_mulesed --set farm_count=38 --set declaration_cents=290.00 --set declared_on=2028-08-30
manifestline --db demo.db entity create wool_warehouse_receipt --set wool_consignment=wool_consignment-000001 --set code=WWR-59 --set warehouse_name="Wool store warehouse" --set bale_count=420 --set stored_weight_grams=756000000 --set storage_cents=940.00 --set received_on=2028-09-05
manifestline --db demo.db entity create wool_dumping_order --set wool_consignment=wool_consignment-000001 --set code=WDO-68 --set bale_count=420 --set dumped_weight_grams=529200000 --set dumping_cents=1120.00 --set ordered_on=2028-09-03
manifestline --db demo.db entity transition wool_consignment wool_consignment-000001 baled
manifestline --db demo.db report run wool-trade-logistics-pipeline
manifestline --db demo.db report run wool-trade-logistics-by-wool-kind
manifestline --db demo.db report run wool-trade-logistics-bale-lot-costs
manifestline --db demo.db analytics wool-trade-logistics-health
```

## 146. Lithium brine logistics (lithium_brine_logistics)

Worked lithium-brine-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create lithium_brine_consignment --set reference=LIB-241 --set brine_kind=salar --set product_form=carbonate --set tanker_count=18 --set freight_cents=14850.00 --set ship_on=2028-11-06
manifestline --db demo.db entity create lithium_carbonate_lot --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LCL-11 --set plant_name="Salar carbonate plant" --set bag_count=640 --set lot_weight_grams=16000000 --set lot_cents=3120.00 --set packed_on=2028-11-02
manifestline --db demo.db entity create lithium_brine_assay_certificate --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LBAC-19 --set lithium_grade_bp=610 --set impurity_bp=840 --set sample_count=24 --set test_cents=880.00 --set tested_on=2028-10-29
manifestline --db demo.db entity create lithium_evaporation_pond_batch --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LEPB-27 --set pond_stage=secondary --set evaporation_method=solar --set brine_source=salar --set pond_count=42 --set brine_grams=920000000 --set evaporation_cents=1960.00 --set started_on=2028-08-14
manifestline --db demo.db entity create lithium_hydroxide_conversion_run --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LHCR-35 --set converter_name="Antofagasta conversion works" --set feed_grams=24000000 --set output_grams=19800000 --set conversion_cents=2640.00 --set run_on=2028-11-09
manifestline --db demo.db entity create lithium_export_permit_declaration --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LEPD-43 --set permit_kind=strategic --set shipment_count=6 --set declaration_cents=470.00 --set declared_on=2028-10-31
manifestline --db demo.db entity create lithium_brine_tank_receipt --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LBTR-51 --set terminal_name="Mejillones brine terminal" --set tank_count=9 --set stored_grams=450000000 --set storage_cents=1210.00 --set received_on=2028-11-04
manifestline --db demo.db entity create lithium_isotank_loading_order --set lithium_brine_consignment=lithium_brine_consignment-000001 --set code=LILO-59 --set container_count=36 --set loaded_grams=864000000 --set loading_cents=1580.00 --set ordered_on=2028-11-05
manifestline --db demo.db entity transition lithium_brine_consignment lithium_brine_consignment-000001 pumped
manifestline --db demo.db report run lithium-brine-logistics-pipeline
manifestline --db demo.db report run lithium-brine-logistics-by-brine-kind
manifestline --db demo.db report run lithium-brine-logistics-lithium-carbonate-lot-costs
manifestline --db demo.db analytics lithium-brine-logistics-health
```

## 147. Rare earth logistics (rare_earth_logistics)

Worked rare-earth-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create rare_earth_consignment --set reference=REE-317 --set oxide_kind=neodymium --set separation_stage=separated_oxide --set drum_count=380 --set freight_cents=22100.00 --set ship_on=2029-02-12
manifestline --db demo.db entity create rare_earth_oxide_lot --set rare_earth_consignment=rare_earth_consignment-000001 --set code=REOL-13 --set refinery_name="Kuantan separation refinery" --set drum_count=190 --set lot_weight_grams=47500000 --set lot_cents=4860.00 --set packed_on=2029-02-08
manifestline --db demo.db entity create rare_earth_purity_assay --set rare_earth_consignment=rare_earth_consignment-000001 --set code=REPA-21 --set purity_bp=9950 --set impurity_bp=38 --set sample_count=30 --set test_cents=1420.00 --set tested_on=2029-02-05
manifestline --db demo.db entity create rare_earth_separation_run --set rare_earth_consignment=rare_earth_consignment-000001 --set code=RESR-29 --set plant_name="Narva separation plant" --set feed_grams=68000000 --set oxide_grams=21400000 --set separation_cents=3580.00 --set run_on=2029-02-15
manifestline --db demo.db entity create rare_earth_export_quota_declaration --set rare_earth_consignment=rare_earth_consignment-000001 --set code=REQD-37 --set quota_kind=export --set licence_count=4 --set declaration_cents=690.00 --set declared_on=2029-02-01
manifestline --db demo.db entity create rare_earth_bonded_warehouse_receipt --set rare_earth_consignment=rare_earth_consignment-000001 --set code=REBWR-45 --set warehouse_name="Rotterdam bonded metals store" --set drum_count=380 --set stored_weight_grams=95000000 --set storage_cents=1730.00 --set received_on=2029-02-10
manifestline --db demo.db entity create rare_earth_magnet_alloy_batch --set rare_earth_consignment=rare_earth_consignment-000001 --set code=REMAB-53 --set alloy_kind=ndfeb --set coating_kind=nickel --set batch_count=12 --set alloy_grams=9600000 --set alloy_cents=4290.00 --set cast_on=2029-02-18
manifestline --db demo.db entity create rare_earth_bulk_bag_order --set rare_earth_consignment=rare_earth_consignment-000001 --set code=REBBO-61 --set bag_count=240 --set bagged_grams=240000000 --set bagging_cents=990.00 --set ordered_on=2029-02-11
manifestline --db demo.db entity transition rare_earth_consignment rare_earth_consignment-000001 packed
manifestline --db demo.db report run rare-earth-logistics-pipeline
manifestline --db demo.db report run rare-earth-logistics-by-oxide-kind
manifestline --db demo.db report run rare-earth-logistics-rare-earth-oxide-lot-costs
manifestline --db demo.db analytics rare-earth-logistics-health
```

## 148. Graphite logistics (graphite_logistics)

Worked graphite-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create graphite_consignment --set reference=GRA-428 --set graphite_kind=flake --set mesh_class=medium --set bag_count=1200 --set freight_cents=8600.00 --set ship_on=2028-06-19
manifestline --db demo.db entity create graphite_flake_lot --set graphite_consignment=graphite_consignment-000001 --set code=GFL-15 --set mine_name="Balama graphite mine" --set bag_count=600 --set lot_weight_grams=600000000 --set lot_cents=2380.00 --set packed_on=2028-06-15
manifestline --db demo.db entity create graphite_carbon_assay --set graphite_consignment=graphite_consignment-000001 --set code=GCA-23 --set carbon_bp=9640 --set ash_bp=210 --set sample_count=18 --set test_cents=540.00 --set tested_on=2028-06-12
manifestline --db demo.db entity create graphite_spheronisation_run --set graphite_consignment=graphite_consignment-000001 --set code=GSR-31 --set plant_name="Vittangi spheronisation plant" --set feed_grams=180000000 --set spherical_grams=126000000 --set processing_cents=2870.00 --set run_on=2028-06-22
manifestline --db demo.db entity create graphite_export_control_declaration --set graphite_consignment=graphite_consignment-000001 --set code=GECD-39 --set control_kind=battery_grade --set licence_count=3 --set declaration_cents=380.00 --set declared_on=2028-06-10
manifestline --db demo.db entity create graphite_warehouse_receipt --set graphite_consignment=graphite_consignment-000001 --set code=GWR-47 --set warehouse_name="Qingdao graphite warehouse" --set pallet_count=480 --set stored_weight_grams=1200000000 --set storage_cents=1080.00 --set received_on=2028-06-17
manifestline --db demo.db entity create graphite_anode_material_batch --set graphite_consignment=graphite_consignment-000001 --set code=GAMB-55 --set anode_kind=blend --set coating_kind=pitch --set batch_count=20 --set material_grams=400000000 --set material_cents=5120.00 --set blended_on=2028-06-25
manifestline --db demo.db entity create graphite_bulk_bag_filling_order --set graphite_consignment=graphite_consignment-000001 --set code=GBBFO-63 --set bag_count=1200 --set filled_grams=1200000000 --set filling_cents=840.00 --set ordered_on=2028-06-18
manifestline --db demo.db entity transition graphite_consignment graphite_consignment-000001 bagged
manifestline --db demo.db report run graphite-logistics-pipeline
manifestline --db demo.db report run graphite-logistics-by-graphite-kind
manifestline --db demo.db report run graphite-logistics-graphite-flake-lot-costs
manifestline --db demo.db analytics graphite-logistics-health
```

## 149. Phosphate logistics (phosphate_logistics)

Worked phosphate-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create phosphate_consignment --set reference=PHO-512 --set phosphate_kind=rock --set grade_class=premium --set parcel_count=14 --set freight_cents=17400.00 --set ship_on=2029-05-07
manifestline --db demo.db entity create phosphate_rock_lot --set phosphate_consignment=phosphate_consignment-000001 --set code=PRL-17 --set mine_name="Khouribga phosphate mine" --set parcel_count=7 --set lot_weight_grams=42000000000 --set lot_cents=6640.00 --set loaded_on=2029-05-03
manifestline --db demo.db entity create phosphate_p2o5_assay --set phosphate_consignment=phosphate_consignment-000001 --set code=PPA-25 --set p2o5_bp=3250 --set moisture_bp=180 --set sample_count=40 --set test_cents=610.00 --set tested_on=2029-04-28
manifestline --db demo.db entity create phosphate_beneficiation_run --set phosphate_consignment=phosphate_consignment-000001 --set code=PBR-33 --set plant_name="Jorf Lasfar beneficiation plant" --set feed_grams=90000000000 --set concentrate_grams=58000000000 --set beneficiation_cents=4020.00 --set run_on=2029-05-10
manifestline --db demo.db entity create phosphate_cadmium_declaration --set phosphate_consignment=phosphate_consignment-000001 --set code=PCD-41 --set cadmium_class=low --set lot_count=14 --set declaration_cents=290.00 --set declared_on=2029-04-30
manifestline --db demo.db entity create phosphate_silo_storage_receipt --set phosphate_consignment=phosphate_consignment-000001 --set code=PSSR-49 --set silo_name="Safi phosphate silo" --set cell_count=22 --set stored_grams=66000000000 --set storage_cents=1890.00 --set received_on=2029-05-05
manifestline --db demo.db entity create phosphate_fertilizer_blending_batch --set phosphate_consignment=phosphate_consignment-000001 --set code=PFBB-57 --set blend_kind=dap --set nutrient_class=high --set batch_count=16 --set blend_grams=32000000000 --set blending_cents=4480.00 --set blended_on=2029-05-14
manifestline --db demo.db entity create phosphate_bulk_vessel_loading_order --set phosphate_consignment=phosphate_consignment-000001 --set code=PBVLO-65 --set hold_count=7 --set loaded_grams=84000000000 --set loading_cents=2260.00 --set ordered_on=2029-05-06
manifestline --db demo.db entity transition phosphate_consignment phosphate_consignment-000001 loaded
manifestline --db demo.db report run phosphate-logistics-pipeline
manifestline --db demo.db report run phosphate-logistics-by-phosphate-kind
manifestline --db demo.db report run phosphate-logistics-phosphate-rock-lot-costs
manifestline --db demo.db analytics phosphate-logistics-health
```

## 150. Potash logistics (potash_logistics)

Worked potash-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create potash_consignment --set reference=POT-603 --set potash_kind=mop --set grade_class=granular --set bag_count=2400 --set freight_cents=11900.00 --set ship_on=2028-09-21
manifestline --db demo.db entity create potash_granular_lot --set potash_consignment=potash_consignment-000001 --set code=PGL-19 --set mine_name="Esterhazy potash mine" --set wagon_count=110 --set lot_weight_grams=11000000000 --set lot_cents=3910.00 --set loaded_on=2028-09-17
manifestline --db demo.db entity create potash_k2o_assay --set potash_consignment=potash_consignment-000001 --set code=PKA-27 --set k2o_bp=6050 --set chloride_bp=4620 --set sample_count=26 --set test_cents=470.00 --set tested_on=2028-09-14
manifestline --db demo.db entity create potash_flotation_run --set potash_consignment=potash_consignment-000001 --set code=PFR-35 --set plant_name="Bethune flotation plant" --set feed_grams=54000000000 --set concentrate_grams=19000000000 --set flotation_cents=3180.00 --set run_on=2028-09-24
manifestline --db demo.db entity create potash_origin_declaration --set potash_consignment=potash_consignment-000001 --set code=POD-43 --set origin_kind=solution_mined --set lot_count=9 --set declaration_cents=240.00 --set declared_on=2028-09-15
manifestline --db demo.db entity create potash_warehouse_receipt --set potash_consignment=potash_consignment-000001 --set code=PWR-51 --set warehouse_name="Vancouver potash warehouse" --set bay_count=18 --set stored_weight_grams=36000000000 --set storage_cents=1410.00 --set received_on=2028-09-19
manifestline --db demo.db entity create potash_fertilizer_blend_batch --set potash_consignment=potash_consignment-000001 --set code=PFBB-59 --set blend_kind=npk --set coating_kind=anti_caking --set batch_count=15 --set blend_grams=15000000000 --set blending_cents=2760.00 --set blended_on=2028-09-27
manifestline --db demo.db entity create potash_rail_wagon_order --set potash_consignment=potash_consignment-000001 --set code=PRWO-67 --set wagon_count=110 --set loaded_grams=11000000000 --set wagon_cents=1320.00 --set ordered_on=2028-09-20
manifestline --db demo.db entity transition potash_consignment potash_consignment-000001 bagged
manifestline --db demo.db report run potash-logistics-pipeline
manifestline --db demo.db report run potash-logistics-by-potash-kind
manifestline --db demo.db report run potash-logistics-potash-granular-lot-costs
manifestline --db demo.db analytics potash-logistics-health
```

## 151. Ammonia logistics (ammonia_logistics)

Worked ammonia-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ammonia_consignment --set reference=AMM-714 --set ammonia_kind=blue --set cargo_form=refrigerated --set tank_count=12 --set freight_cents=19800.00 --set ship_on=2029-08-16
manifestline --db demo.db entity create ammonia_refrigerated_lot --set ammonia_consignment=ammonia_consignment-000001 --set code=ARL-21 --set plant_name="Point Lisas ammonia plant" --set tank_count=6 --set lot_weight_grams=30000000000 --set lot_cents=5730.00 --set loaded_on=2029-08-12
manifestline --db demo.db entity create ammonia_purity_assay --set ammonia_consignment=ammonia_consignment-000001 --set code=APA-29 --set purity_bp=9980 --set water_bp=12 --set sample_count=14 --set test_cents=730.00 --set tested_on=2029-08-09
manifestline --db demo.db entity create ammonia_synthesis_run --set ammonia_consignment=ammonia_consignment-000001 --set code=ASR-37 --set plant_name="Sluiskil synthesis plant" --set feed_gas_grams=44000000000 --set ammonia_grams=38000000000 --set synthesis_cents=6940.00 --set run_on=2029-08-20
manifestline --db demo.db entity create ammonia_hazard_declaration --set ammonia_consignment=ammonia_consignment-000001 --set code=AHD-45 --set hazard_class=toxic_gas --set shipment_count=5 --set declaration_cents=520.00 --set declared_on=2029-08-08
manifestline --db demo.db entity create ammonia_sphere_storage_receipt --set ammonia_consignment=ammonia_consignment-000001 --set code=ASSR-53 --set terminal_name="Wilhelmshaven ammonia terminal" --set sphere_count=8 --set stored_grams=24000000000 --set storage_cents=1640.00 --set received_on=2029-08-14
manifestline --db demo.db entity create ammonia_cracking_batch --set ammonia_consignment=ammonia_consignment-000001 --set code=ACB-61 --set cracker_kind=catalytic --set hydrogen_grade=fuel_cell --set batch_count=10 --set hydrogen_grams=5100000000 --set cracking_cents=3810.00 --set cracked_on=2029-08-23
manifestline --db demo.db entity create ammonia_tank_container_order --set ammonia_consignment=ammonia_consignment-000001 --set code=ATCO-69 --set container_count=48 --set filled_grams=960000000 --set filling_cents=1170.00 --set ordered_on=2029-08-15
manifestline --db demo.db entity transition ammonia_consignment ammonia_consignment-000001 loaded
manifestline --db demo.db report run ammonia-logistics-pipeline
manifestline --db demo.db report run ammonia-logistics-by-ammonia-kind
manifestline --db demo.db report run ammonia-logistics-ammonia-refrigerated-lot-costs
manifestline --db demo.db analytics ammonia-logistics-health
```

## 152. Methanol logistics (methanol_logistics)

Worked methanol-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create methanol_consignment --set reference=MTH-481 --set grade_kind=aa_grade --set carriage_kind=chemical_tanker --set tank_count=6 --set freight_cents=48250.00 --set load_on=2028-11-14
manifestline --db demo.db entity create methanol_shore_tank_lot --set methanol_consignment=methanol_consignment-000001 --set code=MSTL-31 --set terminal_name="North jetty tank farm" --set tank_count=4 --set lot_weight_grams=18400000000 --set lot_cents=6120.00 --set received_on=2028-11-10
manifestline --db demo.db entity create methanol_purity_assay --set methanol_consignment=methanol_consignment-000001 --set code=MPA-42 --set purity_bp=9985 --set water_content_bp=42 --set sample_count=12 --set assay_cents=845.00 --set sampled_on=2028-11-09
manifestline --db demo.db entity create methanol_tank_cleaning_certificate --set methanol_consignment=methanol_consignment-000001 --set code=MTCC-53 --set cleaning_kind=methanol_rinse --set previous_cargo="Vegetable oil" --set tank_count=6 --set cleaning_cents=2980.00 --set cleaned_on=2028-11-08
manifestline --db demo.db entity create methanol_vapour_recovery_record --set methanol_consignment=methanol_consignment-000001 --set code=MVRR-64 --set recovery_method=vapour_return_line --set recovered_grams=9200000 --set recovery_bp=9640 --set recovery_cents=1760.00 --set recovered_on=2028-11-14
manifestline --db demo.db entity create methanol_dangerous_goods_declaration --set methanol_consignment=methanol_consignment-000001 --set code=MDGD-75 --set hazard_class=flammable_toxic --set un_code=UN1230 --set package_count=240 --set declaration_cents=385.00 --set declared_on=2028-11-07
manifestline --db demo.db entity create methanol_tank_farm_receipt --set methanol_consignment=methanol_consignment-000001 --set code=MTFR-86 --set tank_farm_name="Harbour chemical terminal" --set tank_count=6 --set stored_weight_grams=18400000000 --set storage_cents=4550.00 --set received_on=2028-11-11
manifestline --db demo.db entity create methanol_bunkering_delivery --set methanol_consignment=methanol_consignment-000001 --set code=MBD-97 --set vessel_name="MV Aurora Star" --set hose_count=3 --set delivery_grams=2400000000 --set bunkering_cents=6890.00 --set delivered_on=2028-11-16
manifestline --db demo.db entity transition methanol_consignment methanol_consignment-000001 loaded
manifestline --db demo.db report run methanol-logistics-pipeline
manifestline --db demo.db report run methanol-logistics-by-grade-kind
manifestline --db demo.db report run methanol-logistics-shore-tank-lot-costs
manifestline --db demo.db analytics methanol-logistics-health
```

## 153. Soda ash logistics (soda_ash_logistics)

Worked soda-ash-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create soda_ash_consignment --set reference=SDA-274 --set soda_kind=dense --set pack_kind=big_bag --set bag_count=18400 --set freight_cents=27600.00 --set ship_on=2029-02-18
manifestline --db demo.db entity create soda_ash_silo_lot --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SASL-21 --set plant_name="Lakeside soda works" --set bag_count=9200 --set lot_weight_grams=9200000000 --set lot_cents=3840.00 --set siloed_on=2029-02-12
manifestline --db demo.db entity create soda_ash_assay_certificate --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SAA-32 --set purity_bp=9940 --set chloride_bp=85 --set sample_count=18 --set assay_cents=592.00 --set tested_on=2029-02-11
manifestline --db demo.db entity create soda_ash_bagging_run --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SABR-43 --set bag_kind=woven_pp --set bag_count=18400 --set filled_grams=9200000000 --set bagging_cents=2470.00 --set run_on=2029-02-15
manifestline --db demo.db entity create soda_ash_caking_inspection --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SACI-54 --set moisture_bp=38 --set caked_bag_count=126 --set inspection_cents=413.00 --set inspected_on=2029-02-16
manifestline --db demo.db entity create soda_ash_export_declaration --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SAED-65 --set end_use_kind=glass_making --set document_count=9 --set declaration_cents=274.00 --set filed_on=2029-02-10
manifestline --db demo.db entity create soda_ash_warehouse_receipt --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SAWR-76 --set warehouse_name="Portside dry bulk store" --set bag_count=18400 --set stored_weight_grams=9200000000 --set storage_cents=1680.00 --set received_on=2029-02-17
manifestline --db demo.db entity create soda_ash_bulk_loading_order --set soda_ash_consignment=soda_ash_consignment-000001 --set code=SABL-87 --set hold_count=5 --set loaded_grams=4600000000 --set loading_cents=3190.00 --set ordered_on=2029-02-19
manifestline --db demo.db entity transition soda_ash_consignment soda_ash_consignment-000001 bagged
manifestline --db demo.db report run soda-ash-logistics-pipeline
manifestline --db demo.db report run soda-ash-logistics-by-soda-kind
manifestline --db demo.db report run soda-ash-logistics-silo-lot-costs
manifestline --db demo.db analytics soda-ash-logistics-health
```

## 154. Salt bulk logistics (salt_bulk_logistics)

Worked salt-bulk-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create salt_bulk_consignment --set reference=SLT-619 --set salt_kind=solar_salt --set grade_kind=chlor_alkali --set hold_count=5 --set freight_cents=19350.00 --set ship_on=2028-06-22
manifestline --db demo.db entity create salt_stockpile_lot --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SSPL-18 --set salt_pan_name="Kestrel salt pans" --set pile_count=7 --set lot_weight_grams=28500000000 --set lot_cents=4280.00 --set harvested_on=2028-06-15
manifestline --db demo.db entity create salt_purity_assay --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SPA-29 --set sodium_chloride_bp=9860 --set moisture_bp=210 --set sample_count=24 --set assay_cents=476.00 --set tested_on=2028-06-16
manifestline --db demo.db entity create salt_washing_run --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SWR-30 --set brine_grams=3200000000 --set washed_grams=27100000000 --set washing_cents=2640.00 --set run_on=2028-06-18
manifestline --db demo.db entity create salt_iodisation_batch --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SIB-41 --set dosage_bp=32 --set bag_count=6400 --set batch_grams=320000000 --set iodisation_cents=1180.00 --set batched_on=2028-06-19
manifestline --db demo.db entity create salt_food_safety_declaration --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SFSD-52 --set standard_kind=food_grade --set certificate_count=11 --set declaration_cents=239.00 --set declared_on=2028-06-14
manifestline --db demo.db entity create salt_silo_receipt --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SSR-63 --set silo_name="Estuary salt silos" --set cell_count=8 --set stored_weight_grams=14250000000 --set storage_cents=1320.00 --set received_on=2028-06-20
manifestline --db demo.db entity create salt_deicing_delivery --set salt_bulk_consignment=salt_bulk_consignment-000001 --set code=SDD-74 --set depot_name="Northern highways depot" --set truck_count=46 --set delivery_grams=1150000000 --set delivery_cents=2030.00 --set delivered_on=2028-06-24
manifestline --db demo.db entity transition salt_bulk_consignment salt_bulk_consignment-000001 stockpiled
manifestline --db demo.db report run salt-bulk-logistics-pipeline
manifestline --db demo.db report run salt-bulk-logistics-by-salt-kind
manifestline --db demo.db report run salt-bulk-logistics-stockpile-lot-costs
manifestline --db demo.db analytics salt-bulk-logistics-health
```

## 155. Gypsum logistics (gypsum_logistics)

Worked gypsum-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create gypsum_consignment --set reference=GYP-358 --set gypsum_kind=mined_gypsum --set end_use_kind=plasterboard --set wagon_count=84 --set freight_cents=16400.00 --set ship_on=2029-05-09
manifestline --db demo.db entity create gypsum_quarry_lot --set gypsum_consignment=gypsum_consignment-000001 --set code=GQL-16 --set quarry_name="Whitecliff gypsum quarry" --set wagon_count=42 --set lot_weight_grams=3360000000 --set lot_cents=2960.00 --set blasted_on=2029-05-02
manifestline --db demo.db entity create gypsum_purity_assay --set gypsum_consignment=gypsum_consignment-000001 --set code=GPA-27 --set calcium_sulfate_bp=9210 --set free_moisture_bp=145 --set sample_count=20 --set assay_cents=438.00 --set tested_on=2029-05-03
manifestline --db demo.db entity create gypsum_calcining_run --set gypsum_consignment=gypsum_consignment-000001 --set code=GCR-38 --set feed_grams=1800000000 --set stucco_grams=1510000000 --set calcining_cents=3570.00 --set run_on=2029-05-06
manifestline --db demo.db entity create gypsum_board_plant_delivery --set gypsum_consignment=gypsum_consignment-000001 --set code=GBPD-49 --set plant_name="Meridian board plant" --set truck_count=58 --set delivery_grams=1740000000 --set delivery_cents=1890.00 --set delivered_on=2029-05-10
manifestline --db demo.db entity create gypsum_radioactivity_declaration --set gypsum_consignment=gypsum_consignment-000001 --set code=GRD-50 --set source_kind=mined --set survey_count=14 --set activity_bp=18 --set declaration_cents=517.00 --set declared_on=2029-05-01
manifestline --db demo.db entity create gypsum_stockpile_receipt --set gypsum_consignment=gypsum_consignment-000001 --set code=GSR-61 --set stockyard_name="Quarryhead stockyard" --set pile_count=6 --set stored_weight_grams=3360000000 --set storage_cents=970.00 --set received_on=2029-05-07
manifestline --db demo.db entity create gypsum_dust_control_record --set gypsum_consignment=gypsum_consignment-000001 --set code=GDCR-72 --set suppressant_kind=polymer_crust --set spray_count=23 --set dust_bp=64 --set control_cents=684.00 --set recorded_on=2029-05-08
manifestline --db demo.db entity transition gypsum_consignment gypsum_consignment-000001 crushed
manifestline --db demo.db report run gypsum-logistics-pipeline
manifestline --db demo.db report run gypsum-logistics-by-gypsum-kind
manifestline --db demo.db report run gypsum-logistics-quarry-lot-costs
manifestline --db demo.db analytics gypsum-logistics-health
```

## 156. Copper concentrate logistics (copper_concentrate_logistics)

Worked copper-concentrate-logistics records, created in dependency order so
every reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create copper_concentrate_consignment --set reference=CUC-927 --set concentrate_kind=chalcopyrite --set destination_kind=smelter --set hold_count=5 --set freight_cents=54800.00 --set ship_on=2028-10-03
manifestline --db demo.db entity create copper_concentrate_stockpile_lot --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCSL-24 --set terminal_name="Andean concentrate terminal" --set pile_count=9 --set lot_weight_grams=42000000000 --set lot_cents=9180.00 --set received_on=2028-09-26
manifestline --db demo.db entity create copper_concentrate_assay_certificate --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCAC-35 --set copper_grade_bp=2840 --set moisture_bp=780 --set sample_count=36 --set assay_cents=1124.00 --set assayed_on=2028-09-27
manifestline --db demo.db entity create copper_concentrate_moisture_test --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCMT-46 --set moisture_bp=780 --set tml_bp=920 --set sample_count=18 --set test_cents=639.00 --set tested_on=2028-09-28
manifestline --db demo.db entity create copper_concentrate_blending_run --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCBR-57 --set feed_grams=21000000000 --set blended_grams=20850000000 --set blending_cents=4860.00 --set run_on=2028-09-30
manifestline --db demo.db entity create copper_concentrate_imsbc_declaration --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCID-68 --set cargo_group=group_a --set document_count=13 --set declaration_cents=348.00 --set declared_on=2028-09-25
manifestline --db demo.db entity create copper_concentrate_warehouse_receipt --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCWR-79 --set warehouse_name="Port concentrate warehouse" --set bay_count=12 --set stored_weight_grams=21000000000 --set storage_cents=2740.00 --set received_on=2028-10-01
manifestline --db demo.db entity create copper_concentrate_smelter_delivery --set copper_concentrate_consignment=copper_concentrate_consignment-000001 --set code=CCSD-80 --set smelter_name="Coastal copper smelter" --set wagon_count=96 --set delivery_grams=7680000000 --set delivery_cents=4020.00 --set delivered_on=2028-10-05
manifestline --db demo.db entity transition copper_concentrate_consignment copper_concentrate_consignment-000001 stockpiled
manifestline --db demo.db report run copper-concentrate-logistics-pipeline
manifestline --db demo.db report run copper-concentrate-logistics-by-concentrate-kind
manifestline --db demo.db report run copper-concentrate-logistics-stockpile-lot-costs
manifestline --db demo.db analytics copper-concentrate-logistics-health
```

## 157. Manganese ore logistics (manganese_ore_logistics)

Worked manganese-ore-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create manganese_ore_consignment --set reference=MNO-743 --set ore_kind=lump_ore --set grade_class=high_grade --set hold_count=6 --set freight_cents=36750.00 --set ship_on=2029-08-21
manifestline --db demo.db entity create manganese_ore_stockpile_lot --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOSL-13 --set mine_name="Kalahari manganese mine" --set pile_count=11 --set lot_weight_grams=54000000000 --set lot_cents=7640.00 --set mined_on=2029-08-14
manifestline --db demo.db entity create manganese_ore_assay_certificate --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOAC-25 --set manganese_grade_bp=4650 --set iron_content_bp=820 --set sample_count=30 --set assay_cents=987.00 --set assayed_on=2029-08-15
manifestline --db demo.db entity create manganese_ore_sintering_run --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOSR-36 --set feed_grams=12000000000 --set sinter_grams=10900000000 --set sintering_cents=5310.00 --set run_on=2029-08-18
manifestline --db demo.db entity create manganese_ore_washing_plant_run --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOWR-47 --set feed_grams=9000000000 --set washed_grams=7350000000 --set washing_cents=3180.00 --set run_on=2029-08-17
manifestline --db demo.db entity create manganese_ore_export_declaration --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOED-58 --set end_use_kind=ferromanganese --set document_count=10 --set declaration_cents=301.00 --set filed_on=2029-08-13
manifestline --db demo.db entity create manganese_ore_port_stockyard_receipt --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOPR-69 --set stockyard_name="Bulk ore stockyard" --set pile_count=8 --set stored_weight_grams=27000000000 --set storage_cents=2190.00 --set received_on=2029-08-19
manifestline --db demo.db entity create manganese_ore_ferroalloy_delivery --set manganese_ore_consignment=manganese_ore_consignment-000001 --set code=MOFD-70 --set plant_name="Alloy works furnace plant" --set wagon_count=72 --set delivery_grams=5760000000 --set delivery_cents=3460.00 --set delivered_on=2029-08-23
manifestline --db demo.db entity transition manganese_ore_consignment manganese_ore_consignment-000001 stockpiled
manifestline --db demo.db report run manganese-ore-logistics-pipeline
manifestline --db demo.db report run manganese-ore-logistics-by-ore-kind
manifestline --db demo.db report run manganese-ore-logistics-stockpile-lot-costs
manifestline --db demo.db analytics manganese-ore-logistics-health
```

## 158. Iron ore logistics (iron_ore_logistics)

Worked iron-ore-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create iron_ore_shipment --set reference=IOR-211 --set ore_kind=hematite --set grade_class=direct_shipping --set wagon_count=612 --set freight_cents=18400.00 --set ship_on=2028-10-12
manifestline --db demo.db entity create iron_ore_stockpile_lot --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOSL-18 --set stockpile_name="North ridge stockpile" --set wagon_count=204 --set lot_weight_grams=16320000000 --set handling_cents=3860.00 --set formed_on=2028-10-08
manifestline --db demo.db entity create iron_ore_assay_certificate --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOAC-27 --set iron_content_bp=6240 --set silica_bp=410 --set alumina_bp=180 --set sample_count=24 --set assay_cents=920.00 --set assayed_on=2028-10-09
manifestline --db demo.db entity create iron_ore_train_rake --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOTR-36 --set rail_operator="Pilbara heavy haul" --set wagon_count=204 --set rake_weight_grams=16320000000 --set haulage_cents=5120.00 --set assembled_on=2028-10-10
manifestline --db demo.db entity create iron_ore_port_stockyard_receipt --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOPR-45 --set stockyard_name="Port Hedland stockyard" --set wagon_count=612 --set stored_weight_grams=48960000000 --set storage_cents=2740.00 --set received_on=2028-10-11
manifestline --db demo.db entity create iron_ore_moisture_declaration --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOMD-54 --set moisture_basis=transportable_limit --set moisture_bp=820 --set hold_count=7 --set declaration_cents=410.00 --set declared_on=2028-10-07
manifestline --db demo.db entity create iron_ore_ship_loader_run --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOSR-63 --set loader_name="Berth two shiploader" --set hold_count=7 --set loaded_grams=48960000000 --set loading_cents=6980.00 --set run_on=2028-10-13
manifestline --db demo.db entity create iron_ore_blending_order --set iron_ore_shipment=iron_ore_shipment-000001 --set code=IOBO-72 --set target_iron_bp=6150 --set wagon_count=306 --set blended_grams=24480000000 --set blending_cents=1930.00 --set ordered_on=2028-10-06
manifestline --db demo.db entity transition iron_ore_shipment iron_ore_shipment-000001 stockpiled
manifestline --db demo.db report run iron-ore-logistics-pipeline
manifestline --db demo.db report run iron-ore-logistics-by-ore-kind
manifestline --db demo.db report run iron-ore-logistics-lot-costs
manifestline --db demo.db analytics iron-ore-logistics-health
```

## 159. Coking coal logistics (coking_coal_logistics)

Worked coking-coal-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create coking_coal_shipment --set reference=CCO-318 --set coal_kind=hard_coking --set rank_class=prime --set wagon_count=540 --set freight_cents=22150.00 --set ship_on=2029-02-18
manifestline --db demo.db entity create coking_coal_wash_lot --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCWL-21 --set plant_name="Bowen basin wash plant" --set wagon_count=180 --set lot_weight_grams=12600000000 --set washing_cents=4470.00 --set washed_on=2029-02-12
manifestline --db demo.db entity create coking_coal_quality_certificate --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCQC-30 --set ash_bp=960 --set sulphur_bp=55 --set volatile_matter_bp=2180 --set sample_count=30 --set test_cents=1080.00 --set tested_on=2029-02-13
manifestline --db demo.db entity create coking_coal_blend_recipe --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCBR-39 --set blend_kind=ternary --set target_csr_bp=6800 --set component_count=3 --set blending_cents=760.00 --set approved_on=2029-02-10
manifestline --db demo.db entity create coking_coal_stockpile_receipt --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCSR-48 --set stockyard_name="Gladstone coal stockyard" --set wagon_count=540 --set stored_grams=37800000000 --set storage_cents=3190.00 --set received_on=2029-02-15
manifestline --db demo.db entity create coking_coal_dangerous_goods_declaration --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCDG-57 --set hazard_kind=self_heating --set gas_bp=12 --set hold_count=9 --set declaration_cents=530.00 --set declared_on=2029-02-11
manifestline --db demo.db entity create coking_coal_rail_consist --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCRC-66 --set rail_operator="Central Queensland rail" --set wagon_count=180 --set consist_grams=12600000000 --set haulage_cents=4860.00 --set assembled_on=2029-02-14
manifestline --db demo.db entity create coking_coal_port_loading_order --set coking_coal_shipment=coking_coal_shipment-000001 --set code=CCLO-75 --set loader_name="RG Tanna shiploader" --set hold_count=9 --set loaded_grams=37800000000 --set loading_cents=8120.00 --set ordered_on=2029-02-16
manifestline --db demo.db entity transition coking_coal_shipment coking_coal_shipment-000001 stockpiled
manifestline --db demo.db report run coking-coal-logistics-pipeline
manifestline --db demo.db report run coking-coal-logistics-by-coal-kind
manifestline --db demo.db report run coking-coal-logistics-lot-costs
manifestline --db demo.db analytics coking-coal-logistics-health
```

## 160. Wood pellet logistics (wood_pellet_logistics)

Worked wood-pellet-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create wood_pellet_shipment --set reference=WPL-427 --set pellet_kind=industrial --set certification_class=industrial_grade --set bag_count=9600 --set freight_cents=8640.00 --set ship_on=2028-11-21
manifestline --db demo.db entity create wood_pellet_production_lot --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPPL-24 --set mill_name="Baltic pellet mill" --set bag_count=3200 --set lot_weight_grams=4800000000 --set production_cents=5290.00 --set produced_on=2028-11-14
manifestline --db demo.db entity create wood_pellet_quality_certificate --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPQC-33 --set moisture_bp=740 --set ash_bp=65 --set fines_bp=38 --set sample_count=18 --set test_cents=640.00 --set tested_on=2028-11-15
manifestline --db demo.db entity create wood_pellet_silo_receipt --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPSR-42 --set silo_name="Riga port silo" --set bag_count=9600 --set stored_grams=14400000000 --set storage_cents=1480.00 --set received_on=2028-11-18
manifestline --db demo.db entity create wood_pellet_sustainability_declaration --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPSD-51 --set scheme_kind=sbp --set feedstock_kind=residues --set supplier_count=14 --set declaration_cents=470.00 --set declared_on=2028-11-12
manifestline --db demo.db entity create wood_pellet_bagging_run --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPBR-60 --set line_name="Bagging line three" --set bag_count=3200 --set bagged_grams=4800000000 --set bagging_cents=1760.00 --set run_on=2028-11-19
manifestline --db demo.db entity create wood_pellet_dust_control_inspection --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPDI-69 --set area_name="Silo gallery" --set dust_bp=22 --set zone_count=6 --set inspection_cents=380.00 --set inspected_on=2028-11-16
manifestline --db demo.db entity create wood_pellet_vessel_loading_order --set wood_pellet_shipment=wood_pellet_shipment-000001 --set code=WPVO-78 --set loader_name="Riga bulk loader" --set hold_count=5 --set loaded_grams=14400000000 --set loading_cents=2960.00 --set ordered_on=2028-11-20
manifestline --db demo.db entity transition wood_pellet_shipment wood_pellet_shipment-000001 bagged
manifestline --db demo.db report run wood-pellet-logistics-pipeline
manifestline --db demo.db report run wood-pellet-logistics-by-pellet-kind
manifestline --db demo.db report run wood-pellet-logistics-lot-costs
manifestline --db demo.db analytics wood-pellet-logistics-health
```

## 161. Wheat export logistics (wheat_export_logistics)

Worked wheat-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create wheat_export_shipment --set reference=WHE-534 --set wheat_kind=hard_red_winter --set grade_class=grade_two --set wagon_count=480 --set freight_cents=14950.00 --set ship_on=2029-04-09
manifestline --db demo.db entity create wheat_elevator_lot --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHEL-17 --set elevator_name="Gulf coast elevator" --set wagon_count=160 --set lot_weight_grams=14400000000 --set handling_cents=2980.00 --set received_on=2029-04-02
manifestline --db demo.db entity create wheat_quality_certificate --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHQC-26 --set protein_bp=1180 --set moisture_bp=1240 --set dockage_bp=85 --set sample_count=28 --set test_cents=710.00 --set tested_on=2029-04-03
manifestline --db demo.db entity create wheat_silo_receipt --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHSR-35 --set silo_name="Export terminal silo" --set wagon_count=480 --set stored_grams=43200000000 --set storage_cents=2310.00 --set received_on=2029-04-05
manifestline --db demo.db entity create wheat_phytosanitary_certificate --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHPC-44 --set treatment_kind=fumigated --set hold_count=6 --set certificate_cents=440.00 --set issued_on=2029-04-04
manifestline --db demo.db entity create wheat_fumigation_treatment --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHFT-53 --set fumigant_kind=phosphine --set silo_count=12 --set treatment_cents=980.00 --set treated_on=2029-04-06
manifestline --db demo.db entity create wheat_barge_loading_order --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHBO-62 --set loader_name="River barge loader" --set hold_count=4 --set loaded_grams=7200000000 --set loading_cents=1640.00 --set ordered_on=2029-04-07
manifestline --db demo.db entity create wheat_export_licence_declaration --set wheat_export_shipment=wheat_export_shipment-000001 --set code=WHLD-71 --set quota_kind=tariff_rate --set wagon_count=480 --set licence_cents=390.00 --set declared_on=2029-04-01
manifestline --db demo.db entity transition wheat_export_shipment wheat_export_shipment-000001 received
manifestline --db demo.db report run wheat-export-logistics-pipeline
manifestline --db demo.db report run wheat-export-logistics-by-wheat-kind
manifestline --db demo.db report run wheat-export-logistics-lot-costs
manifestline --db demo.db analytics wheat-export-logistics-health
```

## 162. Rice export logistics (rice_export_logistics)

Worked rice-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create rice_export_shipment --set reference=RCE-641 --set rice_kind=basmati --set grade_class=premium --set bag_count=12500 --set freight_cents=11725.00 --set ship_on=2028-12-16
manifestline --db demo.db entity create rice_milling_lot --set rice_export_shipment=rice_export_shipment-000001 --set code=RCML-19 --set mill_name="Punjab rice mill" --set bag_count=6250 --set lot_weight_grams=312500000 --set milling_cents=3420.00 --set milled_on=2028-12-09
manifestline --db demo.db entity create rice_quality_certificate --set rice_export_shipment=rice_export_shipment-000001 --set code=RCQC-28 --set broken_bp=420 --set moisture_bp=1310 --set chalky_bp=160 --set sample_count=22 --set test_cents=580.00 --set tested_on=2028-12-10
manifestline --db demo.db entity create rice_warehouse_receipt --set rice_export_shipment=rice_export_shipment-000001 --set code=RCWR-37 --set warehouse_name="Kandla bagged warehouse" --set bag_count=12500 --set stored_grams=625000000 --set storage_cents=1190.00 --set received_on=2028-12-12
manifestline --db demo.db entity create rice_origin_declaration --set rice_export_shipment=rice_export_shipment-000001 --set code=RCOD-46 --set origin_kind=single_origin --set farm_count=86 --set declaration_cents=340.00 --set declared_on=2028-12-08
manifestline --db demo.db entity create rice_parboiling_run --set rice_export_shipment=rice_export_shipment-000001 --set code=RCPR-55 --set plant_name="Parboiling plant two" --set batch_count=9 --set parboiled_grams=450000000 --set parboiling_cents=2070.00 --set run_on=2028-12-11
manifestline --db demo.db entity create rice_container_stuffing_order --set rice_export_shipment=rice_export_shipment-000001 --set code=RCCO-64 --set depot_name="Mundra container depot" --set container_count=25 --set stuffed_grams=625000000 --set stuffing_cents=2380.00 --set ordered_on=2028-12-13
manifestline --db demo.db entity create rice_fortification_batch --set rice_export_shipment=rice_export_shipment-000001 --set code=RCFB-73 --set nutrient_kind=multi_nutrient --set dosage_bp=95 --set batch_count=12 --set fortification_cents=870.00 --set produced_on=2028-12-07
manifestline --db demo.db entity transition rice_export_shipment rice_export_shipment-000001 milled
manifestline --db demo.db report run rice-export-logistics-pipeline
manifestline --db demo.db report run rice-export-logistics-by-rice-kind
manifestline --db demo.db report run rice-export-logistics-lot-costs
manifestline --db demo.db analytics rice-export-logistics-health
```

## 163. Barley malt logistics (barley_malt_logistics)

Worked barley-malt-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create barley_malt_shipment --set reference=BML-758 --set malt_kind=pale_ale --set barley_class=two_row --set bag_count=8400 --set freight_cents=9365.00 --set ship_on=2029-01-25
manifestline --db demo.db entity create barley_malting_lot --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMML-22 --set malthouse_name="East Anglia malthouse" --set bag_count=4200 --set lot_weight_grams=210000000 --set malting_cents=4150.00 --set malted_on=2029-01-18
manifestline --db demo.db entity create barley_malt_analysis_certificate --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMAC-31 --set extract_bp=8150 --set moisture_bp=430 --set protein_bp=980 --set sample_count=15 --set analysis_cents=690.00 --set analysed_on=2029-01-19
manifestline --db demo.db entity create barley_malt_silo_receipt --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMSR-40 --set silo_name="Malt terminal silo" --set bag_count=8400 --set stored_grams=420000000 --set storage_cents=1040.00 --set received_on=2029-01-21
manifestline --db demo.db entity create barley_malt_food_safety_declaration --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMFD-49 --set hazard_kind=mycotoxin --set supplier_count=23 --set declaration_cents=420.00 --set declared_on=2029-01-17
manifestline --db demo.db entity create barley_steeping_run --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMSU-58 --set vessel_name="Steep vessel four" --set batch_count=7 --set steeped_grams=175000000 --set steeping_cents=930.00 --set run_on=2029-01-16
manifestline --db demo.db entity create barley_kilning_run --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMKR-67 --set kiln_name="Kiln house two" --set batch_count=7 --set kilned_grams=168000000 --set kilning_cents=1410.00 --set run_on=2029-01-20
manifestline --db demo.db entity create barley_malt_bagging_order --set barley_malt_shipment=barley_malt_shipment-000001 --set code=BMBO-76 --set line_name="Malt bagging line one" --set bag_count=4200 --set bagged_grams=210000000 --set bagging_cents=1280.00 --set ordered_on=2029-01-22
manifestline --db demo.db entity transition barley_malt_shipment barley_malt_shipment-000001 malted
manifestline --db demo.db report run barley-malt-logistics-pipeline
manifestline --db demo.db report run barley-malt-logistics-by-malt-kind
manifestline --db demo.db report run barley-malt-logistics-lot-costs
manifestline --db demo.db analytics barley-malt-logistics-health
```

## 164. Cashew logistics (cashew_logistics)

Worked cashew-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cashew_consignment --set reference=CSH-214 --set kernel_grade=w320 --set process_kind=roasted --set carton_count=640 --set freight_cents=14850.00 --set ship_on=2028-11-06
manifestline --db demo.db entity create cashew_raw_nut_lot --set cashew_consignment=cashew_consignment-000001 --set code=CRN-21 --set supplier_name="Kollam raw cashew supplier" --set bag_count=320 --set raw_weight_grams=256000000 --set lot_cents=3120.00 --set received_on=2028-10-28
manifestline --db demo.db entity create cashew_kernel_grading --set cashew_consignment=cashew_consignment-000001 --set code=CKG-30 --set grade_kind=w320 --set outturn_bp=4820 --set defect_bp=260 --set sample_count=24 --set grading_cents=580.00 --set graded_on=2028-11-01
manifestline --db demo.db entity create cashew_fumigation_treatment --set cashew_consignment=cashew_consignment-000001 --set code=CFT-39 --set fumigant_kind=phosphine --set chamber_count=4 --set treated_grams=128000000 --set treatment_cents=760.00 --set treated_on=2028-11-03
manifestline --db demo.db entity create cashew_vacuum_packing_run --set cashew_consignment=cashew_consignment-000001 --set code=CVP-48 --set pack_format=vacuum_bag --set carton_count=640 --set packed_grams=64000000 --set packing_cents=1930.00 --set packed_on=2028-11-05
manifestline --db demo.db entity create cashew_phytosanitary_certificate --set cashew_consignment=cashew_consignment-000001 --set code=CPC-57 --set certificate_kind=phytosanitary --set authority_name="Plant quarantine station" --set lot_count=12 --set certificate_cents=340.00 --set issued_on=2028-11-02
manifestline --db demo.db entity create cashew_warehouse_receipt --set cashew_consignment=cashew_consignment-000001 --set code=CWR-66 --set warehouse_name="Cashew export warehouse" --set carton_count=640 --set stored_weight_grams=70400000 --set storage_cents=880.00 --set received_on=2028-11-04
manifestline --db demo.db entity create cashew_container_loading_order --set cashew_consignment=cashew_consignment-000001 --set code=CCL-75 --set container_count=4 --set loaded_grams=70400000 --set loading_cents=1210.00 --set ordered_on=2028-11-06
manifestline --db demo.db entity transition cashew_consignment cashew_consignment-000001 packed
manifestline --db demo.db report run cashew-logistics-pipeline
manifestline --db demo.db report run cashew-logistics-by-kernel-grade
manifestline --db demo.db report run cashew-logistics-raw-nut-lot-costs
manifestline --db demo.db analytics cashew-logistics-health
```

## 165. Pistachio logistics (pistachio_logistics)

Worked pistachio-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create pistachio_consignment --set reference=PST-318 --set variety_kind=kerman --set format_kind=roasted_salted --set pack_count=9600 --set freight_cents=17300.00 --set ship_on=2029-02-11
manifestline --db demo.db entity create pistachio_harvest_lot --set pistachio_consignment=pistachio_consignment-000001 --set code=PHL-18 --set orchard_name="Kerman pistachio orchard" --set bin_count=180 --set harvest_grams=144000000 --set lot_cents=4280.00 --set picked_on=2029-01-24
manifestline --db demo.db entity create pistachio_aflatoxin_assay --set pistachio_consignment=pistachio_consignment-000001 --set code=PAA-27 --set moisture_bp=640 --set contamination_bp=35 --set sample_count=30 --set assay_cents=920.00 --set tested_on=2029-01-30
manifestline --db demo.db entity create pistachio_roasting_batch --set pistachio_consignment=pistachio_consignment-000001 --set code=PRB-36 --set roast_kind=dry_roast --set salt_kind=salted --set batch_grams=48000000 --set roasting_cents=1640.00 --set roasted_on=2029-02-03
manifestline --db demo.db entity create pistachio_kernel_sorting_run --set pistachio_consignment=pistachio_consignment-000001 --set code=PKS-45 --set sorter_name="Optical kernel sorter" --set kernel_grams=36000000 --set shell_grams=9000000 --set sorting_cents=1180.00 --set sorted_on=2029-02-01
manifestline --db demo.db entity create pistachio_export_declaration --set pistachio_consignment=pistachio_consignment-000001 --set code=PED-54 --set declaration_kind=aflatoxin_screened --set orchard_count=22 --set declaration_cents=410.00 --set declared_on=2029-02-05
manifestline --db demo.db entity create pistachio_cold_store_receipt --set pistachio_consignment=pistachio_consignment-000001 --set code=PCS-63 --set store_name="Pistachio cold store" --set pallet_count=48 --set stored_weight_grams=57600000 --set storage_cents=1030.00 --set received_on=2029-02-07
manifestline --db demo.db entity create pistachio_retail_packing_order --set pistachio_consignment=pistachio_consignment-000001 --set code=PRP-72 --set pack_format=pouch --set pack_count=9600 --set packed_grams=48000000 --set packing_cents=1420.00 --set ordered_on=2029-02-09
manifestline --db demo.db entity transition pistachio_consignment pistachio_consignment-000001 packed
manifestline --db demo.db report run pistachio-logistics-pipeline
manifestline --db demo.db report run pistachio-logistics-by-variety-kind
manifestline --db demo.db report run pistachio-logistics-harvest-lot-costs
manifestline --db demo.db analytics pistachio-logistics-health
```

## 166. Olive oil logistics (olive_oil_logistics)

Worked olive-oil-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create olive_oil_consignment --set reference=OLV-426 --set oil_grade=extra_virgin --set harvest_kind=early --set bottle_count=12000 --set freight_cents=15600.00 --set ship_on=2028-12-14
manifestline --db demo.db entity create olive_pressing_batch --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OPB-16 --set mill_name="Hillside olive mill" --set olive_grams=240000000 --set oil_grams=36000000 --set pressing_cents=2860.00 --set pressed_on=2028-11-20
manifestline --db demo.db entity create olive_oil_acidity_assay --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OAA-25 --set free_acidity_bp=42 --set oxidation_bp=180 --set sample_count=18 --set assay_cents=640.00 --set tested_on=2028-11-27
manifestline --db demo.db entity create olive_oil_tank_storage --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OTS-34 --set tank_name="Stainless tank hall" --set tank_count=6 --set stored_grams=36000000 --set storage_cents=970.00 --set filled_on=2028-11-29
manifestline --db demo.db entity create olive_oil_bottling_run --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OBR-43 --set bottle_format=glass_bottle --set bottle_count=12000 --set filled_grams=9000000 --set bottling_cents=1750.00 --set bottled_on=2028-12-08
manifestline --db demo.db entity create olive_oil_origin_certificate --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OOC-52 --set certification_kind=protected_origin --set appellation_name="Northern grove appellation" --set grove_count=31 --set certificate_cents=480.00 --set certified_on=2028-12-02
manifestline --db demo.db entity create olive_oil_blending_order --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OBO-61 --set blend_kind=single_estate --set component_count=3 --set blended_grams=18000000 --set blending_cents=690.00 --set blended_on=2028-12-04
manifestline --db demo.db entity create olive_oil_export_case_lot --set olive_oil_consignment=olive_oil_consignment-000001 --set code=OEC-70 --set case_format=cardboard_case --set case_count=1000 --set packed_grams=10800000 --set packing_cents=830.00 --set packed_on=2028-12-10
manifestline --db demo.db entity transition olive_oil_consignment olive_oil_consignment-000001 bottled
manifestline --db demo.db report run olive-oil-logistics-pipeline
manifestline --db demo.db report run olive-oil-logistics-by-oil-grade
manifestline --db demo.db report run olive-oil-logistics-pressing-batch-costs
manifestline --db demo.db analytics olive-oil-logistics-health
```

## 167. Honey export logistics (honey_export_logistics)

Worked honey-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create honey_consignment --set reference=HNY-512 --set honey_kind=acacia --set format_kind=bulk_drum --set drum_count=120 --set freight_cents=13400.00 --set ship_on=2029-05-17
manifestline --db demo.db entity create honey_harvest_lot --set honey_consignment=honey_consignment-000001 --set code=HHL-19 --set apiary_name="River meadow apiary" --set frame_count=2400 --set harvest_grams=36000000 --set lot_cents=2640.00 --set collected_on=2029-04-22
manifestline --db demo.db entity create honey_moisture_assay --set honey_consignment=honey_consignment-000001 --set code=HMA-28 --set moisture_bp=1720 --set heat_damage_bp=90 --set sample_count=20 --set assay_cents=550.00 --set tested_on=2029-04-29
manifestline --db demo.db entity create honey_drum_filling_run --set honey_consignment=honey_consignment-000001 --set code=HDF-37 --set drum_kind=steel_drum --set drum_count=120 --set filled_grams=36000000 --set filling_cents=910.00 --set filled_on=2029-05-08
manifestline --db demo.db entity create honey_authenticity_certificate --set honey_consignment=honey_consignment-000001 --set code=HAC-46 --set test_kind=pollen_analysis --set apiary_count=14 --set certificate_cents=720.00 --set certified_on=2029-05-02
manifestline --db demo.db entity create honey_warehouse_receipt --set honey_consignment=honey_consignment-000001 --set code=HWR-55 --set warehouse_name="Honey export warehouse" --set pallet_count=30 --set stored_weight_grams=38400000 --set storage_cents=760.00 --set received_on=2029-05-10
manifestline --db demo.db entity create honey_decanting_order --set honey_consignment=honey_consignment-000001 --set code=HDO-64 --set vessel_count=8 --set decanted_grams=24000000 --set decanting_cents=630.00 --set ordered_on=2029-05-12
manifestline --db demo.db entity create honey_jar_packing_lot --set honey_consignment=honey_consignment-000001 --set code=HJP-73 --set jar_format=hex_jar --set jar_count=14400 --set packed_grams=5040000 --set packing_cents=1090.00 --set packed_on=2029-05-14
manifestline --db demo.db entity transition honey_consignment honey_consignment-000001 packed
manifestline --db demo.db report run honey-export-logistics-pipeline
manifestline --db demo.db report run honey-export-logistics-by-honey-kind
manifestline --db demo.db report run honey-export-logistics-harvest-lot-costs
manifestline --db demo.db analytics honey-export-logistics-health
```

## 168. Cork logistics (cork_logistics)

Worked cork-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cork_consignment --set reference=CRK-608 --set cork_kind=natural_stopper --set grade_kind=premium --set bale_count=380 --set freight_cents=11900.00 --set ship_on=2028-08-23
manifestline --db demo.db entity create cork_bark_harvest_lot --set cork_consignment=cork_consignment-000001 --set code=CBH-15 --set forest_name="Montado cork forest" --set plank_count=5200 --set bark_grams=156000000 --set lot_cents=3380.00 --set stripped_on=2028-07-18
manifestline --db demo.db entity create cork_boiling_treatment --set cork_consignment=cork_consignment-000001 --set code=CBT-24 --set vat_name="Cork boiling vat hall" --set plank_count=5200 --set boiled_grams=148000000 --set treatment_cents=1270.00 --set treated_on=2028-07-25
manifestline --db demo.db entity create cork_tca_screening_certificate --set cork_consignment=cork_consignment-000001 --set code=CTC-33 --set contamination_bp=18 --set moisture_bp=620 --set sample_count=40 --set screening_cents=810.00 --set tested_on=2028-08-01
manifestline --db demo.db entity create cork_stopper_punching_run --set cork_consignment=cork_consignment-000001 --set code=CSP-42 --set stopper_format=natural --set stopper_count=250000 --set punched_grams=12500000 --set punching_cents=1980.00 --set punched_on=2028-08-08
manifestline --db demo.db entity create cork_forest_certification_declaration --set cork_consignment=cork_consignment-000001 --set code=CFC-51 --set scheme_kind=fsc --set forest_count=9 --set declaration_cents=390.00 --set declared_on=2028-08-05
manifestline --db demo.db entity create cork_warehouse_receipt --set cork_consignment=cork_consignment-000001 --set code=CRW-60 --set warehouse_name="Cork bale warehouse" --set bale_count=380 --set stored_weight_grams=68400000 --set storage_cents=840.00 --set received_on=2028-08-15
manifestline --db demo.db entity create cork_bale_pressing_order --set cork_consignment=cork_consignment-000001 --set code=CBP-69 --set bale_count=380 --set pressed_grams=68400000 --set pressing_cents=960.00 --set ordered_on=2028-08-18
manifestline --db demo.db entity transition cork_consignment cork_consignment-000001 baled
manifestline --db demo.db report run cork-logistics-pipeline
manifestline --db demo.db report run cork-logistics-by-cork-kind
manifestline --db demo.db report run cork-logistics-bark-harvest-lot-costs
manifestline --db demo.db analytics cork-logistics-health
```

## 169. Jute logistics (jute_logistics)

Worked jute-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create jute_consignment --set reference=JUT-704 --set fibre_kind=tossa --set product_kind=hessian --set bale_count=720 --set freight_cents=10250.00 --set ship_on=2029-09-19
manifestline --db demo.db entity create jute_fibre_lot --set jute_consignment=jute_consignment-000001 --set code=JFL-17 --set supplier_name="Delta jute supplier" --set bale_count=720 --set fibre_grams=129600000 --set lot_cents=2190.00 --set received_on=2029-08-21
manifestline --db demo.db entity create jute_retting_batch --set jute_consignment=jute_consignment-000001 --set code=JRB-26 --set pond_name="Retting pond north" --set bundle_count=3600 --set retted_grams=144000000 --set retting_cents=880.00 --set retted_on=2029-08-14
manifestline --db demo.db entity create jute_moisture_assay --set jute_consignment=jute_consignment-000001 --set code=JMA-35 --set moisture_bp=1180 --set trash_bp=240 --set sample_count=28 --set assay_cents=470.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create jute_weaving_run --set jute_consignment=jute_consignment-000001 --set code=JWR-44 --set weave_kind=plain --set loom_count=24 --set woven_grams=86400000 --set weaving_cents=1760.00 --set woven_on=2029-09-04
manifestline --db demo.db entity create jute_export_declaration --set jute_consignment=jute_consignment-000001 --set code=JED-53 --set declaration_kind=fibre_content --set farm_count=64 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create jute_warehouse_receipt --set jute_consignment=jute_consignment-000001 --set code=JUW-62 --set warehouse_name="Jute bale warehouse" --set bale_count=720 --set stored_weight_grams=129600000 --set storage_cents=920.00 --set received_on=2029-09-11
manifestline --db demo.db entity create jute_baling_order --set jute_consignment=jute_consignment-000001 --set code=JBO-71 --set bale_count=720 --set baled_grams=129600000 --set baling_cents=1050.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition jute_consignment jute_consignment-000001 baled
manifestline --db demo.db report run jute-logistics-pipeline
manifestline --db demo.db report run jute-logistics-by-fibre-kind
manifestline --db demo.db report run jute-logistics-fibre-lot-costs
manifestline --db demo.db analytics jute-logistics-health
```

## 184. Quinoa export logistics (quinoa_export_logistics)

Worked quinoa-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create quinoa_consignment --set reference=QNO-731 --set seed_kind=tricolor --set pack_kind=retail_pouch --set bag_count=2400 --set freight_cents=18450.00 --set ship_on=2030-04-18
manifestline --db demo.db entity create quinoa_harvest_lot --set quinoa_consignment=quinoa_consignment-000001 --set code=QHL-19 --set supplier_name="Altiplano quinoa cooperative" --set bag_count=2400 --set harvest_grams=60000000 --set lot_cents=6420.00 --set received_on=2030-03-02
manifestline --db demo.db entity create quinoa_saponin_wash_batch --set quinoa_consignment=quinoa_consignment-000001 --set code=QSW-28 --set wash_station_name="Salar wash station" --set batch_count=16 --set washed_grams=57600000 --set washing_cents=1980.00 --set washed_on=2030-03-11
manifestline --db demo.db entity create quinoa_moisture_assay --set quinoa_consignment=quinoa_consignment-000001 --set code=QMA-37 --set moisture_bp=1120 --set saponin_bp=85 --set sample_count=32 --set assay_cents=520.00 --set tested_on=2030-03-16
manifestline --db demo.db entity create quinoa_milling_run --set quinoa_consignment=quinoa_consignment-000001 --set code=QMR-46 --set grind_kind=whole_seed --set line_count=4 --set milled_grams=55200000 --set milling_cents=2340.00 --set milled_on=2030-03-24
manifestline --db demo.db entity create quinoa_export_declaration --set quinoa_consignment=quinoa_consignment-000001 --set code=QED-55 --set declaration_kind=organic --set farm_count=118 --set declaration_cents=410.00 --set declared_on=2030-04-01
manifestline --db demo.db entity create quinoa_warehouse_receipt --set quinoa_consignment=quinoa_consignment-000001 --set code=QWR-64 --set warehouse_name="Callao quinoa warehouse" --set bag_count=2400 --set stored_weight_grams=60000000 --set storage_cents=1260.00 --set received_on=2030-04-07
manifestline --db demo.db entity create quinoa_packing_order --set quinoa_consignment=quinoa_consignment-000001 --set code=QPO-73 --set bag_count=2400 --set packed_grams=60000000 --set packing_cents=1710.00 --set ordered_on=2030-04-12
manifestline --db demo.db entity transition quinoa_consignment quinoa_consignment-000001 packed
manifestline --db demo.db report run quinoa-export-logistics-pipeline
manifestline --db demo.db report run quinoa-export-logistics-by-seed-kind
manifestline --db demo.db report run quinoa-export-logistics-harvest-lot-costs
manifestline --db demo.db analytics quinoa-export-logistics-health
```

## 185. Lentil trade logistics (lentil_trade_logistics)

Worked lentil-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create lentil_consignment --set reference=LEN-742 --set lentil_kind=green --set pack_kind=bulk_bag --set bag_count=3600 --set freight_cents=14980.00 --set ship_on=2030-05-22
manifestline --db demo.db entity create lentil_harvest_lot --set lentil_consignment=lentil_consignment-000001 --set code=LHL-21 --set supplier_name="Saskatchewan lentil growers" --set bag_count=3600 --set harvest_grams=90000000 --set lot_cents=7380.00 --set received_on=2030-04-03
manifestline --db demo.db entity create lentil_splitting_batch --set lentil_consignment=lentil_consignment-000001 --set code=LSB-32 --set plant_name="Regina splitting plant" --set batch_count=20 --set split_grams=84600000 --set splitting_cents=2610.00 --set split_on=2030-04-14
manifestline --db demo.db entity create lentil_moisture_assay --set lentil_consignment=lentil_consignment-000001 --set code=LMA-43 --set moisture_bp=1080 --set foreign_matter_bp=140 --set sample_count=36 --set assay_cents=460.00 --set tested_on=2030-04-19
manifestline --db demo.db entity create lentil_colour_sorting_run --set lentil_consignment=lentil_consignment-000001 --set code=LCS-54 --set sort_kind=optical --set sorter_count=6 --set sorted_grams=86400000 --set sorting_cents=1890.00 --set sorted_on=2030-04-27
manifestline --db demo.db entity create lentil_trade_declaration --set lentil_consignment=lentil_consignment-000001 --set code=LTD-65 --set declaration_kind=phytosanitary --set farm_count=86 --set declaration_cents=355.00 --set declared_on=2030-05-05
manifestline --db demo.db entity create lentil_warehouse_receipt --set lentil_consignment=lentil_consignment-000001 --set code=LWR-76 --set warehouse_name="Vancouver pulse warehouse" --set bag_count=3600 --set stored_weight_grams=90000000 --set storage_cents=1540.00 --set received_on=2030-05-11
manifestline --db demo.db entity create lentil_packing_order --set lentil_consignment=lentil_consignment-000001 --set code=LPO-87 --set bag_count=3600 --set packed_grams=90000000 --set packing_cents=2160.00 --set ordered_on=2030-05-16
manifestline --db demo.db entity transition lentil_consignment lentil_consignment-000001 packed
manifestline --db demo.db report run lentil-trade-logistics-pipeline
manifestline --db demo.db report run lentil-trade-logistics-by-lentil-kind
manifestline --db demo.db report run lentil-trade-logistics-harvest-lot-costs
manifestline --db demo.db analytics lentil-trade-logistics-health
```

## 186. Chickpea trade logistics (chickpea_trade_logistics)

Worked chickpea-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create chickpea_consignment --set reference=CHK-753 --set chickpea_kind=kabuli --set pack_kind=retail_pouch --set bag_count=2800 --set freight_cents=13260.00 --set ship_on=2030-06-14
manifestline --db demo.db entity create chickpea_harvest_lot --set chickpea_consignment=chickpea_consignment-000001 --set code=CHL-23 --set supplier_name="Mersin chickpea cooperative" --set bag_count=2800 --set harvest_grams=70000000 --set lot_cents=5880.00 --set received_on=2030-04-28
manifestline --db demo.db entity create chickpea_deskinning_batch --set chickpea_consignment=chickpea_consignment-000001 --set code=CDB-34 --set plant_name="Gaziantep deskinning plant" --set batch_count=14 --set deskinned_grams=64400000 --set deskinning_cents=2240.00 --set deskinned_on=2030-05-09
manifestline --db demo.db entity create chickpea_moisture_assay --set chickpea_consignment=chickpea_consignment-000001 --set code=CMA-45 --set moisture_bp=1040 --set damaged_seed_bp=210 --set sample_count=30 --set assay_cents=440.00 --set tested_on=2030-05-15
manifestline --db demo.db entity create chickpea_flour_milling_run --set chickpea_consignment=chickpea_consignment-000001 --set code=CFM-56 --set grind_kind=besan --set mill_count=3 --set milled_grams=61600000 --set milling_cents=1960.00 --set milled_on=2030-05-23
manifestline --db demo.db entity create chickpea_trade_declaration --set chickpea_consignment=chickpea_consignment-000001 --set code=CTD-67 --set declaration_kind=origin --set farm_count=142 --set declaration_cents=320.00 --set declared_on=2030-05-30
manifestline --db demo.db entity create chickpea_warehouse_receipt --set chickpea_consignment=chickpea_consignment-000001 --set code=CWR-78 --set warehouse_name="Izmir pulse warehouse" --set bag_count=2800 --set stored_weight_grams=70000000 --set storage_cents=1180.00 --set received_on=2030-06-04
manifestline --db demo.db entity create chickpea_packing_order --set chickpea_consignment=chickpea_consignment-000001 --set code=CPO-89 --set bag_count=2800 --set packed_grams=70000000 --set packing_cents=1680.00 --set ordered_on=2030-06-09
manifestline --db demo.db entity transition chickpea_consignment chickpea_consignment-000001 packed
manifestline --db demo.db report run chickpea-trade-logistics-pipeline
manifestline --db demo.db report run chickpea-trade-logistics-by-chickpea-kind
manifestline --db demo.db report run chickpea-trade-logistics-harvest-lot-costs
manifestline --db demo.db analytics chickpea-trade-logistics-health
```

## 187. Soybean trade logistics (soybean_trade_logistics)

Worked soybean-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create soybean_consignment --set reference=SOY-764 --set soybean_kind=high_protein --set format_kind=container_bag --set bag_count=5200 --set freight_cents=21740.00 --set ship_on=2030-07-09
manifestline --db demo.db entity create soybean_harvest_lot --set soybean_consignment=soybean_consignment-000001 --set code=SHL-25 --set supplier_name="Parana soybean elevator" --set bag_count=5200 --set harvest_grams=130000000 --set lot_cents=10400.00 --set received_on=2030-05-20
manifestline --db demo.db entity create soybean_drying_batch --set soybean_consignment=soybean_consignment-000001 --set code=SDB-36 --set dryer_name="Cascavel grain dryer" --set batch_count=26 --set dried_grams=124800000 --set drying_cents=3380.00 --set dried_on=2030-06-01
manifestline --db demo.db entity create soybean_protein_assay --set soybean_consignment=soybean_consignment-000001 --set code=SPA-47 --set protein_bp=3680 --set moisture_bp=1240 --set sample_count=44 --set assay_cents=610.00 --set tested_on=2030-06-08
manifestline --db demo.db entity create soybean_crushing_run --set soybean_consignment=soybean_consignment-000001 --set code=SCR-58 --set crush_kind=meal --set press_count=5 --set crushed_grams=117000000 --set crushing_cents=4290.00 --set crushed_on=2030-06-17
manifestline --db demo.db entity create soybean_trade_declaration --set soybean_consignment=soybean_consignment-000001 --set code=STD-69 --set declaration_kind=non_gmo --set farm_count=64 --set declaration_cents=480.00 --set declared_on=2030-06-24
manifestline --db demo.db entity create soybean_warehouse_receipt --set soybean_consignment=soybean_consignment-000001 --set code=SWR-80 --set warehouse_name="Paranagua soybean warehouse" --set bag_count=5200 --set stored_weight_grams=130000000 --set storage_cents=2210.00 --set received_on=2030-06-30
manifestline --db demo.db entity create soybean_bagging_order --set soybean_consignment=soybean_consignment-000001 --set code=SBO-91 --set bag_count=5200 --set bagged_grams=130000000 --set bagging_cents=2860.00 --set ordered_on=2030-07-04
manifestline --db demo.db entity transition soybean_consignment soybean_consignment-000001 bagged
manifestline --db demo.db report run soybean-trade-logistics-pipeline
manifestline --db demo.db report run soybean-trade-logistics-by-soybean-kind
manifestline --db demo.db report run soybean-trade-logistics-harvest-lot-costs
manifestline --db demo.db analytics soybean-trade-logistics-health
```

## 188. Maize export logistics (maize_export_logistics)

Worked maize-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create maize_export_shipment --set reference=MAI-775 --set maize_kind=yellow --set grade_class=grade_two --set wagon_count=420 --set freight_cents=28600.00 --set ship_on=2030-08-21
manifestline --db demo.db entity create maize_elevator_lot --set maize_export_shipment=maize_export_shipment-000001 --set code=MEL-27 --set elevator_name="Dnipro maize elevator" --set wagon_count=420 --set elevator_grams=25200000000 --set lot_cents=12600.00 --set received_on=2030-07-02
manifestline --db demo.db entity create maize_drying_batch --set maize_export_shipment=maize_export_shipment-000001 --set code=MDB-38 --set dryer_name="Poltava maize dryer" --set batch_count=34 --set dried_grams=24192000000 --set drying_cents=4760.00 --set dried_on=2030-07-13
manifestline --db demo.db entity create maize_quality_assay --set maize_export_shipment=maize_export_shipment-000001 --set code=MQA-49 --set moisture_bp=1380 --set damaged_kernel_bp=320 --set sample_count=52 --set assay_cents=690.00 --set tested_on=2030-07-20
manifestline --db demo.db entity create maize_milling_run --set maize_export_shipment=maize_export_shipment-000001 --set code=MMR-60 --set grind_kind=grits --set mill_count=4 --set milled_grams=22680000000 --set milling_cents=5880.00 --set milled_on=2030-07-29
manifestline --db demo.db entity create maize_export_declaration --set maize_export_shipment=maize_export_shipment-000001 --set code=MED-71 --set declaration_kind=phytosanitary --set farm_count=96 --set declaration_cents=520.00 --set declared_on=2030-08-05
manifestline --db demo.db entity create maize_silo_receipt --set maize_export_shipment=maize_export_shipment-000001 --set code=MSR-82 --set silo_name="Odesa maize silo" --set wagon_count=420 --set stored_weight_grams=25200000000 --set storage_cents=3360.00 --set received_on=2030-08-11
manifestline --db demo.db entity create maize_loading_order --set maize_export_shipment=maize_export_shipment-000001 --set code=MLO-93 --set wagon_count=420 --set loaded_grams=25200000000 --set loading_cents=2940.00 --set ordered_on=2030-08-16
manifestline --db demo.db entity transition maize_export_shipment maize_export_shipment-000001 loaded
manifestline --db demo.db report run maize-export-logistics-pipeline
manifestline --db demo.db report run maize-export-logistics-by-maize-kind
manifestline --db demo.db report run maize-export-logistics-elevator-lot-costs
manifestline --db demo.db analytics maize-export-logistics-health
```

## 189. Sorghum trade logistics (sorghum_trade_logistics)

Worked sorghum-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create sorghum_consignment --set reference=SOR-786 --set sorghum_kind=white --set pack_kind=bulk_bag --set bag_count=3000 --set freight_cents=11420.00 --set ship_on=2030-09-17
manifestline --db demo.db entity create sorghum_harvest_lot --set sorghum_consignment=sorghum_consignment-000001 --set code=SOH-29 --set supplier_name="Kansas sorghum growers" --set bag_count=3000 --set harvest_grams=75000000 --set lot_cents=4950.00 --set received_on=2030-07-30
manifestline --db demo.db entity create sorghum_dehulling_batch --set sorghum_consignment=sorghum_consignment-000001 --set code=SOD-40 --set plant_name="Wichita dehulling plant" --set batch_count=15 --set dehulled_grams=69000000 --set dehulling_cents=1875.00 --set dehulled_on=2030-08-10
manifestline --db demo.db entity create sorghum_tannin_assay --set sorghum_consignment=sorghum_consignment-000001 --set code=SOT-51 --set tannin_bp=42 --set moisture_bp=1190 --set sample_count=34 --set assay_cents=495.00 --set tested_on=2030-08-16
manifestline --db demo.db entity create sorghum_milling_run --set sorghum_consignment=sorghum_consignment-000001 --set code=SOM-62 --set grind_kind=flour --set mill_count=3 --set milled_grams=66000000 --set milling_cents=1650.00 --set milled_on=2030-08-25
manifestline --db demo.db entity create sorghum_trade_declaration --set sorghum_consignment=sorghum_consignment-000001 --set code=SOD-73 --set declaration_kind=tannin_content --set farm_count=74 --set declaration_cents=340.00 --set declared_on=2030-09-01
manifestline --db demo.db entity create sorghum_warehouse_receipt --set sorghum_consignment=sorghum_consignment-000001 --set code=SOW-84 --set warehouse_name="Houston sorghum warehouse" --set bag_count=3000 --set stored_weight_grams=75000000 --set storage_cents=1275.00 --set received_on=2030-09-07
manifestline --db demo.db entity create sorghum_packing_order --set sorghum_consignment=sorghum_consignment-000001 --set code=SOP-95 --set bag_count=3000 --set packed_grams=75000000 --set packing_cents=1800.00 --set ordered_on=2030-09-12
manifestline --db demo.db entity transition sorghum_consignment sorghum_consignment-000001 packed
manifestline --db demo.db report run sorghum-trade-logistics-pipeline
manifestline --db demo.db report run sorghum-trade-logistics-by-sorghum-kind
manifestline --db demo.db report run sorghum-trade-logistics-harvest-lot-costs
manifestline --db demo.db analytics sorghum-trade-logistics-health
```

## 190. Millet trade logistics (millet_trade_logistics)

Worked millet-trade-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create millet_consignment --set reference=MIL-797 --set millet_kind=pearl --set pack_kind=flour_bag --set bag_count=2200 --set freight_cents=9860.00 --set ship_on=2030-10-15
manifestline --db demo.db entity create millet_harvest_lot --set millet_consignment=millet_consignment-000001 --set code=MIH-31 --set supplier_name="Maradi millet cooperative" --set bag_count=2200 --set harvest_grams=55000000 --set lot_cents=4180.00 --set received_on=2030-08-27
manifestline --db demo.db entity create millet_dehulling_batch --set millet_consignment=millet_consignment-000001 --set code=MID-42 --set plant_name="Niamey dehulling plant" --set batch_count=11 --set dehulled_grams=50600000 --set dehulling_cents=1540.00 --set dehulled_on=2030-09-07
manifestline --db demo.db entity create millet_moisture_assay --set millet_consignment=millet_consignment-000001 --set code=MIM-53 --set moisture_bp=1010 --set foreign_matter_bp=180 --set sample_count=28 --set assay_cents=420.00 --set tested_on=2030-09-13
manifestline --db demo.db entity create millet_milling_run --set millet_consignment=millet_consignment-000001 --set code=MIM-64 --set grind_kind=flour --set mill_count=2 --set milled_grams=48400000 --set milling_cents=1430.00 --set milled_on=2030-09-22
manifestline --db demo.db entity create millet_trade_declaration --set millet_consignment=millet_consignment-000001 --set code=MIT-75 --set declaration_kind=gluten_free --set farm_count=156 --set declaration_cents=300.00 --set declared_on=2030-09-29
manifestline --db demo.db entity create millet_warehouse_receipt --set millet_consignment=millet_consignment-000001 --set code=MIW-86 --set warehouse_name="Cotonou millet warehouse" --set bag_count=2200 --set stored_weight_grams=55000000 --set storage_cents=990.00 --set received_on=2030-10-05
manifestline --db demo.db entity create millet_packing_order --set millet_consignment=millet_consignment-000001 --set code=MIP-97 --set bag_count=2200 --set packed_grams=55000000 --set packing_cents=1320.00 --set ordered_on=2030-10-10
manifestline --db demo.db entity transition millet_consignment millet_consignment-000001 packed
manifestline --db demo.db report run millet-trade-logistics-pipeline
manifestline --db demo.db report run millet-trade-logistics-by-millet-kind
manifestline --db demo.db report run millet-trade-logistics-harvest-lot-costs
manifestline --db demo.db analytics millet-trade-logistics-health
```

## 177. Tea export logistics (tea_export_logistics)

Worked tea-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create tea_consignment --set reference=TEA-704 --set leaf_kind=assam --set pack_kind=chest --set chest_count=640 --set freight_cents=9180.00 --set ship_on=2029-04-18
manifestline --db demo.db entity create tea_garden_lot --set tea_consignment=tea_consignment-000001 --set code=TGL-17 --set garden_name="Assam valley garden" --set chest_count=640 --set leaf_grams=30720000 --set leaf_cents=1960.00 --set received_on=2029-03-22
manifestline --db demo.db entity create tea_withering_batch --set tea_consignment=tea_consignment-000001 --set code=TWB-26 --set trough_name="Withering trough hall two" --set trough_count=36 --set withered_grams=28800000 --set withering_cents=740.00 --set withered_on=2029-03-25
manifestline --db demo.db entity create tea_tasting_assay --set tea_consignment=tea_consignment-000001 --set code=TTA-35 --set liquor_strength_bp=6840 --set astringency_bp=2150 --set sample_count=32 --set tasting_cents=410.00 --set tasted_on=2029-04-02
manifestline --db demo.db entity create tea_blending_run --set tea_consignment=tea_consignment-000001 --set code=TBR-44 --set blend_kind=breakfast --set drum_count=48 --set blended_grams=29400000 --set blending_cents=1520.00 --set blended_on=2029-04-08
manifestline --db demo.db entity create tea_export_certificate --set tea_consignment=tea_consignment-000001 --set code=TEC-53 --set certificate_kind=pesticide_residue --set estate_count=27 --set certificate_cents=285.00 --set declared_on=2029-04-11
manifestline --db demo.db entity create tea_warehouse_receipt --set tea_consignment=tea_consignment-000001 --set code=TEW-62 --set warehouse_name="Tea chest warehouse" --set chest_count=640 --set stored_leaf_grams=30720000 --set storage_cents=815.00 --set received_on=2029-04-14
manifestline --db demo.db entity create tea_chest_packing_order --set tea_consignment=tea_consignment-000001 --set code=TCP-71 --set chest_count=640 --set packed_leaf_grams=30720000 --set packing_cents=930.00 --set ordered_on=2029-04-16
manifestline --db demo.db entity transition tea_consignment tea_consignment-000001 blended
manifestline --db demo.db report run tea-export-logistics-pipeline
manifestline --db demo.db report run tea-export-logistics-by-leaf-kind
manifestline --db demo.db report run tea-export-logistics-garden-lot-costs
manifestline --db demo.db analytics tea-export-logistics-health
```

## 178. Sesame seed logistics (sesame_seed_logistics)

Worked sesame-seed-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create sesame_consignment --set reference=SES-714 --set seed_kind=hulled --set grade_kind=bakery_grade --set bag_count=880 --set freight_cents=7640.00 --set ship_on=2029-05-20
manifestline --db demo.db entity create sesame_harvest_lot --set sesame_consignment=sesame_consignment-000001 --set code=SHL-17 --set farm_name="Gedaref sesame farm" --set bag_count=880 --set seed_grams=22000000 --set seed_cents=2410.00 --set received_on=2029-04-24
manifestline --db demo.db entity create sesame_hulling_batch --set sesame_consignment=sesame_consignment-000001 --set code=SHB-26 --set line_name="Hulling line north" --set tank_count=14 --set hulled_grams=19800000 --set hulling_cents=690.00 --set hulled_on=2029-04-29
manifestline --db demo.db entity create sesame_purity_assay --set sesame_consignment=sesame_consignment-000001 --set code=SPA-35 --set purity_bp=9975 --set foreign_matter_bp=18 --set sample_count=40 --set testing_cents=365.00 --set tested_on=2029-05-03
manifestline --db demo.db entity create sesame_sorting_run --set sesame_consignment=sesame_consignment-000001 --set code=SSR-44 --set sort_kind=colour --set sorter_count=6 --set sorted_grams=20500000 --set sorting_cents=1180.00 --set sorted_on=2029-05-09
manifestline --db demo.db entity create sesame_export_declaration --set sesame_consignment=sesame_consignment-000001 --set code=SED-53 --set filing_kind=aflatoxin_free --set grower_count=112 --set declaration_cents=240.00 --set declared_on=2029-05-13
manifestline --db demo.db entity create sesame_warehouse_receipt --set sesame_consignment=sesame_consignment-000001 --set code=SEW-62 --set warehouse_name="Sesame bag warehouse" --set bag_count=880 --set stored_seed_grams=22000000 --set storage_cents=705.00 --set received_on=2029-05-16
manifestline --db demo.db entity create sesame_bagging_order --set sesame_consignment=sesame_consignment-000001 --set code=SBO-71 --set bag_count=880 --set bagged_grams=22000000 --set bagging_cents=845.00 --set ordered_on=2029-05-18
manifestline --db demo.db entity transition sesame_consignment sesame_consignment-000001 cleaned
manifestline --db demo.db report run sesame-seed-logistics-pipeline
manifestline --db demo.db report run sesame-seed-logistics-by-seed-kind
manifestline --db demo.db report run sesame-seed-logistics-harvest-lot-costs
manifestline --db demo.db analytics sesame-seed-logistics-health
```

## 179. Flax fibre logistics (flax_fibre_logistics)

Worked flax-fibre-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create flax_consignment --set reference=FLX-724 --set retting_kind=dew_retted --set output_kind=linen_yarn --set bale_count=520 --set freight_cents=8320.00 --set ship_on=2029-08-21
manifestline --db demo.db entity create flax_straw_lot --set flax_consignment=flax_consignment-000001 --set code=FSL-17 --set grower_name="Normandy flax grower" --set bale_count=520 --set straw_grams=62400000 --set straw_cents=1730.00 --set received_on=2029-07-26
manifestline --db demo.db entity create flax_retting_batch --set flax_consignment=flax_consignment-000001 --set code=FRB-26 --set field_name="Retting field west" --set windrow_count=180 --set dew_retted_grams=58900000 --set retting_cents=615.00 --set lifted_on=2029-08-02
manifestline --db demo.db entity create flax_fineness_assay --set flax_consignment=flax_consignment-000001 --set code=FFA-35 --set fibre_fineness_bp=7250 --set shive_bp=420 --set sample_count=30 --set fineness_cents=395.00 --set measured_on=2029-08-07
manifestline --db demo.db entity create flax_hackling_run --set flax_consignment=flax_consignment-000001 --set code=FHR-44 --set hackle_kind=dressed_line --set machine_count=9 --set hackled_grams=41700000 --set hackling_cents=1340.00 --set hackled_on=2029-08-12
manifestline --db demo.db entity create flax_origin_declaration --set flax_consignment=flax_consignment-000001 --set code=FOD-53 --set provenance_kind=retting_method --set farm_count=46 --set provenance_cents=260.00 --set declared_on=2029-08-15
manifestline --db demo.db entity create flax_warehouse_receipt --set flax_consignment=flax_consignment-000001 --set code=FLW-62 --set warehouse_name="Flax bale warehouse" --set bale_count=520 --set stored_flax_grams=62400000 --set storage_cents=780.00 --set received_on=2029-08-18
manifestline --db demo.db entity create flax_bale_pressing_order --set flax_consignment=flax_consignment-000001 --set code=FBP-71 --set bale_count=520 --set pressed_flax_grams=62400000 --set pressing_cents=895.00 --set ordered_on=2029-08-20
manifestline --db demo.db entity transition flax_consignment flax_consignment-000001 scotched
manifestline --db demo.db report run flax-fibre-logistics-pipeline
manifestline --db demo.db report run flax-fibre-logistics-by-retting-kind
manifestline --db demo.db report run flax-fibre-logistics-straw-lot-costs
manifestline --db demo.db analytics flax-fibre-logistics-health
```

## 180. Hemp fibre logistics (hemp_fibre_logistics)

Worked hemp-fibre-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create hemp_consignment --set reference=HMP-734 --set cultivar_kind=futura_75 --set output_kind=insulation_batt --set bale_count=460 --set freight_cents=7960.00 --set ship_on=2029-09-24
manifestline --db demo.db entity create hemp_stalk_lot --set hemp_consignment=hemp_consignment-000001 --set code=HSL-17 --set grower_name="Champagne hemp grower" --set bale_count=460 --set stalk_grams=55200000 --set stalk_cents=1585.00 --set received_on=2029-08-29
manifestline --db demo.db entity create hemp_decortication_batch --set hemp_consignment=hemp_consignment-000001 --set code=HDB-26 --set decorticator_name="Decorticator hall one" --set shift_count=22 --set separated_grams=44100000 --set decortication_cents=920.00 --set separated_on=2029-09-04
manifestline --db demo.db entity create hemp_thc_assay --set hemp_consignment=hemp_consignment-000001 --set code=HTA-35 --set thc_bp=12 --set cbd_bp=310 --set sample_count=36 --set lab_cents=520.00 --set tested_on=2029-09-09
manifestline --db demo.db entity create hemp_carding_run --set hemp_consignment=hemp_consignment-000001 --set code=HCR-44 --set batt_kind=insulation --set carder_count=5 --set carded_grams=38600000 --set carding_cents=1275.00 --set carded_on=2029-09-14
manifestline --db demo.db entity create hemp_licence_declaration --set hemp_consignment=hemp_consignment-000001 --set code=HLD-53 --set licence_kind=thc_compliance --set field_count=38 --set licence_cents=310.00 --set declared_on=2029-09-17
manifestline --db demo.db entity create hemp_warehouse_receipt --set hemp_consignment=hemp_consignment-000001 --set code=HEW-62 --set warehouse_name="Hemp bale warehouse" --set bale_count=460 --set stored_hemp_grams=55200000 --set storage_cents=745.00 --set received_on=2029-09-20
manifestline --db demo.db entity create hemp_bale_wrapping_order --set hemp_consignment=hemp_consignment-000001 --set code=HBW-71 --set bale_count=460 --set wrapped_hemp_grams=55200000 --set wrapping_cents=860.00 --set ordered_on=2029-09-22
manifestline --db demo.db entity transition hemp_consignment hemp_consignment-000001 decorticated
manifestline --db demo.db report run hemp-fibre-logistics-pipeline
manifestline --db demo.db report run hemp-fibre-logistics-by-cultivar-kind
manifestline --db demo.db report run hemp-fibre-logistics-stalk-lot-costs
manifestline --db demo.db analytics hemp-fibre-logistics-health
```

## 181. Sisal fibre logistics (sisal_fibre_logistics)

Worked sisal-fibre-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create sisal_consignment --set reference=SIS-744 --set grade_kind=ug --set output_kind=baler_twine --set bale_count=610 --set freight_cents=8840.00 --set ship_on=2029-10-26
manifestline --db demo.db entity create sisal_leaf_lot --set sisal_consignment=sisal_consignment-000001 --set code=SLL-17 --set estate_name="Tanga sisal estate" --set bale_count=610 --set leaf_grams=76250000 --set leaf_cents=1890.00 --set received_on=2029-09-30
manifestline --db demo.db entity create sisal_decortication_batch --set sisal_consignment=sisal_consignment-000001 --set code=SDB-26 --set raspador_name="Raspador shed east" --set leaf_bundle_count=2400 --set washed_fibre_grams=70100000 --set raspador_cents=835.00 --set washed_on=2029-10-05
manifestline --db demo.db entity create sisal_tensile_assay --set sisal_consignment=sisal_consignment-000001 --set code=STA-35 --set elongation_bp=480 --set moisture_bp=1150 --set sample_count=28 --set tensile_cents=380.00 --set tested_on=2029-10-10
manifestline --db demo.db entity create sisal_twisting_run --set sisal_consignment=sisal_consignment-000001 --set code=STR-44 --set twist_kind=baler --set spindle_count=96 --set twisted_grams=66800000 --set twisting_cents=1410.00 --set twisted_on=2029-10-15
manifestline --db demo.db entity create sisal_export_certificate --set sisal_consignment=sisal_consignment-000001 --set code=SEC-53 --set certificate_kind=grade --set estate_count=19 --set certificate_cents=275.00 --set declared_on=2029-10-18
manifestline --db demo.db entity create sisal_warehouse_receipt --set sisal_consignment=sisal_consignment-000001 --set code=SIW-62 --set warehouse_name="Sisal bale warehouse" --set bale_count=610 --set stored_sisal_grams=76250000 --set storage_cents=820.00 --set received_on=2029-10-21
manifestline --db demo.db entity create sisal_bale_pressing_order --set sisal_consignment=sisal_consignment-000001 --set code=SBP-71 --set bale_count=610 --set pressed_sisal_grams=76250000 --set pressing_cents=940.00 --set ordered_on=2029-10-23
manifestline --db demo.db entity transition sisal_consignment sisal_consignment-000001 graded
manifestline --db demo.db report run sisal-fibre-logistics-pipeline
manifestline --db demo.db report run sisal-fibre-logistics-by-grade-kind
manifestline --db demo.db report run sisal-fibre-logistics-leaf-lot-costs
manifestline --db demo.db analytics sisal-fibre-logistics-health
```

## 182. Coir fibre logistics (coir_fibre_logistics)

Worked coir-fibre-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create coir_consignment --set reference=COI-754 --set coir_kind=brown --set output_kind=growing_medium --set bale_count=540 --set freight_cents=8120.00 --set ship_on=2029-11-27
manifestline --db demo.db entity create coir_husk_lot --set coir_consignment=coir_consignment-000001 --set code=CHL-17 --set grove_name="Kerala coconut grove" --set bale_count=540 --set husk_grams=64800000 --set husk_cents=1640.00 --set received_on=2029-10-31
manifestline --db demo.db entity create coir_curing_batch --set coir_consignment=coir_consignment-000001 --set code=CCB-26 --set pit_name="Backwater curing pit" --set pit_count=42 --set cured_grams=59300000 --set curing_cents=705.00 --set cured_on=2029-11-05
manifestline --db demo.db entity create coir_salt_assay --set coir_consignment=coir_consignment-000001 --set code=CSA-35 --set salt_bp=640 --set ec_bp=1250 --set sample_count=34 --set salt_testing_cents=345.00 --set tested_on=2029-11-10
manifestline --db demo.db entity create coir_spinning_run --set coir_consignment=coir_consignment-000001 --set code=CSR-44 --set yarn_kind=anjengo --set wheel_count=72 --set spun_coir_grams=52100000 --set spinning_cents=1195.00 --set spun_on=2029-11-15
manifestline --db demo.db entity create coir_export_declaration --set coir_consignment=coir_consignment-000001 --set code=CED-53 --set filing_kind=salt_content --set grove_count=58 --set filing_cents=255.00 --set declared_on=2029-11-18
manifestline --db demo.db entity create coir_warehouse_receipt --set coir_consignment=coir_consignment-000001 --set code=COW-62 --set warehouse_name="Coir bale warehouse" --set bale_count=540 --set stored_coir_grams=64800000 --set storage_cents=760.00 --set received_on=2029-11-21
manifestline --db demo.db entity create coir_bale_strapping_order --set coir_consignment=coir_consignment-000001 --set code=CBS-71 --set bale_count=540 --set strapped_coir_grams=64800000 --set strapping_cents=875.00 --set ordered_on=2029-11-24
manifestline --db demo.db entity transition coir_consignment coir_consignment-000001 cured
manifestline --db demo.db report run coir-fibre-logistics-pipeline
manifestline --db demo.db report run coir-fibre-logistics-by-coir-kind
manifestline --db demo.db report run coir-fibre-logistics-husk-lot-costs
manifestline --db demo.db analytics coir-fibre-logistics-health
```

## 183. Ramie fibre logistics (ramie_fibre_logistics)

Worked ramie-fibre-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ramie_consignment --set reference=RAM-764 --set cultivar_kind=zhongzhu --set output_kind=spinning_fibre --set bale_count=380 --set freight_cents=6980.00 --set ship_on=2029-12-28
manifestline --db demo.db entity create ramie_ribbon_lot --set ramie_consignment=ramie_consignment-000001 --set code=RRL-17 --set grower_name="Hunan ramie grower" --set bale_count=380 --set ribbon_grams=30400000 --set ribbon_cents=2010.00 --set received_on=2029-12-02
manifestline --db demo.db entity create ramie_degumming_batch --set ramie_consignment=ramie_consignment-000001 --set code=RDB-26 --set vat_name="Degumming vat hall" --set vat_count=16 --set degummed_grams=24800000 --set degumming_cents=980.00 --set degummed_on=2029-12-07
manifestline --db demo.db entity create ramie_gum_assay --set ramie_consignment=ramie_consignment-000001 --set code=RGA-35 --set residual_gum_bp=185 --set whiteness_bp=8420 --set sample_count=26 --set gum_testing_cents=430.00 --set tested_on=2029-12-11
manifestline --db demo.db entity create ramie_drafting_run --set ramie_consignment=ramie_consignment-000001 --set code=RDR-44 --set sliver_kind=fine --set frame_count=12 --set drafted_grams=22100000 --set drafting_cents=1230.00 --set drafted_on=2029-12-16
manifestline --db demo.db entity create ramie_origin_certificate --set ramie_consignment=ramie_consignment-000001 --set code=ROC-53 --set certificate_kind=degumming_method --set farm_count=33 --set certificate_cents=295.00 --set declared_on=2029-12-19
manifestline --db demo.db entity create ramie_warehouse_receipt --set ramie_consignment=ramie_consignment-000001 --set code=RAW-62 --set warehouse_name="Ramie bale warehouse" --set bale_count=380 --set stored_ramie_grams=30400000 --set storage_cents=690.00 --set received_on=2029-12-22
manifestline --db demo.db entity create ramie_bale_packing_order --set ramie_consignment=ramie_consignment-000001 --set code=RBP-71 --set bale_count=380 --set packed_ramie_grams=30400000 --set packing_cents=805.00 --set ordered_on=2029-12-24
manifestline --db demo.db entity transition ramie_consignment ramie_consignment-000001 degummed
manifestline --db demo.db report run ramie-fibre-logistics-pipeline
manifestline --db demo.db report run ramie-fibre-logistics-by-cultivar-kind
manifestline --db demo.db report run ramie-fibre-logistics-ribbon-lot-costs
manifestline --db demo.db analytics ramie-fibre-logistics-health
```

## 184. Zinc concentrate logistics (zinc_concentrate_logistics)

Worked zinc-concentrate-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create zinc_concentrate_consignment --set reference=ZNC-704 --set concentrate_kind=sphalerite --set destination_kind=smelter --set bag_count=1440 --set freight_cents=18450.00 --set ship_on=2029-09-19
manifestline --db demo.db entity create zinc_concentrate_stockpile_lot --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZSL-17 --set terminal_name="North concentrate terminal" --set bag_count=1440 --set concentrate_grams=1440000000 --set lot_cents=3920.00 --set received_on=2029-08-21
manifestline --db demo.db entity create zinc_concentrate_blending_run --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZBR-26 --set blend_kind=low_iron --set feed_grams=1520000000 --set blended_grams=1440000000 --set blending_cents=1180.00 --set run_on=2029-08-25
manifestline --db demo.db entity create zinc_concentrate_assay_certificate --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZAC-35 --set zinc_grade_bp=5200 --set moisture_bp=820 --set sample_count=42 --set assay_cents=640.00 --set assayed_on=2029-08-28
manifestline --db demo.db entity create zinc_concentrate_moisture_test --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZMT-44 --set moisture_bp=820 --set tml_bp=960 --set sample_count=36 --set test_cents=410.00 --set tested_on=2029-09-02
manifestline --db demo.db entity create zinc_concentrate_imsbc_declaration --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZID-53 --set cargo_group=group_a_and_b --set document_count=9 --set declaration_cents=260.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create zinc_concentrate_warehouse_receipt --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZWR-62 --set warehouse_name="Concentrate bag warehouse" --set bag_count=1440 --set stored_weight_grams=1440000000 --set storage_cents=1470.00 --set received_on=2029-09-11
manifestline --db demo.db entity create zinc_concentrate_bagging_order --set zinc_concentrate_consignment=zinc_concentrate_consignment-000001 --set code=ZBO-71 --set bag_count=1440 --set bagged_grams=1440000000 --set bagging_cents=1690.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition zinc_concentrate_consignment zinc_concentrate_consignment-000001 stockpiled
manifestline --db demo.db report run zinc-concentrate-logistics-pipeline
manifestline --db demo.db report run zinc-concentrate-logistics-by-concentrate-kind
manifestline --db demo.db report run zinc-concentrate-logistics-stockpile-lot-costs
manifestline --db demo.db analytics zinc-concentrate-logistics-health
```

## 185. Lead concentrate logistics (lead_concentrate_logistics)

Worked lead-concentrate-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create lead_concentrate_consignment --set reference=PBC-704 --set concentrate_kind=silver_bearing --set destination_kind=primary_smelter --set bag_count=1080 --set freight_cents=15980.00 --set ship_on=2029-10-17
manifestline --db demo.db entity create lead_concentrate_stockpile_lot --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PSL-17 --set terminal_name="Sealed concentrate terminal" --set bag_count=1080 --set concentrate_grams=1188000000 --set lot_cents=3410.00 --set received_on=2029-09-18
manifestline --db demo.db entity create lead_concentrate_dust_control_run --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PDC-26 --set suppression_kind=enclosed_transfer --set nozzle_count=28 --set suppressant_grams=840000 --set control_cents=920.00 --set run_on=2029-09-22
manifestline --db demo.db entity create lead_concentrate_assay_certificate --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PAC-35 --set lead_grade_bp=6400 --set moisture_bp=610 --set sample_count=40 --set assay_cents=680.00 --set assayed_on=2029-09-26
manifestline --db demo.db entity create lead_concentrate_hygiene_inspection --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PHI-44 --set inspection_kind=dust --set exposure_bp=38 --set sample_count=64 --set inspection_cents=540.00 --set inspected_on=2029-09-30
manifestline --db demo.db entity create lead_concentrate_hazard_declaration --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PHD-53 --set hazard_class=environmental_hazard --set document_count=11 --set declaration_cents=290.00 --set declared_on=2029-10-04
manifestline --db demo.db entity create lead_concentrate_bonded_receipt --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PBR-62 --set warehouse_name="Bonded lead concentrate store" --set bag_count=1080 --set stored_weight_grams=1188000000 --set storage_cents=1320.00 --set received_on=2029-10-08
manifestline --db demo.db entity create lead_concentrate_sealed_bagging_order --set lead_concentrate_consignment=lead_concentrate_consignment-000001 --set code=PSB-71 --set bag_count=1080 --set sealed_grams=1188000000 --set bagging_cents=1540.00 --set ordered_on=2029-10-12
manifestline --db demo.db entity transition lead_concentrate_consignment lead_concentrate_consignment-000001 sealed
manifestline --db demo.db report run lead-concentrate-logistics-pipeline
manifestline --db demo.db report run lead-concentrate-logistics-by-concentrate-kind
manifestline --db demo.db report run lead-concentrate-logistics-stockpile-lot-costs
manifestline --db demo.db analytics lead-concentrate-logistics-health
```

## 186. Tin concentrate logistics (tin_concentrate_logistics)

Worked tin-concentrate-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create tin_concentrate_consignment --set reference=SNC-704 --set concentrate_kind=cassiterite --set destination_kind=smelter --set drum_count=720 --set freight_cents=12460.00 --set ship_on=2029-08-21
manifestline --db demo.db entity create tin_concentrate_drum_lot --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SDL-17 --set mine_name="Alluvial tin mine" --set drum_count=720 --set concentrate_grams=180000000 --set lot_cents=2870.00 --set received_on=2029-07-23
manifestline --db demo.db entity create tin_concentrate_gravity_batch --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SGB-26 --set separation_kind=shaking_table --set table_count=18 --set recovered_grams=176400000 --set separation_cents=1040.00 --set run_on=2029-07-27
manifestline --db demo.db entity create tin_concentrate_assay_certificate --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SAC-35 --set tin_grade_bp=6800 --set moisture_bp=290 --set sample_count=38 --set assay_cents=590.00 --set assayed_on=2029-07-31
manifestline --db demo.db entity create tin_concentrate_smelter_charge --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SSC-44 --set furnace_kind=top_submerged_lance --set charge_grams=90000000 --set tapped_grams=59400000 --set smelting_cents=2210.00 --set charged_on=2029-08-04
manifestline --db demo.db entity create tin_concentrate_origin_declaration --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SOD-53 --set declaration_kind=mine_origin --set mine_count=6 --set declaration_cents=240.00 --set declared_on=2029-08-08
manifestline --db demo.db entity create tin_concentrate_warehouse_receipt --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SWR-62 --set warehouse_name="Tin drum warehouse" --set drum_count=720 --set stored_weight_grams=180000000 --set storage_cents=860.00 --set received_on=2029-08-12
manifestline --db demo.db entity create tin_concentrate_drumming_order --set tin_concentrate_consignment=tin_concentrate_consignment-000001 --set code=SDO-71 --set drum_count=720 --set drummed_grams=180000000 --set drumming_cents=980.00 --set ordered_on=2029-08-16
manifestline --db demo.db entity transition tin_concentrate_consignment tin_concentrate_consignment-000001 drummed
manifestline --db demo.db report run tin-concentrate-logistics-pipeline
manifestline --db demo.db report run tin-concentrate-logistics-by-concentrate-kind
manifestline --db demo.db report run tin-concentrate-logistics-drum-lot-costs
manifestline --db demo.db analytics tin-concentrate-logistics-health
```

## 187. Cobalt logistics (cobalt_logistics)

Worked cobalt-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create cobalt_consignment --set reference=COB-704 --set product_kind=cobalt_hydroxide --set destination_kind=battery_precursor_plant --set drum_count=640 --set freight_cents=21340.00 --set ship_on=2029-11-19
manifestline --db demo.db entity create cobalt_feed_lot --set cobalt_consignment=cobalt_consignment-000001 --set code=CFL-17 --set plant_name="Copperbelt cobalt plant" --set drum_count=640 --set feed_grams=160000000 --set lot_cents=4180.00 --set received_on=2029-10-21
manifestline --db demo.db entity create cobalt_precipitation_batch --set cobalt_consignment=cobalt_consignment-000001 --set code=CPB-26 --set reagent_kind=magnesia --set reactor_count=12 --set precipitated_grams=158400000 --set precipitation_cents=1760.00 --set run_on=2029-10-25
manifestline --db demo.db entity create cobalt_assay_certificate --set cobalt_consignment=cobalt_consignment-000001 --set code=CAC-35 --set laboratory_name="Metals assay laboratory" --set cobalt_grade_bp=3800 --set moisture_bp=1240 --set sample_count=46 --set assay_cents=720.00 --set sampled_on=2029-10-29
manifestline --db demo.db entity create cobalt_sulfate_crystallisation_run --set cobalt_consignment=cobalt_consignment-000001 --set code=CCR-44 --set crystal_kind=heptahydrate --set crystalliser_count=8 --set crystal_grams=96000000 --set crystallisation_cents=1430.00 --set run_on=2029-11-02
manifestline --db demo.db entity create cobalt_due_diligence_declaration --set cobalt_consignment=cobalt_consignment-000001 --set code=CDD-53 --set audit_scheme=oecd --set mine_count=4 --set declaration_cents=380.00 --set declared_on=2029-11-06
manifestline --db demo.db entity create cobalt_bonded_warehouse_receipt --set cobalt_consignment=cobalt_consignment-000001 --set code=CWR-62 --set warehouse_name="Bonded cobalt drum store" --set drum_count=640 --set stored_weight_grams=160000000 --set storage_cents=1190.00 --set received_on=2029-11-10
manifestline --db demo.db entity create cobalt_drumming_order --set cobalt_consignment=cobalt_consignment-000001 --set code=CDO-71 --set drum_count=640 --set drummed_grams=160000000 --set drumming_cents=1070.00 --set ordered_on=2029-11-14
manifestline --db demo.db entity transition cobalt_consignment cobalt_consignment-000001 drummed
manifestline --db demo.db report run cobalt-logistics-pipeline
manifestline --db demo.db report run cobalt-logistics-by-product-kind
manifestline --db demo.db report run cobalt-logistics-feed-lot-costs
manifestline --db demo.db analytics cobalt-logistics-health
```

## 188. Tungsten logistics (tungsten_logistics)

Worked tungsten-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create tungsten_consignment --set reference=WOL-704 --set concentrate_kind=scheelite --set destination_kind=apt_plant --set drum_count=480 --set freight_cents=17280.00 --set ship_on=2029-09-24
manifestline --db demo.db entity create tungsten_concentrate_lot --set tungsten_consignment=tungsten_consignment-000001 --set code=WCL-17 --set mine_name="Scheelite tungsten mine" --set drum_count=480 --set concentrate_grams=120000000 --set lot_cents=3640.00 --set received_on=2029-08-26
manifestline --db demo.db entity create tungsten_gravity_separation_run --set tungsten_consignment=tungsten_consignment-000001 --set code=WGS-26 --set separation_kind=jig --set separator_count=14 --set recovered_grams=117600000 --set separation_cents=990.00 --set run_on=2029-08-30
manifestline --db demo.db entity create tungsten_assay_certificate --set tungsten_consignment=tungsten_consignment-000001 --set code=WAC-35 --set wo3_grade_bp=6500 --set phosphorus_bp=42 --set sample_count=34 --set assay_cents=610.00 --set assayed_on=2029-09-03
manifestline --db demo.db entity create tungsten_apt_conversion_batch --set tungsten_consignment=tungsten_consignment-000001 --set code=WAB-44 --set process_kind=autoclave --set reactor_count=6 --set apt_grams=79200000 --set conversion_cents=2380.00 --set run_on=2029-09-07
manifestline --db demo.db entity create tungsten_conflict_minerals_declaration --set tungsten_consignment=tungsten_consignment-000001 --set code=WCD-53 --set declaration_kind=conflict_minerals --set mine_count=3 --set declaration_cents=330.00 --set declared_on=2029-09-11
manifestline --db demo.db entity create tungsten_warehouse_receipt --set tungsten_consignment=tungsten_consignment-000001 --set code=WWR-62 --set warehouse_name="Tungsten drum warehouse" --set drum_count=480 --set stored_weight_grams=120000000 --set storage_cents=940.00 --set received_on=2029-09-15
manifestline --db demo.db entity create tungsten_drumming_order --set tungsten_consignment=tungsten_consignment-000001 --set code=WDO-71 --set drum_count=480 --set drummed_grams=120000000 --set drumming_cents=890.00 --set ordered_on=2029-09-19
manifestline --db demo.db entity transition tungsten_consignment tungsten_consignment-000001 drummed
manifestline --db demo.db report run tungsten-logistics-pipeline
manifestline --db demo.db report run tungsten-logistics-by-concentrate-kind
manifestline --db demo.db report run tungsten-logistics-concentrate-lot-costs
manifestline --db demo.db analytics tungsten-logistics-health
```

## 189. Molybdenum logistics (molybdenum_logistics)

Worked molybdenum-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create molybdenum_consignment --set reference=MOL-704 --set product_kind=molybdenite_concentrate --set destination_kind=roaster --set drum_count=560 --set freight_cents=14920.00 --set ship_on=2029-10-22
manifestline --db demo.db entity create molybdenite_concentrate_lot --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MCL-17 --set mine_name="Porphyry molybdenum mine" --set drum_count=560 --set concentrate_grams=140000000 --set lot_cents=3310.00 --set received_on=2029-09-23
manifestline --db demo.db entity create molybdenum_roasting_run --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MRR-26 --set roaster_kind=multiple_hearth --set roaster_count=4 --set oxide_grams=126000000 --set roasting_cents=1940.00 --set run_on=2029-09-27
manifestline --db demo.db entity create molybdenum_assay_certificate --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MAC-35 --set molybdenum_grade_bp=5400 --set rhenium_bp=18 --set sample_count=36 --set assay_cents=660.00 --set assayed_on=2029-10-01
manifestline --db demo.db entity create molybdenum_ferroalloy_cast --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MFC-44 --set furnace_kind=aluminothermic --set ingot_count=220 --set cast_grams=66000000 --set casting_cents=1670.00 --set cast_on=2029-10-05
manifestline --db demo.db entity create molybdenum_export_declaration --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MED-53 --set declaration_kind=export_permit --set mine_count=2 --set declaration_cents=270.00 --set declared_on=2029-10-09
manifestline --db demo.db entity create molybdenum_warehouse_receipt --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MWR-62 --set warehouse_name="Molybdenum drum warehouse" --set drum_count=560 --set stored_weight_grams=140000000 --set storage_cents=1010.00 --set received_on=2029-10-13
manifestline --db demo.db entity create molybdenum_drumming_order --set molybdenum_consignment=molybdenum_consignment-000001 --set code=MDO-71 --set drum_count=560 --set drummed_grams=140000000 --set drumming_cents=960.00 --set ordered_on=2029-10-17
manifestline --db demo.db entity transition molybdenum_consignment molybdenum_consignment-000001 drummed
manifestline --db demo.db report run molybdenum-logistics-pipeline
manifestline --db demo.db report run molybdenum-logistics-by-product-kind
manifestline --db demo.db report run molybdenum-logistics-concentrate-lot-costs
manifestline --db demo.db analytics molybdenum-logistics-health
```

## 190. Vanadium logistics (vanadium_logistics)

Worked vanadium-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create vanadium_consignment --set reference=VAN-704 --set product_kind=ferrovanadium --set destination_kind=steel_mill --set drum_count=600 --set freight_cents=13640.00 --set ship_on=2029-11-24
manifestline --db demo.db entity create vanadium_slag_lot --set vanadium_consignment=vanadium_consignment-000001 --set code=VSL-17 --set steelworks_name="Integrated steelworks" --set drum_count=600 --set slag_grams=150000000 --set lot_cents=2980.00 --set received_on=2029-10-26
manifestline --db demo.db entity create vanadium_salt_roast_batch --set vanadium_consignment=vanadium_consignment-000001 --set code=VSB-26 --set roast_kind=salt_roast --set kiln_count=5 --set leached_grams=135000000 --set roasting_cents=1820.00 --set run_on=2029-10-30
manifestline --db demo.db entity create vanadium_assay_certificate --set vanadium_consignment=vanadium_consignment-000001 --set code=VAC-35 --set v2o5_grade_bp=9800 --set phosphorus_bp=24 --set sample_count=32 --set assay_cents=630.00 --set assayed_on=2029-11-03
manifestline --db demo.db entity create vanadium_ferroalloy_cast --set vanadium_consignment=vanadium_consignment-000001 --set code=VFC-44 --set grade_kind=fev80 --set ingot_count=260 --set cast_grams=78000000 --set casting_cents=1580.00 --set cast_on=2029-11-07
manifestline --db demo.db entity create vanadium_hazard_declaration --set vanadium_consignment=vanadium_consignment-000001 --set code=VHD-53 --set hazard_class=toxic --set document_count=8 --set declaration_cents=300.00 --set declared_on=2029-11-11
manifestline --db demo.db entity create vanadium_bonded_warehouse_receipt --set vanadium_consignment=vanadium_consignment-000001 --set code=VWR-62 --set warehouse_name="Bonded vanadium drum store" --set drum_count=600 --set stored_weight_grams=150000000 --set storage_cents=1080.00 --set received_on=2029-11-15
manifestline --db demo.db entity create vanadium_drumming_order --set vanadium_consignment=vanadium_consignment-000001 --set code=VDO-71 --set drum_count=600 --set drummed_grams=150000000 --set drumming_cents=1020.00 --set ordered_on=2029-11-19
manifestline --db demo.db entity transition vanadium_consignment vanadium_consignment-000001 drummed
manifestline --db demo.db report run vanadium-logistics-pipeline
manifestline --db demo.db report run vanadium-logistics-by-product-kind
manifestline --db demo.db report run vanadium-logistics-slag-lot-costs
manifestline --db demo.db analytics vanadium-logistics-health
```

## 191. Slate logistics (slate_logistics)

Worked slate-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create slate_consignment --set reference=SLT-704 --set slate_kind=roofing --set finish_kind=natural_cleft --set crate_count=640 --set freight_cents=98400.00 --set ship_on=2029-09-19
manifestline --db demo.db entity create slate_block_lot --set slate_consignment=slate_consignment-000001 --set code=SLTL-17 --set quarry_name="Penrhyn slate quarry" --set crate_count=640 --set block_grams=118400000 --set lot_cents=4860.00 --set received_on=2029-08-21
manifestline --db demo.db entity create slate_splitting_batch --set slate_consignment=slate_consignment-000001 --set code=SLTP-26 --set bench_name="Splitting bench four" --set block_count=480 --set split_grams=96400000 --set splitting_cents=1420.00 --set split_on=2029-08-14
manifestline --db demo.db entity create slate_flexural_assay --set slate_consignment=slate_consignment-000001 --set code=SLTA-35 --set water_absorption_bp=42 --set delamination_bp=18 --set sample_count=28 --set assay_cents=390.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create slate_trimming_run --set slate_consignment=slate_consignment-000001 --set code=SLTR-44 --set trim_kind=guillotine --set saw_count=12 --set trimmed_grams=88200000 --set trimming_cents=1180.00 --set trimmed_on=2029-09-04
manifestline --db demo.db entity create slate_origin_declaration --set slate_consignment=slate_consignment-000001 --set code=SLTD-53 --set declaration_kind=quarry_source --set quarry_count=3 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create slate_warehouse_receipt --set slate_consignment=slate_consignment-000001 --set code=SLTW-62 --set warehouse_name="Slate crate warehouse" --set crate_count=640 --set stored_weight_grams=112000000 --set storage_cents=760.00 --set received_on=2029-09-11
manifestline --db demo.db entity create slate_crating_order --set slate_consignment=slate_consignment-000001 --set code=SLTO-71 --set crate_count=640 --set crated_grams=112000000 --set crating_cents=940.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition slate_consignment slate_consignment-000001 split
manifestline --db demo.db report run slate-logistics-pipeline
manifestline --db demo.db report run slate-logistics-by-slate-kind
manifestline --db demo.db report run slate-logistics-block-lot-costs
manifestline --db demo.db analytics slate-logistics-health
```

## 192. Limestone logistics (limestone_logistics)

Worked limestone-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create limestone_consignment --set reference=LIM-812 --set limestone_kind=high_calcium --set product_kind=cement_feed --set wagon_count=240 --set freight_cents=127500.00 --set ship_on=2029-10-02
manifestline --db demo.db entity create limestone_quarry_lot --set limestone_consignment=limestone_consignment-000001 --set code=LIML-17 --set quarry_name="Buxton limestone quarry" --set wagon_count=240 --set stone_grams=158400000 --set lot_cents=6120.00 --set received_on=2029-08-21
manifestline --db demo.db entity create limestone_calcining_batch --set limestone_consignment=limestone_consignment-000001 --set code=LIMP-26 --set kiln_name="Rotary kiln two" --set charge_count=36 --set calcined_grams=84200000 --set calcining_cents=2140.00 --set calcined_on=2029-09-16
manifestline --db demo.db entity create limestone_purity_assay --set limestone_consignment=limestone_consignment-000001 --set code=LIMA-35 --set calcium_carbonate_bp=9640 --set silica_bp=210 --set sample_count=28 --set assay_cents=440.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create limestone_crushing_run --set limestone_consignment=limestone_consignment-000001 --set code=LIMR-44 --set crush_kind=cone --set crusher_count=4 --set crushed_grams=156000000 --set crushing_cents=1680.00 --set crushed_on=2029-09-21
manifestline --db demo.db entity create limestone_export_declaration --set limestone_consignment=limestone_consignment-000001 --set code=LIMD-53 --set declaration_kind=carbonate_content --set quarry_count=2 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create limestone_silo_receipt --set limestone_consignment=limestone_consignment-000001 --set code=LIMW-62 --set silo_name="Limestone silo terminal" --set wagon_count=240 --set stored_weight_grams=151200000 --set storage_cents=880.00 --set received_on=2029-09-11
manifestline --db demo.db entity create limestone_loading_order --set limestone_consignment=limestone_consignment-000001 --set code=LIMO-71 --set wagon_count=240 --set loaded_grams=151200000 --set loading_cents=1210.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition limestone_consignment limestone_consignment-000001 crushed
manifestline --db demo.db report run limestone-logistics-pipeline
manifestline --db demo.db report run limestone-logistics-by-limestone-kind
manifestline --db demo.db report run limestone-logistics-quarry-lot-costs
manifestline --db demo.db analytics limestone-logistics-health
```

## 193. Silica sand logistics (silica_sand_logistics)

Worked silica-sand-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create silica_sand_consignment --set reference=SIL-633 --set sand_kind=glass --set grade_kind=fine --set bulk_bag_count=880 --set freight_cents=86400.00 --set ship_on=2029-08-27
manifestline --db demo.db entity create silica_sand_pit_lot --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILL-17 --set pit_name="Kings Lynn silica pit" --set bulk_bag_count=880 --set sand_grams=79200000 --set lot_cents=3520.00 --set received_on=2029-08-21
manifestline --db demo.db entity create silica_sand_washing_batch --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILP-26 --set plant_name="Attrition washing plant" --set batch_count=28 --set washed_grams=72400000 --set washing_cents=960.00 --set washed_on=2029-08-06
manifestline --db demo.db entity create silica_sand_purity_assay --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILA-35 --set silica_bp=9940 --set iron_oxide_bp=38 --set sample_count=28 --set assay_cents=410.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create silica_sand_screening_run --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILR-44 --set screen_kind=vibrating --set screen_count=6 --set screened_grams=69800000 --set screening_cents=740.00 --set screened_on=2029-08-12
manifestline --db demo.db entity create silica_sand_export_declaration --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILD-53 --set declaration_kind=silica_content --set pit_count=2 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create silica_sand_silo_receipt --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILW-62 --set silo_name="Silica sand silo terminal" --set bulk_bag_count=880 --set stored_weight_grams=74800000 --set storage_cents=640.00 --set received_on=2029-09-11
manifestline --db demo.db entity create silica_sand_bagging_order --set silica_sand_consignment=silica_sand_consignment-000001 --set code=SILO-71 --set bulk_bag_count=880 --set bagged_grams=74800000 --set bagging_cents=820.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition silica_sand_consignment silica_sand_consignment-000001 washed
manifestline --db demo.db report run silica-sand-logistics-pipeline
manifestline --db demo.db report run silica-sand-logistics-by-sand-kind
manifestline --db demo.db report run silica-sand-logistics-pit-lot-costs
manifestline --db demo.db analytics silica-sand-logistics-health
```

## 194. Feldspar logistics (feldspar_logistics)

Worked feldspar-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create feldspar_consignment --set reference=FEL-518 --set feldspar_kind=potash --set product_kind=ceramic_glaze --set bulk_bag_count=560 --set freight_cents=79200.00 --set ship_on=2029-11-08
manifestline --db demo.db entity create feldspar_ore_lot --set feldspar_consignment=feldspar_consignment-000001 --set code=FELL-17 --set mine_name="Milas feldspar mine" --set bulk_bag_count=560 --set ore_grams=50400000 --set lot_cents=4180.00 --set received_on=2029-08-21
manifestline --db demo.db entity create feldspar_flotation_batch --set feldspar_consignment=feldspar_consignment-000001 --set code=FELP-26 --set plant_name="Flotation plant north" --set cell_count=18 --set floated_grams=48600000 --set flotation_cents=1320.00 --set floated_on=2029-10-19
manifestline --db demo.db entity create feldspar_alkali_assay --set feldspar_consignment=feldspar_consignment-000001 --set code=FELA-35 --set potash_bp=1080 --set soda_bp=320 --set sample_count=28 --set assay_cents=460.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create feldspar_milling_run --set feldspar_consignment=feldspar_consignment-000001 --set code=FELR-44 --set mill_kind=ball --set mill_count=3 --set milled_grams=46200000 --set milling_cents=1080.00 --set milled_on=2029-10-24
manifestline --db demo.db entity create feldspar_export_declaration --set feldspar_consignment=feldspar_consignment-000001 --set code=FELD-53 --set declaration_kind=alkali_content --set mine_count=4 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create feldspar_warehouse_receipt --set feldspar_consignment=feldspar_consignment-000001 --set code=FELW-62 --set warehouse_name="Feldspar bulk bag warehouse" --set bulk_bag_count=560 --set stored_weight_grams=47600000 --set storage_cents=580.00 --set received_on=2029-09-11
manifestline --db demo.db entity create feldspar_bagging_order --set feldspar_consignment=feldspar_consignment-000001 --set code=FELO-71 --set bulk_bag_count=560 --set bagged_grams=47600000 --set bagging_cents=710.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition feldspar_consignment feldspar_consignment-000001 milled
manifestline --db demo.db report run feldspar-logistics-pipeline
manifestline --db demo.db report run feldspar-logistics-by-feldspar-kind
manifestline --db demo.db report run feldspar-logistics-ore-lot-costs
manifestline --db demo.db analytics feldspar-logistics-health
```

## 195. Kaolin logistics (kaolin_logistics)

Worked kaolin-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create kaolin_consignment --set reference=KAO-441 --set kaolin_kind=china_clay --set product_kind=paper_coating --set pallet_count=720 --set freight_cents=91800.00 --set ship_on=2029-07-23
manifestline --db demo.db entity create kaolin_pit_lot --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOL-17 --set pit_name="St Austell kaolin pit" --set pallet_count=720 --set clay_grams=64800000 --set lot_cents=5340.00 --set received_on=2029-08-21
manifestline --db demo.db entity create kaolin_blunging_batch --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOP-26 --set plant_name="Blunging plant east" --set batch_count=24 --set blunged_grams=61800000 --set blunging_cents=1040.00 --set blunged_on=2029-07-02
manifestline --db demo.db entity create kaolin_brightness_assay --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOA-35 --set brightness_bp=8620 --set grit_bp=46 --set sample_count=28 --set assay_cents=430.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create kaolin_drying_run --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOR-44 --set dryer_kind=spray --set dryer_count=2 --set dried_grams=59400000 --set drying_cents=1260.00 --set dried_on=2029-07-09
manifestline --db demo.db entity create kaolin_export_declaration --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOD-53 --set declaration_kind=brightness --set pit_count=5 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create kaolin_warehouse_receipt --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOW-62 --set warehouse_name="Kaolin pallet warehouse" --set pallet_count=720 --set stored_weight_grams=61200000 --set storage_cents=690.00 --set received_on=2029-09-11
manifestline --db demo.db entity create kaolin_bagging_order --set kaolin_consignment=kaolin_consignment-000001 --set code=KAOO-71 --set pallet_count=720 --set bagged_grams=61200000 --set bagging_cents=880.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition kaolin_consignment kaolin_consignment-000001 refined
manifestline --db demo.db report run kaolin-logistics-pipeline
manifestline --db demo.db report run kaolin-logistics-by-kaolin-kind
manifestline --db demo.db report run kaolin-logistics-pit-lot-costs
manifestline --db demo.db analytics kaolin-logistics-health
```

## 196. Bentonite logistics (bentonite_logistics)

Worked bentonite-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create bentonite_consignment --set reference=BEN-927 --set bentonite_kind=sodium --set product_kind=drilling_mud --set bulk_bag_count=960 --set freight_cents=103200.00 --set ship_on=2029-12-03
manifestline --db demo.db entity create bentonite_pit_lot --set bentonite_consignment=bentonite_consignment-000001 --set code=BENL-17 --set pit_name="Milos bentonite pit" --set bulk_bag_count=960 --set clay_grams=86400000 --set lot_cents=3960.00 --set received_on=2029-08-21
manifestline --db demo.db entity create bentonite_activation_batch --set bentonite_consignment=bentonite_consignment-000001 --set code=BENP-26 --set plant_name="Soda activation plant" --set batch_count=32 --set activated_grams=88600000 --set activation_cents=1180.00 --set activated_on=2029-11-12
manifestline --db demo.db entity create bentonite_swelling_assay --set bentonite_consignment=bentonite_consignment-000001 --set code=BENA-35 --set swelling_bp=2840 --set moisture_bp=1120 --set sample_count=28 --set assay_cents=380.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create bentonite_milling_run --set bentonite_consignment=bentonite_consignment-000001 --set code=BENR-44 --set mill_kind=roller --set mill_count=5 --set milled_grams=84200000 --set milling_cents=920.00 --set milled_on=2029-11-18
manifestline --db demo.db entity create bentonite_export_declaration --set bentonite_consignment=bentonite_consignment-000001 --set code=BEND-53 --set declaration_kind=swelling_index --set pit_count=3 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create bentonite_warehouse_receipt --set bentonite_consignment=bentonite_consignment-000001 --set code=BENW-62 --set warehouse_name="Bentonite bulk bag warehouse" --set bulk_bag_count=960 --set stored_weight_grams=81600000 --set storage_cents=720.00 --set received_on=2029-09-11
manifestline --db demo.db entity create bentonite_bagging_order --set bentonite_consignment=bentonite_consignment-000001 --set code=BENO-71 --set bulk_bag_count=960 --set bagged_grams=81600000 --set bagging_cents=790.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition bentonite_consignment bentonite_consignment-000001 activated
manifestline --db demo.db report run bentonite-logistics-pipeline
manifestline --db demo.db report run bentonite-logistics-by-bentonite-kind
manifestline --db demo.db report run bentonite-logistics-pit-lot-costs
manifestline --db demo.db analytics bentonite-logistics-health
```

## 197. Perlite logistics (perlite_logistics)

Worked perlite-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create perlite_consignment --set reference=PER-356 --set perlite_kind=expanded_coarse --set product_kind=growing_medium --set bulk_bag_count=480 --set freight_cents=68400.00 --set ship_on=2029-06-17
manifestline --db demo.db entity create perlite_ore_lot --set perlite_consignment=perlite_consignment-000001 --set code=PERL-17 --set mine_name="Yali perlite mine" --set bulk_bag_count=480 --set ore_grams=19200000 --set lot_cents=2880.00 --set received_on=2029-08-21
manifestline --db demo.db entity create perlite_expansion_batch --set perlite_consignment=perlite_consignment-000001 --set code=PERP-26 --set furnace_name="Expansion furnace one" --set batch_count=40 --set expanded_grams=18200000 --set expansion_cents=980.00 --set expanded_on=2029-05-28
manifestline --db demo.db entity create perlite_density_assay --set perlite_consignment=perlite_consignment-000001 --set code=PERA-35 --set expansion_ratio_bp=1640 --set moisture_bp=86 --set sample_count=28 --set assay_cents=340.00 --set tested_on=2029-08-28
manifestline --db demo.db entity create perlite_screening_run --set perlite_consignment=perlite_consignment-000001 --set code=PERR-44 --set screen_kind=air_classified --set screen_count=4 --set screened_grams=16900000 --set screening_cents=560.00 --set screened_on=2029-06-03
manifestline --db demo.db entity create perlite_export_declaration --set perlite_consignment=perlite_consignment-000001 --set code=PERD-53 --set declaration_kind=bulk_density --set mine_count=2 --set declaration_cents=330.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create perlite_warehouse_receipt --set perlite_consignment=perlite_consignment-000001 --set code=PERW-62 --set warehouse_name="Perlite bulk bag warehouse" --set bulk_bag_count=480 --set stored_weight_grams=17400000 --set storage_cents=490.00 --set received_on=2029-09-11
manifestline --db demo.db entity create perlite_bagging_order --set perlite_consignment=perlite_consignment-000001 --set code=PERO-71 --set bulk_bag_count=480 --set bagged_grams=17400000 --set bagging_cents=630.00 --set ordered_on=2029-09-15
manifestline --db demo.db entity transition perlite_consignment perlite_consignment-000001 expanded
manifestline --db demo.db report run perlite-logistics-pipeline
manifestline --db demo.db report run perlite-logistics-by-perlite-kind
manifestline --db demo.db report run perlite-logistics-ore-lot-costs
manifestline --db demo.db analytics perlite-logistics-health
```

## 198. Banana export logistics (banana_export_logistics)

Worked banana-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create banana_consignment --set reference=BAN-704 --set cultivar_kind=cavendish --set pack_kind=carton --set carton_count=640 --set freight_cents=8640.00 --set ship_on=2029-04-18
manifestline --db demo.db entity create banana_plantation_lot --set banana_consignment=banana_consignment-000001 --set code=BPL-17 --set plantation_name="Cavendish valley plantation" --set carton_count=640 --set bunch_grams=30720000 --set fruit_cents=1740.00 --set received_on=2029-03-22
manifestline --db demo.db entity create banana_dehanding_batch --set banana_consignment=banana_consignment-000001 --set code=BDB-26 --set tank_name="Dehanding tank hall one" --set tank_count=24 --set cluster_grams=28800000 --set dehanding_cents=660.00 --set dehanded_on=2029-03-25
manifestline --db demo.db entity create banana_ripeness_assay --set banana_consignment=banana_consignment-000001 --set code=BRA-35 --set starch_bp=6120 --set firmness_bp=4380 --set sample_count=40 --set testing_cents=380.00 --set tested_on=2029-04-02
manifestline --db demo.db entity create banana_fungicide_treatment --set banana_consignment=banana_consignment-000001 --set code=BFT-44 --set treatment_kind=thiabendazole --set dip_count=36 --set treated_grams=29400000 --set treatment_cents=1180.00 --set treated_on=2029-04-08
manifestline --db demo.db entity create banana_export_certificate --set banana_consignment=banana_consignment-000001 --set code=BEC-53 --set certificate_kind=phytosanitary --set plantation_count=19 --set certificate_cents=260.00 --set declared_on=2029-04-11
manifestline --db demo.db entity create banana_cold_store_receipt --set banana_consignment=banana_consignment-000001 --set code=BCS-62 --set store_name="Banana cold store" --set carton_count=640 --set chilled_fruit_grams=30720000 --set chilling_cents=790.00 --set received_on=2029-04-14
manifestline --db demo.db entity create banana_carton_packing_order --set banana_consignment=banana_consignment-000001 --set code=BCP-71 --set carton_count=640 --set packed_fruit_grams=30720000 --set packing_cents=850.00 --set ordered_on=2029-04-16
manifestline --db demo.db entity transition banana_consignment banana_consignment-000001 packed
manifestline --db demo.db report run banana-export-logistics-pipeline
manifestline --db demo.db report run banana-export-logistics-by-cultivar-kind
manifestline --db demo.db report run banana-export-logistics-plantation-lot-costs
manifestline --db demo.db analytics banana-export-logistics-health
```

## 199. Citrus export logistics (citrus_export_logistics)

Worked citrus-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create citrus_consignment --set reference=CIT-711 --set variety_kind=navel_orange --set pack_kind=carton --set carton_count=720 --set freight_cents=9270.00 --set ship_on=2029-05-28
manifestline --db demo.db entity create citrus_grove_lot --set citrus_consignment=citrus_consignment-000001 --set code=CGL-18 --set grove_name="Sunrise citrus grove" --set carton_count=720 --set fruit_grams=28800000 --set fruit_cents=1920.00 --set received_on=2029-05-06
manifestline --db demo.db entity create citrus_degreening_batch --set citrus_consignment=citrus_consignment-000001 --set code=CDB-27 --set line_name="Degreening line two" --set line_count=18 --set washed_grams=27000000 --set degreening_cents=720.00 --set degreened_on=2029-05-09
manifestline --db demo.db entity create citrus_brix_assay --set citrus_consignment=citrus_consignment-000001 --set code=CBA-36 --set brix_bp=1240 --set acid_bp=860 --set sample_count=48 --set testing_cents=395.00 --set tested_on=2029-05-13
manifestline --db demo.db entity create citrus_waxing_run --set citrus_consignment=citrus_consignment-000001 --set code=CWR-45 --set wax_kind=carnauba --set brush_count=42 --set waxed_grams=27600000 --set waxing_cents=1040.00 --set waxed_on=2029-05-17
manifestline --db demo.db entity create citrus_export_certificate --set citrus_consignment=citrus_consignment-000001 --set code=CEC-54 --set certificate_kind=canker_free --set grove_count=23 --set certificate_cents=275.00 --set declared_on=2029-05-20
manifestline --db demo.db entity create citrus_cold_store_receipt --set citrus_consignment=citrus_consignment-000001 --set code=CCS-63 --set store_name="Citrus cold store" --set carton_count=720 --set chilled_fruit_grams=28800000 --set chilling_cents=835.00 --set received_on=2029-05-23
manifestline --db demo.db entity create citrus_carton_packing_order --set citrus_consignment=citrus_consignment-000001 --set code=CCP-72 --set carton_count=720 --set packed_fruit_grams=28800000 --set packing_cents=905.00 --set ordered_on=2029-05-26
manifestline --db demo.db entity transition citrus_consignment citrus_consignment-000001 waxed
manifestline --db demo.db report run citrus-export-logistics-pipeline
manifestline --db demo.db report run citrus-export-logistics-by-variety-kind
manifestline --db demo.db report run citrus-export-logistics-grove-lot-costs
manifestline --db demo.db analytics citrus-export-logistics-health
```

## 200. Avocado export logistics (avocado_export_logistics)

Worked avocado-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create avocado_consignment --set reference=AVO-718 --set variety_kind=hass --set pack_kind=tray_pack --set tray_count=480 --set freight_cents=7980.00 --set ship_on=2029-06-25
manifestline --db demo.db entity create avocado_orchard_lot --set avocado_consignment=avocado_consignment-000001 --set code=AOL-19 --set orchard_name="Hass hillside orchard" --set tray_count=480 --set fruit_grams=14400000 --set fruit_cents=2310.00 --set received_on=2029-06-03
manifestline --db demo.db entity create avocado_brushing_batch --set avocado_consignment=avocado_consignment-000001 --set code=ABB-28 --set brush_name="Brushing line three" --set brush_count=30 --set sized_grams=13680000 --set brushing_cents=590.00 --set brushed_on=2029-06-06
manifestline --db demo.db entity create avocado_dry_matter_assay --set avocado_consignment=avocado_consignment-000001 --set code=ADA-37 --set dry_matter_bp=2340 --set oil_bp=1520 --set sample_count=36 --set testing_cents=430.00 --set tested_on=2029-06-10
manifestline --db demo.db entity create avocado_ripening_run --set avocado_consignment=avocado_consignment-000001 --set code=ARR-46 --set conditioning_kind=ethylene --set room_count=14 --set conditioned_grams=12960000 --set conditioning_cents=1260.00 --set conditioned_on=2029-06-14
manifestline --db demo.db entity create avocado_export_certificate --set avocado_consignment=avocado_consignment-000001 --set code=AEC-55 --set certificate_kind=organic --set orchard_count=16 --set certificate_cents=295.00 --set declared_on=2029-06-17
manifestline --db demo.db entity create avocado_cold_store_receipt --set avocado_consignment=avocado_consignment-000001 --set code=ACS-64 --set store_name="Avocado cold store" --set tray_count=480 --set chilled_fruit_grams=14400000 --set chilling_cents=760.00 --set received_on=2029-06-20
manifestline --db demo.db entity create avocado_tray_packing_order --set avocado_consignment=avocado_consignment-000001 --set code=ATP-73 --set tray_count=480 --set packed_fruit_grams=14400000 --set packing_cents=820.00 --set ordered_on=2029-06-23
manifestline --db demo.db entity transition avocado_consignment avocado_consignment-000001 graded
manifestline --db demo.db report run avocado-export-logistics-pipeline
manifestline --db demo.db report run avocado-export-logistics-by-variety-kind
manifestline --db demo.db report run avocado-export-logistics-orchard-lot-costs
manifestline --db demo.db analytics avocado-export-logistics-health
```

## 201. Mango export logistics (mango_export_logistics)

Worked mango-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create mango_consignment --set reference=MAN-725 --set variety_kind=kent --set pack_kind=carton --set carton_count=720 --set freight_cents=9540.00 --set ship_on=2029-07-23
manifestline --db demo.db entity create mango_orchard_lot --set mango_consignment=mango_consignment-000001 --set code=MOL-20 --set orchard_name="Kent mango orchard" --set carton_count=720 --set fruit_grams=25920000 --set fruit_cents=2050.00 --set received_on=2029-07-01
manifestline --db demo.db entity create mango_desapping_batch --set mango_consignment=mango_consignment-000001 --set code=MDB-29 --set rack_name="Desapping rack hall" --set rack_count=40 --set drained_grams=24480000 --set desapping_cents=640.00 --set desapped_on=2029-07-04
manifestline --db demo.db entity create mango_brix_assay --set mango_consignment=mango_consignment-000001 --set code=MBA-38 --set brix_bp=1480 --set firmness_bp=3960 --set sample_count=44 --set testing_cents=405.00 --set tested_on=2029-07-08
manifestline --db demo.db entity create mango_hot_water_treatment --set mango_consignment=mango_consignment-000001 --set code=MHT-47 --set treatment_kind=hot_water --set tank_count=22 --set treated_grams=23760000 --set treatment_cents=1320.00 --set treated_on=2029-07-12
manifestline --db demo.db entity create mango_export_certificate --set mango_consignment=mango_consignment-000001 --set code=MEC-56 --set certificate_kind=fruit_fly_free --set orchard_count=21 --set certificate_cents=285.00 --set declared_on=2029-07-15
manifestline --db demo.db entity create mango_cold_store_receipt --set mango_consignment=mango_consignment-000001 --set code=MCS-65 --set store_name="Mango cold store" --set carton_count=720 --set chilled_fruit_grams=25920000 --set chilling_cents=810.00 --set received_on=2029-07-18
manifestline --db demo.db entity create mango_carton_packing_order --set mango_consignment=mango_consignment-000001 --set code=MCP-74 --set carton_count=720 --set packed_fruit_grams=25920000 --set packing_cents=880.00 --set ordered_on=2029-07-21
manifestline --db demo.db entity transition mango_consignment mango_consignment-000001 treated
manifestline --db demo.db report run mango-export-logistics-pipeline
manifestline --db demo.db report run mango-export-logistics-by-variety-kind
manifestline --db demo.db report run mango-export-logistics-orchard-lot-costs
manifestline --db demo.db analytics mango-export-logistics-health
```

## 202. Pineapple export logistics (pineapple_export_logistics)

Worked pineapple-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create pineapple_consignment --set reference=PIN-732 --set variety_kind=md2 --set pack_kind=carton --set carton_count=560 --set freight_cents=8370.00 --set ship_on=2029-08-27
manifestline --db demo.db entity create pineapple_field_lot --set pineapple_consignment=pineapple_consignment-000001 --set code=PFL-21 --set field_name="MD2 pineapple field" --set carton_count=560 --set fruit_grams=20160000 --set fruit_cents=1680.00 --set received_on=2029-08-05
manifestline --db demo.db entity create pineapple_waxing_batch --set pineapple_consignment=pineapple_consignment-000001 --set code=PWB-30 --set line_name="Pineapple waxing line" --set line_count=16 --set polished_grams=19080000 --set waxing_cents=615.00 --set waxed_on=2029-08-08
manifestline --db demo.db entity create pineapple_brix_assay --set pineapple_consignment=pineapple_consignment-000001 --set code=PBA-39 --set brix_bp=1350 --set translucency_bp=720 --set sample_count=38 --set testing_cents=390.00 --set tested_on=2029-08-12
manifestline --db demo.db entity create pineapple_crown_trimming_run --set pineapple_consignment=pineapple_consignment-000001 --set code=PCT-48 --set trim_kind=crown_trimmed --set bench_count=28 --set trimmed_grams=18360000 --set trimming_cents=540.00 --set trimmed_on=2029-08-16
manifestline --db demo.db entity create pineapple_export_certificate --set pineapple_consignment=pineapple_consignment-000001 --set code=PEC-57 --set certificate_kind=phytosanitary --set field_count=17 --set certificate_cents=265.00 --set declared_on=2029-08-19
manifestline --db demo.db entity create pineapple_cold_store_receipt --set pineapple_consignment=pineapple_consignment-000001 --set code=PCS-66 --set store_name="Pineapple cold store" --set carton_count=560 --set chilled_fruit_grams=20160000 --set chilling_cents=745.00 --set received_on=2029-08-22
manifestline --db demo.db entity create pineapple_carton_packing_order --set pineapple_consignment=pineapple_consignment-000001 --set code=PCP-75 --set carton_count=560 --set packed_fruit_grams=20160000 --set packing_cents=795.00 --set ordered_on=2029-08-25
manifestline --db demo.db entity transition pineapple_consignment pineapple_consignment-000001 crowned
manifestline --db demo.db report run pineapple-export-logistics-pipeline
manifestline --db demo.db report run pineapple-export-logistics-by-variety-kind
manifestline --db demo.db report run pineapple-export-logistics-field-lot-costs
manifestline --db demo.db analytics pineapple-export-logistics-health
```

## 203. Grape export logistics (grape_export_logistics)

Worked grape-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create grape_consignment --set reference=GRA-739 --set variety_kind=crimson --set pack_kind=carton --set carton_count=880 --set freight_cents=9810.00 --set ship_on=2029-09-24
manifestline --db demo.db entity create grape_vineyard_lot --set grape_consignment=grape_consignment-000001 --set code=GVL-22 --set vineyard_name="Crimson grape vineyard" --set carton_count=880 --set bunch_grams=17600000 --set fruit_cents=2480.00 --set received_on=2029-09-02
manifestline --db demo.db entity create grape_trimming_batch --set grape_consignment=grape_consignment-000001 --set code=GTB-31 --set bench_name="Grape trimming bench hall" --set bench_count=52 --set cluster_grams=16720000 --set trimming_cents=705.00 --set trimmed_on=2029-09-05
manifestline --db demo.db entity create grape_brix_assay --set grape_consignment=grape_consignment-000001 --set code=GBA-40 --set brix_bp=1820 --set acid_bp=640 --set sample_count=56 --set testing_cents=420.00 --set tested_on=2029-09-09
manifestline --db demo.db entity create grape_sulphur_fumigation_run --set grape_consignment=grape_consignment-000001 --set code=GSF-49 --set fumigation_kind=sulphur_dioxide --set chamber_count=12 --set fumigated_grams=15840000 --set fumigation_cents=1090.00 --set fumigated_on=2029-09-13
manifestline --db demo.db entity create grape_export_certificate --set grape_consignment=grape_consignment-000001 --set code=GEC-58 --set certificate_kind=pesticide_residue --set vineyard_count=25 --set certificate_cents=290.00 --set declared_on=2029-09-16
manifestline --db demo.db entity create grape_cold_store_receipt --set grape_consignment=grape_consignment-000001 --set code=GCS-67 --set store_name="Grape cold store" --set carton_count=880 --set chilled_fruit_grams=17600000 --set chilling_cents=860.00 --set received_on=2029-09-19
manifestline --db demo.db entity create grape_carton_packing_order --set grape_consignment=grape_consignment-000001 --set code=GCP-76 --set carton_count=880 --set packed_fruit_grams=17600000 --set packing_cents=940.00 --set ordered_on=2029-09-22
manifestline --db demo.db entity transition grape_consignment grape_consignment-000001 cooled
manifestline --db demo.db report run grape-export-logistics-pipeline
manifestline --db demo.db report run grape-export-logistics-by-variety-kind
manifestline --db demo.db report run grape-export-logistics-vineyard-lot-costs
manifestline --db demo.db analytics grape-export-logistics-health
```

## 204. Berry export logistics (berry_export_logistics)

Worked berry-export-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create berry_consignment --set reference=BER-746 --set berry_kind=blueberry --set pack_kind=punnet --set punnet_count=960 --set freight_cents=10350.00 --set ship_on=2029-10-29
manifestline --db demo.db entity create berry_field_lot --set berry_consignment=berry_consignment-000001 --set code=BFL-23 --set field_name="Blueberry field block" --set punnet_count=960 --set berry_grams=12000000 --set fruit_cents=2640.00 --set received_on=2029-10-07
manifestline --db demo.db entity create berry_sorting_batch --set berry_consignment=berry_consignment-000001 --set code=BSB-32 --set belt_name="Berry sorting belt one" --set belt_count=20 --set sorted_grams=11400000 --set sorting_cents=680.00 --set sorted_on=2029-10-10
manifestline --db demo.db entity create berry_firmness_assay --set berry_consignment=berry_consignment-000001 --set code=BFA-41 --set firmness_bp=5240 --set mould_bp=310 --set sample_count=64 --set testing_cents=445.00 --set tested_on=2029-10-14
manifestline --db demo.db entity create berry_precooling_run --set berry_consignment=berry_consignment-000001 --set code=BPR-50 --set cooling_kind=forced_air --set tunnel_count=10 --set precooled_grams=10800000 --set precooling_cents=1150.00 --set precooled_on=2029-10-18
manifestline --db demo.db entity create berry_export_certificate --set berry_consignment=berry_consignment-000001 --set code=BEC-59 --set certificate_kind=organic --set field_count=29 --set certificate_cents=305.00 --set declared_on=2029-10-21
manifestline --db demo.db entity create berry_cold_store_receipt --set berry_consignment=berry_consignment-000001 --set code=BCS-68 --set store_name="Berry cold store" --set punnet_count=960 --set chilled_berry_grams=12000000 --set chilling_cents=890.00 --set received_on=2029-10-24
manifestline --db demo.db entity create berry_punnet_packing_order --set berry_consignment=berry_consignment-000001 --set code=BPP-77 --set punnet_count=960 --set packed_berry_grams=12000000 --set packing_cents=970.00 --set ordered_on=2029-10-27
manifestline --db demo.db entity transition berry_consignment berry_consignment-000001 chilled
manifestline --db demo.db report run berry-export-logistics-pipeline
manifestline --db demo.db report run berry-export-logistics-by-berry-kind
manifestline --db demo.db report run berry-export-logistics-field-lot-costs
manifestline --db demo.db analytics berry-export-logistics-health
```

## 205. Semiconductor logistics (semiconductor_logistics)

Worked semiconductor-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create chip_consignment --set reference=CHIP-704 --set device_kind=logic --set pack_kind=cassette --set cassette_count=96 --set freight_cents=28450.00 --set ship_on=2029-05-14
manifestline --db demo.db entity create chip_wafer_lot --set chip_consignment=chip_consignment-000001 --set code=CWL-17 --set fab_name="North fab cleanroom" --set cassette_count=96 --set wafer_grams=177600000 --set wafer_cents=403200.00 --set received_on=2029-04-22
manifestline --db demo.db entity create chip_dicing_run --set chip_consignment=chip_consignment-000001 --set code=CDR-26 --set blade_kind=stealth --set wafer_count=2400 --set diced_grams=91200000 --set dicing_cents=6840.00 --set diced_on=2029-04-27
manifestline --db demo.db entity create chip_probe_test --set chip_consignment=chip_consignment-000001 --set code=CPT-35 --set yield_bp=9410 --set defect_bp=320 --set sample_count=480 --set probing_cents=3920.00 --set tested_on=2029-05-02
manifestline --db demo.db entity create chip_export_licence --set chip_consignment=chip_consignment-000001 --set code=CEL-44 --set licence_kind=dual_use --set fab_count=3 --set licence_cents=1475.00 --set declared_on=2029-05-05
manifestline --db demo.db entity create chip_dry_store_receipt --set chip_consignment=chip_consignment-000001 --set code=CDS-53 --set store_name="Dry nitrogen store" --set cassette_count=96 --set stored_grams=177600000 --set storage_cents=2210.00 --set received_on=2029-05-08
manifestline --db demo.db entity create chip_moisture_packing_order --set chip_consignment=chip_consignment-000001 --set code=CMP-62 --set cassette_count=96 --set packed_grams=177600000 --set packing_cents=3180.00 --set ordered_on=2029-05-10
manifestline --db demo.db entity create chip_carrier_inspection --set chip_consignment=chip_consignment-000001 --set code=CCI-71 --set carrier_kind=foup --set carrier_count=96 --set humidity_bp=1840 --set inspection_cents=960.00 --set inspected_on=2029-05-11
manifestline --db demo.db entity transition chip_consignment chip_consignment-000001 packed
manifestline --db demo.db report run semiconductor-logistics-pipeline
manifestline --db demo.db report run semiconductor-logistics-by-device-kind
manifestline --db demo.db report run semiconductor-logistics-wafer-lot-costs
manifestline --db demo.db analytics semiconductor-logistics-health
```

## 206. Wind turbine component logistics (wind_turbine_component_logistics)

Worked wind-turbine-component-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create turbine_component_consignment --set reference=WTC-714 --set component_kind=blade --set transport_kind=blade_trailer --set piece_count=27 --set freight_cents=196800.00 --set ship_on=2029-06-18
manifestline --db demo.db entity create turbine_component_factory_lot --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TFL-17 --set plant_name="Blade plant east" --set piece_count=27 --set component_grams=399600000000 --set component_cents=769500.00 --set received_on=2029-05-20
manifestline --db demo.db entity create turbine_component_coating_run --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TCR-26 --set coating_kind=marine_epoxy --set panel_count=162 --set coated_grams=398100000000 --set coating_cents=28400.00 --set coated_on=2029-05-28
manifestline --db demo.db entity create turbine_component_load_test --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TLT-35 --set strain_bp=6120 --set deflection_bp=1480 --set sample_count=27 --set testing_cents=19750.00 --set tested_on=2029-06-03
manifestline --db demo.db entity create turbine_component_route_permit --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TRP-44 --set permit_kind=oversize --set crossing_count=14 --set permit_cents=8620.00 --set declared_on=2029-06-07
manifestline --db demo.db entity create turbine_component_port_receipt --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TPR-53 --set port_name="Marshalling port quay" --set piece_count=27 --set stored_grams=399600000000 --set storage_cents=24100.00 --set received_on=2029-06-11
manifestline --db demo.db entity create turbine_component_securing_order --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TSO-62 --set piece_count=27 --set secured_grams=399600000000 --set securing_cents=16900.00 --set ordered_on=2029-06-14
manifestline --db demo.db entity create turbine_component_crane_booking --set turbine_component_consignment=turbine_component_consignment-000001 --set code=TCB-71 --set crane_kind=crawler --set lift_count=27 --set wind_limit_bp=4200 --set crane_cents=38600.00 --set booked_on=2029-06-15
manifestline --db demo.db entity transition turbine_component_consignment turbine_component_consignment-000001 marshalled
manifestline --db demo.db report run wind-turbine-component-logistics-pipeline
manifestline --db demo.db report run wind-turbine-component-logistics-by-component-kind
manifestline --db demo.db report run wind-turbine-component-logistics-factory-lot-costs
manifestline --db demo.db analytics wind-turbine-component-logistics-health
```

## 207. Rail rolling stock logistics (rail_rolling_stock_logistics)

Worked rail-rolling-stock-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create rolling_stock_consignment --set reference=RRS-724 --set vehicle_kind=freight_wagon --set move_kind=own_wheels --set vehicle_count=40 --set freight_cents=88400.00 --set ship_on=2029-07-22
manifestline --db demo.db entity create rolling_stock_works_lot --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RWL-17 --set works_name="Wagon works north" --set vehicle_count=40 --set vehicle_grams=1680000000000 --set vehicle_cents=656000.00 --set received_on=2029-06-24
manifestline --db demo.db entity create rolling_stock_wheel_profile_run --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RWP-26 --set profile_kind=freight --set wheelset_count=160 --set turned_grams=288000000 --set turning_cents=12400.00 --set turned_on=2029-07-01
manifestline --db demo.db entity create rolling_stock_brake_test --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RBT-35 --set brake_force_bp=8840 --set leakage_bp=260 --set sample_count=40 --set testing_cents=7380.00 --set tested_on=2029-07-06
manifestline --db demo.db entity create rolling_stock_gauge_clearance --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RGC-44 --set gauge_kind=standard --set route_count=6 --set clearance_cents=4910.00 --set surveyed_on=2029-07-10
manifestline --db demo.db entity create rolling_stock_depot_receipt --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RDR-53 --set depot_name="Formation depot" --set vehicle_count=40 --set stored_grams=1680000000000 --set storage_cents=9860.00 --set received_on=2029-07-15
manifestline --db demo.db entity create rolling_stock_coupling_order --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RCO-62 --set vehicle_count=40 --set coupled_grams=1680000000000 --set coupling_cents=6420.00 --set ordered_on=2029-07-18
manifestline --db demo.db entity create rolling_stock_paint_shop_order --set rolling_stock_consignment=rolling_stock_consignment-000001 --set code=RPS-71 --set livery_kind=operator --set panel_count=320 --set paint_grams=4860000 --set painting_cents=21900.00 --set painted_on=2029-07-19
manifestline --db demo.db entity transition rolling_stock_consignment rolling_stock_consignment-000001 formed
manifestline --db demo.db report run rail-rolling-stock-logistics-pipeline
manifestline --db demo.db report run rail-rolling-stock-logistics-by-vehicle-kind
manifestline --db demo.db report run rail-rolling-stock-logistics-works-lot-costs
manifestline --db demo.db analytics rail-rolling-stock-logistics-health
```

## 208. Ship engine logistics (ship_engine_logistics)

Worked ship-engine-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ship_engine_consignment --set reference=SEN-734 --set engine_kind=dual_fuel --set pack_kind=crated --set engine_count=18 --set freight_cents=142600.00 --set ship_on=2029-08-26
manifestline --db demo.db entity create ship_engine_works_lot --set ship_engine_consignment=ship_engine_consignment-000001 --set code=EWL-17 --set works_name="Engine works quay" --set engine_count=18 --set engine_grams=5148000000000 --set engine_cents=716400.00 --set received_on=2029-07-29
manifestline --db demo.db entity create ship_engine_preservation_run --set ship_engine_consignment=ship_engine_consignment-000001 --set code=EPR-26 --set preservative_kind=vapour_inhibitor --set cylinder_count=144 --set preserved_grams=8640000 --set preservation_cents=11750.00 --set preserved_on=2029-08-05
manifestline --db demo.db entity create ship_engine_test_bed_run --set ship_engine_consignment=ship_engine_consignment-000001 --set code=ETB-35 --set load_bp=9200 --set vibration_bp=1180 --set sample_count=18 --set testing_cents=26400.00 --set tested_on=2029-08-10
manifestline --db demo.db entity create ship_engine_class_certificate --set ship_engine_consignment=ship_engine_consignment-000001 --set code=ECC-44 --set certificate_kind=nox --set survey_count=18 --set certificate_cents=8930.00 --set declared_on=2029-08-14
manifestline --db demo.db entity create ship_engine_quay_receipt --set ship_engine_consignment=ship_engine_consignment-000001 --set code=EQR-53 --set quay_name="Heavy lift quay" --set engine_count=18 --set stored_grams=5148000000000 --set storage_cents=18300.00 --set received_on=2029-08-19
manifestline --db demo.db entity create ship_engine_crating_order --set ship_engine_consignment=ship_engine_consignment-000001 --set code=ECO-62 --set engine_count=18 --set crated_grams=5148000000000 --set crating_cents=21700.00 --set ordered_on=2029-08-22
manifestline --db demo.db entity create ship_engine_spare_kit --set ship_engine_consignment=ship_engine_consignment-000001 --set code=ESK-71 --set kit_kind=commissioning --set crate_count=36 --set kit_grams=129600000 --set kit_cents=34800.00 --set picked_on=2029-08-23
manifestline --db demo.db entity transition ship_engine_consignment ship_engine_consignment-000001 crated
manifestline --db demo.db report run ship-engine-logistics-pipeline
manifestline --db demo.db report run ship-engine-logistics-by-engine-kind
manifestline --db demo.db report run ship-engine-logistics-works-lot-costs
manifestline --db demo.db analytics ship-engine-logistics-health
```

## 209. Transformer logistics (transformer_logistics)

Worked transformer-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create power_transformer_consignment --set reference=XFM-744 --set transformer_kind=step_down --set move_kind=spmt --set unit_count=30 --set freight_cents=118900.00 --set ship_on=2029-09-30
manifestline --db demo.db entity create power_transformer_factory_lot --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XFL-17 --set factory_name="Transformer factory bay" --set unit_count=30 --set unit_grams=1920000000000 --set unit_cents=672000.00 --set received_on=2029-09-02
manifestline --db demo.db entity create power_transformer_oil_fill_run --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XOF-26 --set oil_kind=natural_ester --set tank_count=30 --set oil_grams=684000000 --set filling_cents=29300.00 --set filled_on=2029-09-09
manifestline --db demo.db entity create power_transformer_dielectric_test --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XDT-35 --set withstand_bp=9680 --set partial_discharge_bp=420 --set sample_count=30 --set testing_cents=15800.00 --set tested_on=2029-09-14
manifestline --db demo.db entity create power_transformer_route_survey --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XRS-44 --set survey_kind=bridge --set crossing_count=11 --set survey_cents=6740.00 --set surveyed_on=2029-09-18
manifestline --db demo.db entity create power_transformer_substation_receipt --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XSR-53 --set substation_name="Grid substation yard" --set unit_count=30 --set stored_grams=1920000000000 --set storage_cents=13900.00 --set received_on=2029-09-23
manifestline --db demo.db entity create power_transformer_bracing_order --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XBO-62 --set unit_count=30 --set braced_grams=1920000000000 --set bracing_cents=10400.00 --set ordered_on=2029-09-26
manifestline --db demo.db entity create power_transformer_bushing_kit --set power_transformer_consignment=power_transformer_consignment-000001 --set code=XBK-71 --set bushing_kind=composite --set crate_count=90 --set kit_grams=243000000 --set kit_cents=27600.00 --set picked_on=2029-09-27
manifestline --db demo.db entity transition power_transformer_consignment power_transformer_consignment-000001 preserved
manifestline --db demo.db report run transformer-logistics-pipeline
manifestline --db demo.db report run transformer-logistics-by-transformer-kind
manifestline --db demo.db report run transformer-logistics-factory-lot-costs
manifestline --db demo.db analytics transformer-logistics-health
```

## 210. Data centre equipment logistics (data_centre_equipment_logistics)

Worked data-centre-equipment-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create data_centre_consignment --set reference=DCE-754 --set equipment_kind=server_rack --set pack_kind=shock_mounted --set rack_count=72 --set freight_cents=96700.00 --set ship_on=2029-11-04
manifestline --db demo.db entity create data_centre_factory_lot --set data_centre_consignment=data_centre_consignment-000001 --set code=DFL-17 --set factory_name="Integration factory hall" --set rack_count=72 --set equipment_grams=104400000000 --set equipment_cents=849600.00 --set received_on=2029-10-07
manifestline --db demo.db entity create data_centre_rack_integration_run --set data_centre_consignment=data_centre_consignment-000001 --set code=DRI-26 --set integration_kind=compute --set node_count=2880 --set integrated_grams=103680000000 --set integration_cents=42100.00 --set integrated_on=2029-10-14
manifestline --db demo.db entity create data_centre_burn_in_test --set data_centre_consignment=data_centre_consignment-000001 --set code=DBT-35 --set load_bp=8750 --set error_bp=180 --set sample_count=720 --set testing_cents=18900.00 --set tested_on=2029-10-19
manifestline --db demo.db entity create data_centre_site_access_permit --set data_centre_consignment=data_centre_consignment-000001 --set code=DSA-44 --set permit_kind=security_clearance --set visit_count=24 --set permit_cents=3260.00 --set declared_on=2029-10-23
manifestline --db demo.db entity create data_centre_white_space_receipt --set data_centre_consignment=data_centre_consignment-000001 --set code=DWS-53 --set hall_name="White space hall four" --set rack_count=72 --set stored_grams=104400000000 --set storage_cents=11200.00 --set received_on=2029-10-28
manifestline --db demo.db entity create data_centre_shock_packing_order --set data_centre_consignment=data_centre_consignment-000001 --set code=DSP-62 --set rack_count=72 --set packed_grams=104400000000 --set packing_cents=15400.00 --set ordered_on=2029-10-31
manifestline --db demo.db entity create data_centre_battery_string --set data_centre_consignment=data_centre_consignment-000001 --set code=DBS-71 --set battery_kind=lithium_ion --set module_count=576 --set battery_grams=34560000000 --set battery_cents=61800.00 --set charged_on=2029-11-01
manifestline --db demo.db entity transition data_centre_consignment data_centre_consignment-000001 integrated
manifestline --db demo.db report run data-centre-equipment-logistics-pipeline
manifestline --db demo.db report run data-centre-equipment-logistics-by-equipment-kind
manifestline --db demo.db report run data-centre-equipment-logistics-factory-lot-costs
manifestline --db demo.db analytics data-centre-equipment-logistics-health
```

## 211. Medical imaging logistics (medical_imaging_logistics)

Worked medical-imaging-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create medical_imaging_consignment --set reference=MED-764 --set modality_kind=mri --set pack_kind=air_ride --set scanner_count=20 --set freight_cents=131400.00 --set ship_on=2029-12-09
manifestline --db demo.db entity create medical_imaging_factory_lot --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MFL-17 --set factory_name="Imaging factory bay" --set scanner_count=20 --set scanner_grams=196000000000 --set scanner_cents=1024000.00 --set received_on=2029-11-11
manifestline --db demo.db entity create medical_imaging_magnet_cooldown_run --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MMC-26 --set coolant_kind=helium --set magnet_count=20 --set coolant_grams=3600000 --set cooldown_cents=22800.00 --set cooled_on=2029-11-18
manifestline --db demo.db entity create medical_imaging_phantom_test --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MPT-35 --set uniformity_bp=9540 --set artefact_bp=310 --set sample_count=60 --set testing_cents=17400.00 --set tested_on=2029-11-23
manifestline --db demo.db entity create medical_imaging_radiation_licence --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MRL-44 --set licence_kind=installation --set site_count=20 --set licence_cents=9870.00 --set declared_on=2029-11-27
manifestline --db demo.db entity create medical_imaging_hospital_receipt --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MHR-53 --set hospital_name="University hospital dock" --set scanner_count=20 --set stored_grams=196000000000 --set storage_cents=14600.00 --set received_on=2029-12-02
manifestline --db demo.db entity create medical_imaging_crating_order --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MCO-62 --set scanner_count=20 --set crated_grams=196000000000 --set crating_cents=19300.00 --set ordered_on=2029-12-05
manifestline --db demo.db entity create medical_imaging_shielding_kit --set medical_imaging_consignment=medical_imaging_consignment-000001 --set code=MSK-71 --set shielding_kind=rf_cage --set panel_count=240 --set kit_grams=864000000 --set kit_cents=41500.00 --set picked_on=2029-12-06
manifestline --db demo.db entity transition medical_imaging_consignment medical_imaging_consignment-000001 shielded
manifestline --db demo.db report run medical-imaging-logistics-pipeline
manifestline --db demo.db report run medical-imaging-logistics-by-modality-kind
manifestline --db demo.db report run medical-imaging-logistics-factory-lot-costs
manifestline --db demo.db analytics medical-imaging-logistics-health
```

## 212. Iron ore logistics (iron_ore_logistics)

Worked iron-ore-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create iron_ore_export_consignment --set reference=FEO-704 --set ore_kind=hematite --set load_kind=unit_train --set wagon_count=640 --set freight_cents=28480.00 --set ship_on=2029-05-18
manifestline --db demo.db entity create iron_ore_export_mine_lot --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-L17 --set mine_name="Pilbara hematite mine" --set wagon_count=640 --set ore_grams=38400000000 --set ore_cents=19640.00 --set received_on=2029-04-22
manifestline --db demo.db entity create iron_ore_export_screening_run --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-S26 --set screen_name="Screen house two" --set screen_count=12 --set screened_grams=37900000000 --set screening_cents=2140.00 --set screened_on=2029-04-25
manifestline --db demo.db entity create iron_ore_export_grade_assay --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-A35 --set iron_content_bp=6200 --set silica_bp=410 --set sample_count=48 --set assay_cents=690.00 --set assayed_on=2029-05-02
manifestline --db demo.db entity create iron_ore_export_blending_run --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-B44 --set blend_kind=sinter_blend --set stacker_count=6 --set blended_grams=38200000000 --set blending_cents=1730.00 --set blended_on=2029-05-08
manifestline --db demo.db entity create iron_ore_export_moisture_certificate --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-C53 --set certificate_kind=transportable_limit --set hold_count=9 --set certificate_cents=420.00 --set declared_on=2029-05-11
manifestline --db demo.db entity create iron_ore_export_stockyard_receipt --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-W62 --set stockyard_name="Port stockyard east" --set wagon_count=640 --set stored_ore_grams=38400000000 --set storage_cents=1985.00 --set received_on=2029-05-14
manifestline --db demo.db entity create iron_ore_export_wagon_loading_order --set iron_ore_export_consignment=iron_ore_export_consignment-000001 --set code=FEO-P71 --set wagon_count=640 --set loaded_ore_grams=38400000000 --set loading_cents=2310.00 --set ordered_on=2029-05-16
manifestline --db demo.db entity transition iron_ore_export_consignment iron_ore_export_consignment-000001 stockpiled
manifestline --db demo.db report run iron-ore-logistics-pipeline
manifestline --db demo.db report run iron-ore-logistics-by-ore-kind
manifestline --db demo.db report run iron-ore-logistics-mine-lot-costs
manifestline --db demo.db analytics iron-ore-logistics-health
```

## 213. Bauxite logistics (bauxite_logistics)

Worked bauxite-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create bauxite_consignment --set reference=BAU-704 --set ore_kind=gibbsitic --set load_kind=barge --set barge_count=48 --set freight_cents=19680.00 --set ship_on=2029-06-18
manifestline --db demo.db entity create bauxite_mine_lot --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-L17 --set pit_name="North laterite pit" --set barge_count=48 --set ore_grams=14400000000 --set ore_cents=12160.00 --set received_on=2029-05-22
manifestline --db demo.db entity create bauxite_washing_run --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-S26 --set washer_name="Log washer hall one" --set washer_count=8 --set washed_grams=13900000000 --set washing_cents=1640.00 --set washed_on=2029-05-25
manifestline --db demo.db entity create bauxite_alumina_assay --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-A35 --set available_alumina_bp=4600 --set reactive_silica_bp=380 --set sample_count=40 --set assay_cents=610.00 --set assayed_on=2029-06-02
manifestline --db demo.db entity create bauxite_beneficiation_run --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-B44 --set process_kind=hydrocyclone --set cyclone_count=14 --set beneficiated_grams=14100000000 --set beneficiation_cents=1490.00 --set processed_on=2029-06-08
manifestline --db demo.db entity create bauxite_export_certificate --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-C53 --set certificate_kind=quality --set hold_count=7 --set certificate_cents=385.00 --set declared_on=2029-06-11
manifestline --db demo.db entity create bauxite_port_receipt --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-W62 --set terminal_name="River bulk terminal" --set barge_count=48 --set stored_ore_grams=14400000000 --set storage_cents=1720.00 --set received_on=2029-06-14
manifestline --db demo.db entity create bauxite_barge_loading_order --set bauxite_consignment=bauxite_consignment-000001 --set code=BAU-P71 --set barge_count=48 --set loaded_ore_grams=14400000000 --set loading_cents=2050.00 --set ordered_on=2029-06-16
manifestline --db demo.db entity transition bauxite_consignment bauxite_consignment-000001 washed
manifestline --db demo.db report run bauxite-logistics-pipeline
manifestline --db demo.db report run bauxite-logistics-by-ore-kind
manifestline --db demo.db report run bauxite-logistics-mine-lot-costs
manifestline --db demo.db analytics bauxite-logistics-health
```

## 214. Alumina logistics (alumina_logistics)

Worked alumina-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create alumina_consignment --set reference=ALU-704 --set grade_kind=smelter_grade --set pack_kind=big_bag --set bag_count=960 --set freight_cents=14280.00 --set ship_on=2029-07-18
manifestline --db demo.db entity create alumina_refinery_lot --set alumina_consignment=alumina_consignment-000001 --set code=ALU-L17 --set refinery_name="Coastal alumina refinery" --set bag_count=960 --set alumina_grams=1440000000 --set lot_cents=16840.00 --set received_on=2029-06-22
manifestline --db demo.db entity create alumina_calcination_run --set alumina_consignment=alumina_consignment-000001 --set code=ALU-S26 --set kiln_name="Calciner line three" --set kiln_count=4 --set calcined_grams=1410000000 --set calcination_cents=2240.00 --set calcined_on=2029-06-25
manifestline --db demo.db entity create alumina_purity_assay --set alumina_consignment=alumina_consignment-000001 --set code=ALU-A35 --set alumina_purity_bp=9850 --set soda_bp=42 --set sample_count=36 --set assay_cents=540.00 --set assayed_on=2029-07-02
manifestline --db demo.db entity create alumina_milling_run --set alumina_consignment=alumina_consignment-000001 --set code=ALU-B44 --set mill_kind=ball_mill --set mill_count=6 --set milled_grams=1425000000 --set milling_cents=1180.00 --set milled_on=2029-07-08
manifestline --db demo.db entity create alumina_quality_certificate --set alumina_consignment=alumina_consignment-000001 --set code=ALU-C53 --set certificate_kind=purity --set silo_count=5 --set certificate_cents=360.00 --set declared_on=2029-07-11
manifestline --db demo.db entity create alumina_silo_receipt --set alumina_consignment=alumina_consignment-000001 --set code=ALU-W62 --set silo_name="Export silo bank" --set bag_count=960 --set stored_alumina_grams=1440000000 --set storage_cents=940.00 --set received_on=2029-07-14
manifestline --db demo.db entity create alumina_bagging_order --set alumina_consignment=alumina_consignment-000001 --set code=ALU-P71 --set bag_count=960 --set packed_alumina_grams=1440000000 --set bagging_cents=1125.00 --set ordered_on=2029-07-16
manifestline --db demo.db entity transition alumina_consignment alumina_consignment-000001 bagged
manifestline --db demo.db report run alumina-logistics-pipeline
manifestline --db demo.db report run alumina-logistics-by-grade-kind
manifestline --db demo.db report run alumina-logistics-refinery-lot-costs
manifestline --db demo.db analytics alumina-logistics-health
```

## 215. Urea logistics (urea_logistics)

Worked urea-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create urea_consignment --set reference=URE-704 --set grade_kind=granular --set pack_kind=palletised --set pallet_count=720 --set freight_cents=11840.00 --set ship_on=2029-08-18
manifestline --db demo.db entity create urea_plant_lot --set urea_consignment=urea_consignment-000001 --set code=URE-L17 --set plant_name="Ammonia urea complex" --set pallet_count=720 --set urea_grams=720000000 --set lot_cents=9640.00 --set received_on=2029-07-22
manifestline --db demo.db entity create urea_granulation_run --set urea_consignment=urea_consignment-000001 --set code=URE-S26 --set granulator_name="Granulation drum two" --set granulator_count=3 --set granulated_grams=714000000 --set granulation_cents=1320.00 --set granulated_on=2029-07-25
manifestline --db demo.db entity create urea_nitrogen_assay --set urea_consignment=urea_consignment-000001 --set code=URE-A35 --set nitrogen_bp=4640 --set biuret_bp=90 --set sample_count=32 --set assay_cents=470.00 --set assayed_on=2029-08-02
manifestline --db demo.db entity create urea_anticaking_run --set urea_consignment=urea_consignment-000001 --set code=URE-B44 --set coating_kind=amine --set coater_count=5 --set coated_grams=718000000 --set coating_cents=860.00 --set coated_on=2029-08-08
manifestline --db demo.db entity create urea_export_certificate --set urea_consignment=urea_consignment-000001 --set code=URE-C53 --set certificate_kind=nitrogen_content --set warehouse_count=4 --set certificate_cents=330.00 --set declared_on=2029-08-11
manifestline --db demo.db entity create urea_warehouse_receipt --set urea_consignment=urea_consignment-000001 --set code=URE-W62 --set warehouse_name="Fertiliser warehouse" --set pallet_count=720 --set stored_urea_grams=720000000 --set storage_cents=815.00 --set received_on=2029-08-14
manifestline --db demo.db entity create urea_palletising_order --set urea_consignment=urea_consignment-000001 --set code=URE-P71 --set pallet_count=720 --set packed_urea_grams=720000000 --set palletising_cents=975.00 --set ordered_on=2029-08-16
manifestline --db demo.db entity transition urea_consignment urea_consignment-000001 conditioned
manifestline --db demo.db report run urea-logistics-pipeline
manifestline --db demo.db report run urea-logistics-by-grade-kind
manifestline --db demo.db report run urea-logistics-plant-lot-costs
manifestline --db demo.db analytics urea-logistics-health
```

## 216. Sulphur logistics (sulphur_logistics)

Worked sulphur-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create sulphur_consignment --set reference=SUL-704 --set form_kind=prilled --set pack_kind=hopper_wagon --set hopper_count=180 --set freight_cents=13260.00 --set ship_on=2029-09-18
manifestline --db demo.db entity create sulphur_recovery_lot --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-L17 --set recovery_unit_name="Claus recovery unit" --set hopper_count=180 --set sulphur_grams=10800000000 --set lot_cents=7840.00 --set received_on=2029-08-22
manifestline --db demo.db entity create sulphur_forming_run --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-S26 --set former_name="Prilling tower one" --set former_count=7 --set formed_grams=10720000000 --set forming_cents=1090.00 --set formed_on=2029-08-25
manifestline --db demo.db entity create sulphur_purity_assay --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-A35 --set sulphur_purity_bp=9980 --set ash_bp=12 --set sample_count=28 --set assay_cents=430.00 --set assayed_on=2029-09-02
manifestline --db demo.db entity create sulphur_degassing_run --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-B44 --set degassing_kind=air_sparge --set sparger_count=9 --set degassed_grams=10760000000 --set degassing_cents=745.00 --set degassed_on=2029-09-08
manifestline --db demo.db entity create sulphur_hazard_certificate --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-C53 --set certificate_kind=hydrogen_sulphide --set pit_count=3 --set certificate_cents=395.00 --set declared_on=2029-09-11
manifestline --db demo.db entity create sulphur_yard_receipt --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-W62 --set yard_name="Sulphur block yard" --set hopper_count=180 --set stored_sulphur_grams=10800000000 --set storage_cents=690.00 --set received_on=2029-09-14
manifestline --db demo.db entity create sulphur_hopper_loading_order --set sulphur_consignment=sulphur_consignment-000001 --set code=SUL-P71 --set hopper_count=180 --set loaded_sulphur_grams=10800000000 --set loading_cents=1210.00 --set ordered_on=2029-09-16
manifestline --db demo.db entity transition sulphur_consignment sulphur_consignment-000001 formed
manifestline --db demo.db report run sulphur-logistics-pipeline
manifestline --db demo.db report run sulphur-logistics-by-form-kind
manifestline --db demo.db report run sulphur-logistics-recovery-lot-costs
manifestline --db demo.db analytics sulphur-logistics-health
```

## 217. Bitumen logistics (bitumen_logistics)

Worked bitumen-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create bitumen_consignment --set reference=BIT-704 --set grade_kind=penetration_60_70 --set pack_kind=drum --set drum_count=1440 --set freight_cents=16720.00 --set ship_on=2029-10-18
manifestline --db demo.db entity create bitumen_refinery_lot --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-L17 --set refinery_name="Vacuum residue refinery" --set drum_count=1440 --set bitumen_grams=288000000 --set lot_cents=13440.00 --set received_on=2029-09-22
manifestline --db demo.db entity create bitumen_heating_run --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-S26 --set heater_name="Hot oil heater two" --set heater_count=4 --set heated_grams=286000000 --set heating_cents=980.00 --set heated_on=2029-09-25
manifestline --db demo.db entity create bitumen_penetration_assay --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-A35 --set penetration_index_bp=6500 --set polymer_content_bp=320 --set sample_count=30 --set assay_cents=520.00 --set assayed_on=2029-10-02
manifestline --db demo.db entity create bitumen_modification_run --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-B44 --set modifier_kind=sbs --set mixer_count=5 --set modified_grams=287000000 --set modification_cents=1410.00 --set modified_on=2029-10-08
manifestline --db demo.db entity create bitumen_quality_certificate --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-C53 --set certificate_kind=penetration --set tank_count=6 --set certificate_cents=350.00 --set declared_on=2029-10-11
manifestline --db demo.db entity create bitumen_tank_receipt --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-W62 --set tank_farm_name="Heated bitumen tank farm" --set drum_count=1440 --set stored_bitumen_grams=288000000 --set storage_cents=1075.00 --set received_on=2029-10-14
manifestline --db demo.db entity create bitumen_drum_filling_order --set bitumen_consignment=bitumen_consignment-000001 --set code=BIT-P71 --set drum_count=1440 --set packed_bitumen_grams=288000000 --set filling_cents=1290.00 --set ordered_on=2029-10-16
manifestline --db demo.db entity transition bitumen_consignment bitumen_consignment-000001 heated
manifestline --db demo.db report run bitumen-logistics-pipeline
manifestline --db demo.db report run bitumen-logistics-by-grade-kind
manifestline --db demo.db report run bitumen-logistics-refinery-lot-costs
manifestline --db demo.db analytics bitumen-logistics-health
```

## 218. Ethanol logistics (ethanol_logistics)

Worked ethanol-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create ethanol_consignment --set reference=ETH-704 --set grade_kind=fuel_grade --set pack_kind=iso_tank --set tank_count=96 --set freight_cents=15440.00 --set ship_on=2029-11-18
manifestline --db demo.db entity create ethanol_distillery_lot --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-L17 --set distillery_name="Cane ethanol distillery" --set tank_count=96 --set ethanol_grams=1920000000 --set lot_cents=11280.00 --set received_on=2029-10-22
manifestline --db demo.db entity create ethanol_dehydration_run --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-S26 --set sieve_name="Molecular sieve unit" --set sieve_count=6 --set dehydrated_grams=1905000000 --set dehydration_cents=1240.00 --set dehydrated_on=2029-10-25
manifestline --db demo.db entity create ethanol_purity_assay --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-A35 --set ethanol_purity_bp=9950 --set water_bp=38 --set sample_count=34 --set assay_cents=495.00 --set assayed_on=2029-11-02
manifestline --db demo.db entity create ethanol_denaturing_run --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-B44 --set denaturant_kind=petrol --set blender_count=4 --set denatured_grams=1912000000 --set denaturing_cents=770.00 --set denatured_on=2029-11-08
manifestline --db demo.db entity create ethanol_excise_certificate --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-C53 --set certificate_kind=excise --set bond_count=3 --set certificate_cents=410.00 --set declared_on=2029-11-11
manifestline --db demo.db entity create ethanol_tank_farm_receipt --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-W62 --set tank_farm_name="Bonded ethanol tank farm" --set tank_count=96 --set stored_ethanol_grams=1920000000 --set storage_cents=965.00 --set received_on=2029-11-14
manifestline --db demo.db entity create ethanol_tank_loading_order --set ethanol_consignment=ethanol_consignment-000001 --set code=ETH-P71 --set tank_count=96 --set loaded_ethanol_grams=1920000000 --set loading_cents=1380.00 --set ordered_on=2029-11-16
manifestline --db demo.db entity transition ethanol_consignment ethanol_consignment-000001 denatured
manifestline --db demo.db report run ethanol-logistics-pipeline
manifestline --db demo.db report run ethanol-logistics-by-grade-kind
manifestline --db demo.db report run ethanol-logistics-distillery-lot-costs
manifestline --db demo.db analytics ethanol-logistics-health
```

## 219. Vaccine logistics (vaccine_logistics)

Worked vaccine-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create vaccine_consignment --set reference=VAC-704 --set vaccine_kind=mrna --set pack_kind=vial_tray --set shipper_count=640 --set freight_cents=9180.00 --set ship_on=2029-04-18
manifestline --db demo.db entity create vaccine_batch_lot --set vaccine_consignment=vaccine_consignment-000001 --set code=VBL-17 --set facility_name="Northgate fill facility" --set shipper_count=640 --set vial_grams=30720000 --set batch_cents=1960.00 --set received_on=2029-03-22
manifestline --db demo.db entity create vaccine_cold_chain_run --set vaccine_consignment=vaccine_consignment-000001 --set code=VCR-26 --set lane_name="Airport ultracold lane" --set logger_count=128 --set coolant_grams=18400000 --set excursion_bp=120 --set monitoring_cents=740.00 --set started_on=2029-03-25
manifestline --db demo.db entity create vaccine_potency_assay --set vaccine_consignment=vaccine_consignment-000001 --set code=VPA-35 --set potency_bp=9640 --set purity_bp=9910 --set sample_count=32 --set assay_cents=410.00 --set assayed_on=2029-04-02
manifestline --db demo.db entity create vaccine_fill_finish_run --set vaccine_consignment=vaccine_consignment-000001 --set code=VFF-44 --set fill_kind=vial --set line_count=12 --set filled_grams=29400000 --set filling_cents=1520.00 --set filled_on=2029-04-08
manifestline --db demo.db entity create vaccine_export_certificate --set vaccine_consignment=vaccine_consignment-000001 --set code=VEC-53 --set certificate_kind=batch_release --set site_count=4 --set certificate_cents=285.00 --set declared_on=2029-04-11
manifestline --db demo.db entity create vaccine_depot_receipt --set vaccine_consignment=vaccine_consignment-000001 --set code=VDR-62 --set depot_name="Regional vaccine depot" --set shipper_count=640 --set stored_grams=30720000 --set storage_cents=815.00 --set received_on=2029-04-14
manifestline --db demo.db entity create vaccine_shipper_packing_order --set vaccine_consignment=vaccine_consignment-000001 --set code=VSP-71 --set shipper_count=640 --set packed_grams=30720000 --set packing_cents=930.00 --set ordered_on=2029-04-16
manifestline --db demo.db entity transition vaccine_consignment vaccine_consignment-000001 packed
manifestline --db demo.db report run vaccine-logistics-pipeline
manifestline --db demo.db report run vaccine-logistics-by-vaccine-kind
manifestline --db demo.db report run vaccine-logistics-batch-lot-costs
manifestline --db demo.db analytics vaccine-logistics-health
```

## 220. Blood product logistics (blood_product_logistics)

Worked blood-product-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create blood_product_consignment --set reference=BLD-512 --set component_kind=red_cells --set pack_kind=validated_shipper --set cooler_count=480 --set freight_cents=6420.00 --set ship_on=2029-05-14
manifestline --db demo.db entity create blood_product_donation_lot --set blood_product_consignment=blood_product_consignment-000001 --set code=BDL-17 --set centre_name="Riverside donation centre" --set cooler_count=480 --set unit_grams=9600000 --set collection_cents=1240.00 --set collected_on=2029-04-20
manifestline --db demo.db entity create blood_product_screening_run --set blood_product_consignment=blood_product_consignment-000001 --set code=BSR-26 --set panel_kind=infectious_disease --set analyser_count=8 --set sample_grams=240000 --set screening_cents=860.00 --set screened_on=2029-04-24
manifestline --db demo.db entity create blood_product_compatibility_assay --set blood_product_consignment=blood_product_consignment-000001 --set code=BCA-35 --set match_bp=9980 --set antibody_bp=140 --set sample_count=48 --set assay_cents=390.00 --set assayed_on=2029-04-28
manifestline --db demo.db entity create blood_product_component_processing_run --set blood_product_consignment=blood_product_consignment-000001 --set code=BCP-44 --set process_kind=leucodepletion --set centrifuge_count=6 --set processed_grams=9200000 --set processing_cents=1180.00 --set processed_on=2029-05-02
manifestline --db demo.db entity create blood_product_transfusion_certificate --set blood_product_consignment=blood_product_consignment-000001 --set code=BTC-53 --set certificate_kind=donor_screening --set centre_count=9 --set certificate_cents=260.00 --set declared_on=2029-05-06
manifestline --db demo.db entity create blood_product_blood_bank_receipt --set blood_product_consignment=blood_product_consignment-000001 --set code=BBR-62 --set bank_name="Central blood bank" --set cooler_count=480 --set stored_grams=9600000 --set storage_cents=690.00 --set received_on=2029-05-09
manifestline --db demo.db entity create blood_product_cooler_packing_order --set blood_product_consignment=blood_product_consignment-000001 --set code=BPO-71 --set cooler_count=480 --set packed_grams=9600000 --set packing_cents=540.00 --set ordered_on=2029-05-11
manifestline --db demo.db entity transition blood_product_consignment blood_product_consignment-000001 packed
manifestline --db demo.db report run blood-product-logistics-pipeline
manifestline --db demo.db report run blood-product-logistics-by-component-kind
manifestline --db demo.db report run blood-product-logistics-donation-lot-costs
manifestline --db demo.db analytics blood-product-logistics-health
```

## 221. Organ transport logistics (organ_transport_logistics)

Worked organ-transport-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create organ_transport_consignment --set reference=ORG-318 --set organ_kind=kidney --set pack_kind=perfusion_device --set case_count=24 --set freight_cents=12850.00 --set ship_on=2029-06-09
manifestline --db demo.db entity create organ_transport_donor_referral_lot --set organ_transport_consignment=organ_transport_consignment-000001 --set code=ODL-17 --set hospital_name="University transplant hospital" --set case_count=24 --set organ_grams=360000 --set referral_cents=2100.00 --set referred_on=2029-05-18
manifestline --db demo.db entity create organ_transport_perfusion_run --set organ_transport_consignment=organ_transport_consignment-000001 --set code=OPR-26 --set device_name="Hypothermic perfusion unit" --set pump_count=4 --set perfusate_grams=48000 --set flow_bp=8750 --set perfusion_cents=3400.00 --set started_on=2029-05-21
manifestline --db demo.db entity create organ_transport_viability_assay --set organ_transport_consignment=organ_transport_consignment-000001 --set code=OVA-35 --set viability_bp=9230 --set lactate_bp=610 --set sample_count=18 --set assay_cents=920.00 --set assayed_on=2029-05-24
manifestline --db demo.db entity create organ_transport_preservation_run --set organ_transport_consignment=organ_transport_consignment-000001 --set code=OPV-44 --set preservation_kind=hypothermic_perfusion --set circuit_count=4 --set preserved_grams=355000 --set preservation_cents=2750.00 --set preserved_on=2029-05-27
manifestline --db demo.db entity create organ_transport_transplant_certificate --set organ_transport_consignment=organ_transport_consignment-000001 --set code=OTC-53 --set certificate_kind=allocation --set hospital_count=3 --set certificate_cents=480.00 --set declared_on=2029-05-30
manifestline --db demo.db entity create organ_transport_theatre_receipt --set organ_transport_consignment=organ_transport_consignment-000001 --set code=OTR-62 --set theatre_name="Transplant theatre suite" --set case_count=24 --set stored_grams=360000 --set storage_cents=610.00 --set received_on=2029-06-03
manifestline --db demo.db entity create organ_transport_case_packing_order --set organ_transport_consignment=organ_transport_consignment-000001 --set code=OCP-71 --set case_count=24 --set packed_grams=360000 --set packing_cents=780.00 --set ordered_on=2029-06-06
manifestline --db demo.db entity transition organ_transport_consignment organ_transport_consignment-000001 packed
manifestline --db demo.db report run organ-transport-logistics-pipeline
manifestline --db demo.db report run organ-transport-logistics-by-organ-kind
manifestline --db demo.db report run organ-transport-logistics-donor-referral-lot-costs
manifestline --db demo.db analytics organ-transport-logistics-health
```

## 222. Currency shipment logistics (currency_shipment_logistics)

Worked currency-shipment-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create currency_shipment_consignment --set reference=CUR-926 --set currency_kind=banknotes --set pack_kind=sealed_cassette --set cassette_count=360 --set freight_cents=7840.00 --set ship_on=2029-07-16
manifestline --db demo.db entity create currency_shipment_vault_lot --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CVL-17 --set vault_name="Central vault hall" --set cassette_count=360 --set note_grams=8640000 --set counting_cents=1330.00 --set received_on=2029-06-22
manifestline --db demo.db entity create currency_shipment_counting_run --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CCR-26 --set machine_name="High speed note sorter" --set sorter_count=10 --set counted_grams=8640000 --set reject_bp=85 --set counting_cents=980.00 --set counted_on=2029-06-25
manifestline --db demo.db entity create currency_shipment_authenticity_assay --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CAA-35 --set authenticity_bp=9995 --set soiling_bp=320 --set sample_count=64 --set assay_cents=450.00 --set assayed_on=2029-06-29
manifestline --db demo.db entity create currency_shipment_sealing_run --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CSR-44 --set seal_kind=numbered_seal --set station_count=14 --set sealed_grams=8640000 --set sealing_cents=620.00 --set sealed_on=2029-07-03
manifestline --db demo.db entity create currency_shipment_central_bank_certificate --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CBC-53 --set certificate_kind=issuance --set branch_count=22 --set certificate_cents=310.00 --set declared_on=2029-07-07
manifestline --db demo.db entity create currency_shipment_vault_receipt --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CVR-62 --set strongroom_name="Regional strongroom" --set cassette_count=360 --set stored_grams=8640000 --set storage_cents=720.00 --set received_on=2029-07-10
manifestline --db demo.db entity create currency_shipment_cassette_packing_order --set currency_shipment_consignment=currency_shipment_consignment-000001 --set code=CPO-71 --set cassette_count=360 --set packed_grams=8640000 --set packing_cents=590.00 --set ordered_on=2029-07-13
manifestline --db demo.db entity transition currency_shipment_consignment currency_shipment_consignment-000001 counted
manifestline --db demo.db report run currency-shipment-logistics-pipeline
manifestline --db demo.db report run currency-shipment-logistics-by-currency-kind
manifestline --db demo.db report run currency-shipment-logistics-vault-lot-costs
manifestline --db demo.db analytics currency-shipment-logistics-health
```

## 223. Bullion logistics (bullion_logistics)

Worked bullion-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create bullion_consignment --set reference=BUL-441 --set metal_kind=gold --set pack_kind=sealed_crate --set crate_count=240 --set freight_cents=11260.00 --set ship_on=2029-08-20
manifestline --db demo.db entity create bullion_refinery_lot --set bullion_consignment=bullion_consignment-000001 --set code=BRL-17 --set refinery_name="Meridian refinery" --set crate_count=240 --set bar_grams=9600000 --set refining_cents=2480.00 --set received_on=2029-07-26
manifestline --db demo.db entity create bullion_melting_run --set bullion_consignment=bullion_consignment-000001 --set code=BMR-26 --set furnace_name="Induction furnace two" --set crucible_count=16 --set cast_grams=9580000 --set loss_bp=45 --set melting_cents=1890.00 --set cast_on=2029-07-29
manifestline --db demo.db entity create bullion_fineness_assay --set bullion_consignment=bullion_consignment-000001 --set code=BFA-35 --set fineness_bp=9990 --set impurity_bp=80 --set sample_count=40 --set assay_cents=670.00 --set assayed_on=2029-08-02
manifestline --db demo.db entity create bullion_bar_stamping_run --set bullion_consignment=bullion_consignment-000001 --set code=BSM-44 --set stamp_kind=serial_number --set press_count=5 --set stamped_grams=9600000 --set stamping_cents=840.00 --set stamped_on=2029-08-06
manifestline --db demo.db entity create bullion_vault_certificate --set bullion_consignment=bullion_consignment-000001 --set code=BVC-53 --set certificate_kind=assay --set vault_count=2 --set certificate_cents=390.00 --set declared_on=2029-08-10
manifestline --db demo.db entity create bullion_vault_receipt --set bullion_consignment=bullion_consignment-000001 --set code=BVR-62 --set vault_name="Bullion vault annex" --set crate_count=240 --set stored_grams=9600000 --set storage_cents=910.00 --set received_on=2029-08-13
manifestline --db demo.db entity create bullion_crate_packing_order --set bullion_consignment=bullion_consignment-000001 --set code=BCT-71 --set crate_count=240 --set packed_grams=9600000 --set packing_cents=660.00 --set ordered_on=2029-08-16
manifestline --db demo.db entity transition bullion_consignment bullion_consignment-000001 assayed
manifestline --db demo.db report run bullion-logistics-pipeline
manifestline --db demo.db report run bullion-logistics-by-metal-kind
manifestline --db demo.db report run bullion-logistics-refinery-lot-costs
manifestline --db demo.db analytics bullion-logistics-health
```

## 224. Gemstone logistics (gemstone_logistics)

Worked gemstone-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create gemstone_consignment --set reference=GEM-607 --set stone_kind=diamond --set pack_kind=sealed_parcel --set parcel_count=720 --set freight_cents=8940.00 --set ship_on=2029-09-17
manifestline --db demo.db entity create gemstone_mine_lot --set gemstone_consignment=gemstone_consignment-000001 --set code=GML-17 --set mine_name="Kalahari rough mine" --set parcel_count=720 --set rough_grams=288000 --set sorting_cents=1710.00 --set received_on=2029-08-24
manifestline --db demo.db entity create gemstone_cutting_run --set gemstone_consignment=gemstone_consignment-000001 --set code=GCR-26 --set workshop_name="Facet cutting workshop" --set wheel_count=28 --set polished_grams=144000 --set yield_bp=5120 --set cutting_cents=2260.00 --set cut_on=2029-08-28
manifestline --db demo.db entity create gemstone_grading_assay --set gemstone_consignment=gemstone_consignment-000001 --set code=GGA-35 --set clarity_bp=9410 --set colour_bp=9780 --set sample_count=56 --set assay_cents=780.00 --set assayed_on=2029-09-01
manifestline --db demo.db entity create gemstone_parcel_sorting_run --set gemstone_consignment=gemstone_consignment-000001 --set code=GPS-44 --set sort_kind=carat_band --set tray_count=36 --set sorted_grams=144000 --set sorting_cents=540.00 --set sorted_on=2029-09-05
manifestline --db demo.db entity create gemstone_export_certificate --set gemstone_consignment=gemstone_consignment-000001 --set code=GEC-53 --set certificate_kind=kimberley --set mine_count=6 --set certificate_cents=420.00 --set declared_on=2029-09-08
manifestline --db demo.db entity create gemstone_gem_vault_receipt --set gemstone_consignment=gemstone_consignment-000001 --set code=GVR-62 --set vault_name="Gemstone vault room" --set parcel_count=720 --set stored_grams=144000 --set storage_cents=610.00 --set received_on=2029-09-11
manifestline --db demo.db entity create gemstone_parcel_packing_order --set gemstone_consignment=gemstone_consignment-000001 --set code=GPP-71 --set parcel_count=720 --set packed_grams=144000 --set packing_cents=480.00 --set ordered_on=2029-09-14
manifestline --db demo.db entity transition gemstone_consignment gemstone_consignment-000001 sorted
manifestline --db demo.db report run gemstone-logistics-pipeline
manifestline --db demo.db report run gemstone-logistics-by-stone-kind
manifestline --db demo.db report run gemstone-logistics-mine-lot-costs
manifestline --db demo.db analytics gemstone-logistics-health
```

## 225. Watch and jewellery logistics (watch_jewellery_logistics)

Worked watch-jewellery-logistics records, created in dependency order so every
reference below points at a record created earlier in this section.

```bash
manifestline --db demo.db entity create watch_jewellery_consignment --set reference=WJ-283 --set piece_kind=wristwatch --set pack_kind=presentation_box --set box_count=480 --set freight_cents=7310.00 --set ship_on=2029-10-15
manifestline --db demo.db entity create watch_jewellery_atelier_lot --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WAL-17 --set atelier_name="Geneva watch atelier" --set box_count=480 --set piece_grams=192000 --set inspection_cents=1540.00 --set received_on=2029-09-21
manifestline --db demo.db entity create watch_jewellery_movement_service_run --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WMS-26 --set bench_name="Movement service bench" --set watchmaker_count=11 --set movement_grams=96000 --set accuracy_bp=9960 --set servicing_cents=1980.00 --set serviced_on=2029-09-25
manifestline --db demo.db entity create watch_jewellery_authenticity_assay --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WAA-35 --set authenticity_bp=9940 --set hallmark_bp=9880 --set sample_count=44 --set assay_cents=860.00 --set assayed_on=2029-09-29
manifestline --db demo.db entity create watch_jewellery_setting_run --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WSR-44 --set setting_kind=bezel --set bench_count=18 --set set_grams=188000 --set setting_cents=1420.00 --set set_on=2029-10-03
manifestline --db demo.db entity create watch_jewellery_valuation_certificate --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WVC-53 --set certificate_kind=valuation --set atelier_count=7 --set certificate_cents=510.00 --set declared_on=2029-10-06
manifestline --db demo.db entity create watch_jewellery_boutique_receipt --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WBR-62 --set boutique_name="Flagship boutique vault" --set box_count=480 --set stored_grams=192000 --set storage_cents=730.00 --set received_on=2029-10-09
manifestline --db demo.db entity create watch_jewellery_box_packing_order --set watch_jewellery_consignment=watch_jewellery_consignment-000001 --set code=WBP-71 --set box_count=480 --set packed_grams=192000 --set packing_cents=560.00 --set ordered_on=2029-10-12
manifestline --db demo.db entity transition watch_jewellery_consignment watch_jewellery_consignment-000001 inspected
manifestline --db demo.db report run watch-jewellery-logistics-pipeline
manifestline --db demo.db report run watch-jewellery-logistics-by-piece-kind
manifestline --db demo.db report run watch-jewellery-logistics-atelier-lot-costs
manifestline --db demo.db analytics watch-jewellery-logistics-health
```
