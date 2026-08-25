# Command reference

Generated from the CLI parser by `tools/command_reference.py`.

```text
usage: manifestline [-h] [--db DB] [--actor ACTOR] [--json]
                    {init,health,healthcheck,metrics,catalog,entity,report,check,calc,service,diary,export,import,backup,portal,sweep,search,analytics,audit}
                    ...

International freight-forwarding operations CLI

positional arguments:
  {init,health,healthcheck,metrics,catalog,entity,report,check,calc,service,diary,export,import,backup,portal,sweep,search,analytics,audit}
    init                initialise the database
    health              health summary
    healthcheck         alias of health
    metrics             Prometheus metrics
    catalog             list catalogue entities
    entity              record operations
    report              reports
    check               reconciliation checks
    calc                freight calculators
    service             cross-record services
    diary               dated obligations
    export              export an entity as JSON
    import              import JSON records
    backup              backup operations
    portal              client portal exports
    sweep               idempotent expiry sweeps
    search              cross-catalogue search
    analytics           freight analytics
    audit               audit trail

options:
  -h, --help            show this help message and exit
  --db DB               database path (default from MANIFESTLINE_DB)
  --actor ACTOR         acting staff code/name (or MANIFESTLINE_ACTOR)
  --json                emit JSON
```

## analytics

