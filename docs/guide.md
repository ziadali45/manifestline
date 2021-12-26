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