```text
usage: manifestline analytics [-h] [--today TODAY]
                              {agricultural-machinery-logistics-health,aircraft-engines-health,alumina-logistics-health,aluminium-logistics-health,ammonia-logistics-health,audit-recovery-by-scope,avocado-export-logistics-health,ballast-water-health,banana-export-logistics-health,barley-malt-logistics-health,battery-logistics-health,bauxite-logistics-health,bentonite-logistics-health,berry-export-logistics-health,beverage-logistics-health,bitumen-logistics-health,blood-product-logistics-health,bonded-duty-exposure,booking-lead-times,bullion-logistics-health,bunkering-health,canal-transit-operations-health,carbon-capture-health,carrier-scorecard,cashew-logistics-health,cement-aggregates-health,charge-mix,chassis-pooling-health,chickpea-trade-logistics-health,citrus-export-logistics-health,client-profitability,clinical-trial-logistics-health,cobalt-logistics-health,coir-fibre-logistics-health,coking-coal-logistics-health,container-payload-safety,copper-concentrate-logistics-health,cork-logistics-health,cosmetics-logistics-health,cotton-trade-health,crane-hire-health,credit-hold-exposure,crew-change-health,cruise-ship-supply-health,currency-shipment-logistics-health,customs-transit-health,dangerous-goods-health,data-centre-equipment-logistics-health,defence-freight-health,dry-dock-operations-health,duty-variance,edible-oil-logistics-health,empty-repositioning-health,equine-transport-health,ethanol-logistics-health,feeder-network-load,feldspar-logistics-health,ferry-network-health,fertilizer-logistics-health,film-production-health,flax-fibre-logistics-health,flexitank-liquid-logistics-health,floriculture-logistics-health,footwear-logistics-health,free-trade-zone-health,frozen-meat-logistics-health,gemstone-logistics-health,general-average-adjustment-health,glass-ceramics-logistics-health,granite-marble-logistics-health,grape-export-logistics-health,graphite-logistics-health,gypsum-logistics-health,hemp-fibre-logistics-health,honey-export-logistics-health,hospital-equipment-health,hydrogen-logistics-health,inland-container-depot-health,inland-waterway-health,intermodal-network-health,invoice-ageing-buckets,iron-ore-logistics-health,jute-logistics-health,kaolin-logistics-health,laboratory-samples-health,lane-performance,lead-concentrate-logistics-health,lease-portfolio,leather-hide-logistics-health,lentil-trade-logistics-health,limestone-logistics-health,lithium-brine-logistics-health,livestock-shipping-health,lng-terminal-operations-health,maize-export-logistics-health,manganese-ore-logistics-health,mango-export-logistics-health,marine-salvage-health,medical-imaging-logistics-health,methanol-logistics-health,millet-trade-logistics-health,modal-mix,modular-housing-health,molybdenum-logistics-health,motorsport-logistics-health,natural-rubber-logistics-health,nickel-logistics-health,offshore-supply-health,offshore-wind-logistics-health,oil-spill-response-health,olive-oil-logistics-health,onboarding-funnel,orchestra-touring-health,organ-transport-logistics-health,pallet-pooling-health,perlite-logistics-health,pharma-lane-health,phosphate-logistics-health,pilotage-health,pineapple-export-logistics-health,pistachio-logistics-health,plastic-resin-logistics-health,polar-shipping-health,port-state-control-health,potash-logistics-health,quinoa-export-logistics-health,quote-funnel-by-mode,quote-win-rate,rail-rolling-stock-logistics-health,rail-wagon-leasing-health,ramie-fibre-logistics-health,rare-earth-logistics-health,retail-seasonal-health,rice-export-logistics-health,salt-bulk-logistics-health,satellite-freight-health,seafood-cold-chain-health,semiconductor-logistics-health,sesame-seed-logistics-health,ship-agency-health,ship-engine-logistics-health,ship-recycling-operations-health,shipping-emissions-trading-health,shore-power-operations-health,short-sea-network-health,silica-sand-logistics-health,sisal-fibre-logistics-health,slate-logistics-health,soda-ash-logistics-health,solar-panel-logistics-health,sorghum-trade-logistics-health,soybean-trade-logistics-health,spice-trade-logistics-health,sports-event-health,subsea-cable-logistics-health,sugar-bulk-trade-health,sulphur-logistics-health,tank-fleet-health,tea-export-logistics-health,tin-concentrate-logistics-health,tobacco-leaf-logistics-health,towage-health,transformer-logistics-health,tungsten-logistics-health,tyre-logistics-health,urea-logistics-health,vaccine-logistics-health,vanadium-logistics-health,vessel-chartering-health,watch-jewellery-logistics-health,wheat-export-logistics-health,wind-turbine-component-logistics-health,wood-pellet-logistics-health,wool-trade-logistics-health,yacht-transport-health,zinc-concentrate-logistics-health}

positional arguments:
  {agricultural-machinery-logistics-health,aircraft-engines-health,alumina-logistics-health,aluminium-logistics-health,ammonia-logistics-health,audit-recovery-by-scope,avocado-export-logistics-health,ballast-water-health,banana-export-logistics-health,barley-malt-logistics-health,battery-logistics-health,bauxite-logistics-health,bentonite-logistics-health,berry-export-logistics-health,beverage-logistics-health,bitumen-logistics-health,blood-product-logistics-health,bonded-duty-exposure,booking-lead-times,bullion-logistics-health,bunkering-health,canal-transit-operations-health,carbon-capture-health,carrier-scorecard,cashew-logistics-health,cement-aggregates-health,charge-mix,chassis-pooling-health,chickpea-trade-logistics-health,citrus-export-logistics-health,client-profitability,clinical-trial-logistics-health,cobalt-logistics-health,coir-fibre-logistics-health,coking-coal-logistics-health,container-payload-safety,copper-concentrate-logistics-health,cork-logistics-health,cosmetics-logistics-health,cotton-trade-health,crane-hire-health,credit-hold-exposure,crew-change-health,cruise-ship-supply-health,currency-shipment-logistics-health,customs-transit-health,dangerous-goods-health,data-centre-equipment-logistics-health,defence-freight-health,dry-dock-operations-health,duty-variance,edible-oil-logistics-health,empty-repositioning-health,equine-transport-health,ethanol-logistics-health,feeder-network-load,feldspar-logistics-health,ferry-network-health,fertilizer-logistics-health,film-production-health,flax-fibre-logistics-health,flexitank-liquid-logistics-health,floriculture-logistics-health,footwear-logistics-health,free-trade-zone-health,frozen-meat-logistics-health,gemstone-logistics-health,general-average-adjustment-health,glass-ceramics-logistics-health,granite-marble-logistics-health,grape-export-logistics-health,graphite-logistics-health,gypsum-logistics-health,hemp-fibre-logistics-health,honey-export-logistics-health,hospital-equipment-health,hydrogen-logistics-health,inland-container-depot-health,inland-waterway-health,intermodal-network-health,invoice-ageing-buckets,iron-ore-logistics-health,jute-logistics-health,kaolin-logistics-health,laboratory-samples-health,lane-performance,lead-concentrate-logistics-health,lease-portfolio,leather-hide-logistics-health,lentil-trade-logistics-health,limestone-logistics-health,lithium-brine-logistics-health,livestock-shipping-health,lng-terminal-operations-health,maize-export-logistics-health,manganese-ore-logistics-health,mango-export-logistics-health,marine-salvage-health,medical-imaging-logistics-health,methanol-logistics-health,millet-trade-logistics-health,modal-mix,modular-housing-health,molybdenum-logistics-health,motorsport-logistics-health,natural-rubber-logistics-health,nickel-logistics-health,offshore-supply-health,offshore-wind-logistics-health,oil-spill-response-health,olive-oil-logistics-health,onboarding-funnel,orchestra-touring-health,organ-transport-logistics-health,pallet-pooling-health,perlite-logistics-health,pharma-lane-health,phosphate-logistics-health,pilotage-health,pineapple-export-logistics-health,pistachio-logistics-health,plastic-resin-logistics-health,polar-shipping-health,port-state-control-health,potash-logistics-health,quinoa-export-logistics-health,quote-funnel-by-mode,quote-win-rate,rail-rolling-stock-logistics-health,rail-wagon-leasing-health,ramie-fibre-logistics-health,rare-earth-logistics-health,retail-seasonal-health,rice-export-logistics-health,salt-bulk-logistics-health,satellite-freight-health,seafood-cold-chain-health,semiconductor-logistics-health,sesame-seed-logistics-health,ship-agency-health,ship-engine-logistics-health,ship-recycling-operations-health,shipping-emissions-trading-health,shore-power-operations-health,short-sea-network-health,silica-sand-logistics-health,sisal-fibre-logistics-health,slate-logistics-health,soda-ash-logistics-health,solar-panel-logistics-health,sorghum-trade-logistics-health,soybean-trade-logistics-health,spice-trade-logistics-health,sports-event-health,subsea-cable-logistics-health,sugar-bulk-trade-health,sulphur-logistics-health,tank-fleet-health,tea-export-logistics-health,tin-concentrate-logistics-health,tobacco-leaf-logistics-health,towage-health,transformer-logistics-health,tungsten-logistics-health,tyre-logistics-health,urea-logistics-health,vaccine-logistics-health,vanadium-logistics-health,vessel-chartering-health,watch-jewellery-logistics-health,wheat-export-logistics-health,wind-turbine-component-logistics-health,wood-pellet-logistics-health,wool-trade-logistics-health,yacht-transport-health,zinc-concentrate-logistics-health}

options:
  -h, --help            show this help message and exit
  --today TODAY
```

## audit

```text
usage: manifestline audit [-h] [--limit LIMIT]

options:
  -h, --help     show this help message and exit
  --limit LIMIT
```

## backup

```text
usage: manifestline backup [-h] {create,restore} ...

positional arguments:
  {create,restore}

options:
  -h, --help        show this help message and exit
```

## calc

```text
usage: manifestline calc [-h] {list,run} ...

positional arguments:
  {list,run}

options:
  -h, --help  show this help message and exit
```

## catalog

```text
usage: manifestline catalog [-h]

options:
  -h, --help  show this help message and exit
```

## check

```text
usage: manifestline check [-h] {list,run} ...

positional arguments:
  {list,run}

options:
  -h, --help  show this help message and exit
```

## diary

```text
usage: manifestline diary [-h] [--today TODAY] [--horizon-days HORIZON_DAYS]

options:
  -h, --help            show this help message and exit
  --today TODAY
  --horizon-days HORIZON_DAYS
```

## entity

```text
usage: manifestline entity [-h] {create,list,get,update,transition} ...

positional arguments:
  {create,list,get,update,transition}

options:
  -h, --help            show this help message and exit
```

## export

```text
usage: manifestline export [-h] entity

positional arguments:
  entity

options:
  -h, --help  show this help message and exit
```

## health

```text
usage: manifestline health [-h]

options:
  -h, --help  show this help message and exit
```

## healthcheck

```text
usage: manifestline healthcheck [-h]

options:
  -h, --help  show this help message and exit
```

## import

```text
usage: manifestline import [-h] entity path

positional arguments:
  entity
  path

options:
  -h, --help  show this help message and exit
```

## init

```text
usage: manifestline init [-h]

options:
  -h, --help  show this help message and exit
```

## metrics

```text
usage: manifestline metrics [-h]

options:
  -h, --help  show this help message and exit
```

## portal

```text
usage: manifestline portal [-h] {export} ...

positional arguments:
  {export}

options:
  -h, --help  show this help message and exit
```

## report

```text
usage: manifestline report [-h] {list,run} ...

positional arguments:
  {list,run}

options:
  -h, --help  show this help message and exit
```

## search

```text
usage: manifestline search [-h] [--limit LIMIT] query

positional arguments:
  query

options:
  -h, --help     show this help message and exit
  --limit LIMIT
```

## service

```text
usage: manifestline service [-h]
                            {confirm-booking,accept-quote,assess-duty,issue-invoice,close-consolidation,record-payment,screen-party,advance-milestone,credit-position,file-claim,approve-claim,draw-letter-of-credit,record-emissions,approve-heavy-lift,post-accrual,approve-write-off,close-nonconformance,record-sync-run,detention-position,landed-cost,dunning-ladder,milestone-forecast,reefer-excursion-position,audit-recovery-position,onboarding-readiness,pharma-excursion-position,tank-maintenance-position,vehicle-damage-position,bonded-duty-position,feeder-rotation-position,exhibition-reexport-position,barge-voyage-position,short-sea-sailing-position,ferry-sailing-position,intermodal-journey-position,agency-port-call-position,bunker-delivery-position,salvage-case-position,offshore-supply-run-position,towage-job-position,pilotage-assignment-position,empty-repositioning-plan-position,pallet-pool-account-position,hazmat-consignment-position,transit-declaration-position,ftz-admission-position,ballast-water-plan-position,crew-change-request-position,defence-consignment-position,cement-consignment-position,film-shipment-position,sports-event-consignment-position,orchestra-tour-consignment-position,motorsport-consignment-position,satellite-consignment-position,traction-battery-consignment-position,hydrogen-consignment-position,co2-capture-consignment-position,hospital-equipment-consignment-position,lab-sample-consignment-position,seasonal-retail-consignment-position,yacht-shipment-position,aero-engine-consignment-position,crane-hire-booking-position,modular-home-shipment-position,canal-transit-booking-position,offshore-wind-campaign-position,polar-voyage-position,subsea-cable-project-position,fertilizer-consignment-position,livestock-consignment-position,resin-consignment-position,sugar-consignment-position,equine-consignment-position,floriculture-consignment-position,seafood-consignment-position,tyre-consignment-position,beverage-consignment-position,cosmetics-consignment-position,footwear-consignment-position,rail-wagon-lease-position,chassis-pool-agreement-position,drydock-booking-position,inland-depot-consignment-position,vessel-charter-fixture-position,lng-cargo-position,oil-spill-incident-position,port-state-inspection-position,shore-power-connection-position,aluminium-consignment-position,cotton-contract-position,glass-ceramic-consignment-position,cruise-supply-order-position,steel-shipment-position,timber-shipment-position,produce-shipment-position,wine-shipment-position,leather-hide-consignment-position,natural-rubber-consignment-position,ship-recycling-project-position,emissions-voyage-account-position,solar-panel-consignment-position,spice-consignment-position,tobacco-leaf-consignment-position,wool-consignment-position,lithium-brine-consignment-position,rare-earth-consignment-position,graphite-consignment-position,phosphate-consignment-position,potash-consignment-position,ammonia-consignment-position,methanol-consignment-position,soda-ash-consignment-position,salt-bulk-consignment-position,gypsum-consignment-position,copper-concentrate-consignment-position,manganese-ore-consignment-position,iron-ore-shipment-position,coking-coal-shipment-position,wood-pellet-shipment-position,wheat-export-shipment-position,rice-export-shipment-position,barley-malt-shipment-position,cashew-consignment-position,pistachio-consignment-position,olive-oil-consignment-position,honey-consignment-position,cork-consignment-position,jute-consignment-position,tea-consignment-position,sesame-consignment-position,flax-consignment-position,hemp-consignment-position,sisal-consignment-position,coir-consignment-position,ramie-consignment-position,quinoa-consignment-position,lentil-consignment-position,chickpea-consignment-position,soybean-consignment-position,maize-export-shipment-position,sorghum-consignment-position,millet-consignment-position,zinc-concentrate-consignment-position,lead-concentrate-consignment-position,tin-concentrate-consignment-position,cobalt-consignment-position,tungsten-consignment-position,molybdenum-consignment-position,vanadium-consignment-position,slate-consignment-position,limestone-consignment-position,silica-sand-consignment-position,feldspar-consignment-position,kaolin-consignment-position,bentonite-consignment-position,perlite-consignment-position,banana-consignment-position,citrus-consignment-position,avocado-consignment-position,mango-consignment-position,pineapple-consignment-position,grape-consignment-position,berry-consignment-position,chip-consignment-position,turbine-component-consignment-position,rolling-stock-consignment-position,ship-engine-consignment-position,power-transformer-consignment-position,data-centre-consignment-position,medical-imaging-consignment-position,bauxite-consignment-position,alumina-consignment-position,urea-consignment-position,sulphur-consignment-position,bitumen-consignment-position,ethanol-consignment-position,vaccine-consignment-position,blood-product-consignment-position,organ-transport-consignment-position,currency-shipment-consignment-position,bullion-consignment-position,gemstone-consignment-position,watch-jewellery-consignment-position,credit-exposure-position}
                            ...

positional arguments:
  {confirm-booking,accept-quote,assess-duty,issue-invoice,close-consolidation,record-payment,screen-party,advance-milestone,credit-position,file-claim,approve-claim,draw-letter-of-credit,record-emissions,approve-heavy-lift,post-accrual,approve-write-off,close-nonconformance,record-sync-run,detention-position,landed-cost,dunning-ladder,milestone-forecast,reefer-excursion-position,audit-recovery-position,onboarding-readiness,pharma-excursion-position,tank-maintenance-position,vehicle-damage-position,bonded-duty-position,feeder-rotation-position,exhibition-reexport-position,barge-voyage-position,short-sea-sailing-position,ferry-sailing-position,intermodal-journey-position,agency-port-call-position,bunker-delivery-position,salvage-case-position,offshore-supply-run-position,towage-job-position,pilotage-assignment-position,empty-repositioning-plan-position,pallet-pool-account-position,hazmat-consignment-position,transit-declaration-position,ftz-admission-position,ballast-water-plan-position,crew-change-request-position,defence-consignment-position,cement-consignment-position,film-shipment-position,sports-event-consignment-position,orchestra-tour-consignment-position,motorsport-consignment-position,satellite-consignment-position,traction-battery-consignment-position,hydrogen-consignment-position,co2-capture-consignment-position,hospital-equipment-consignment-position,lab-sample-consignment-position,seasonal-retail-consignment-position,yacht-shipment-position,aero-engine-consignment-position,crane-hire-booking-position,modular-home-shipment-position,canal-transit-booking-position,offshore-wind-campaign-position,polar-voyage-position,subsea-cable-project-position,fertilizer-consignment-position,livestock-consignment-position,resin-consignment-position,sugar-consignment-position,equine-consignment-position,floriculture-consignment-position,seafood-consignment-position,tyre-consignment-position,beverage-consignment-position,cosmetics-consignment-position,footwear-consignment-position,rail-wagon-lease-position,chassis-pool-agreement-position,drydock-booking-position,inland-depot-consignment-position,vessel-charter-fixture-position,lng-cargo-position,oil-spill-incident-position,port-state-inspection-position,shore-power-connection-position,aluminium-consignment-position,cotton-contract-position,glass-ceramic-consignment-position,cruise-supply-order-position,steel-shipment-position,timber-shipment-position,produce-shipment-position,wine-shipment-position,leather-hide-consignment-position,natural-rubber-consignment-position,ship-recycling-project-position,emissions-voyage-account-position,solar-panel-consignment-position,spice-consignment-position,tobacco-leaf-consignment-position,wool-consignment-position,lithium-brine-consignment-position,rare-earth-consignment-position,graphite-consignment-position,phosphate-consignment-position,potash-consignment-position,ammonia-consignment-position,methanol-consignment-position,soda-ash-consignment-position,salt-bulk-consignment-position,gypsum-consignment-position,copper-concentrate-consignment-position,manganese-ore-consignment-position,iron-ore-shipment-position,coking-coal-shipment-position,wood-pellet-shipment-position,wheat-export-shipment-position,rice-export-shipment-position,barley-malt-shipment-position,cashew-consignment-position,pistachio-consignment-position,olive-oil-consignment-position,honey-consignment-position,cork-consignment-position,jute-consignment-position,tea-consignment-position,sesame-consignment-position,flax-consignment-position,hemp-consignment-position,sisal-consignment-position,coir-consignment-position,ramie-consignment-position,quinoa-consignment-position,lentil-consignment-position,chickpea-consignment-position,soybean-consignment-position,maize-export-shipment-position,sorghum-consignment-position,millet-consignment-position,zinc-concentrate-consignment-position,lead-concentrate-consignment-position,tin-concentrate-consignment-position,cobalt-consignment-position,tungsten-consignment-position,molybdenum-consignment-position,vanadium-consignment-position,slate-consignment-position,limestone-consignment-position,silica-sand-consignment-position,feldspar-consignment-position,kaolin-consignment-position,bentonite-consignment-position,perlite-consignment-position,banana-consignment-position,citrus-consignment-position,avocado-consignment-position,mango-consignment-position,pineapple-consignment-position,grape-consignment-position,berry-consignment-position,chip-consignment-position,turbine-component-consignment-position,rolling-stock-consignment-position,ship-engine-consignment-position,power-transformer-consignment-position,data-centre-consignment-position,medical-imaging-consignment-position,bauxite-consignment-position,alumina-consignment-position,urea-consignment-position,sulphur-consignment-position,bitumen-consignment-position,ethanol-consignment-position,vaccine-consignment-position,blood-product-consignment-position,organ-transport-consignment-position,currency-shipment-consignment-position,bullion-consignment-position,gemstone-consignment-position,watch-jewellery-consignment-position,credit-exposure-position}

options:
  -h, --help            show this help message and exit
```

## sweep

```text
usage: manifestline sweep [-h] [--today TODAY]

options:
  -h, --help     show this help message and exit
  --today TODAY
```
