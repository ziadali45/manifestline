# Changelog

## Unreleased

## 1.0.8 - 2026-09-17

- Assayed position and health modules are spec tables built by
  shared factories instead of repeated function bodies.

## 1.0.7 - 2026-09-16

- No default actor: commands other than init, health and metrics
  require --actor or MANIFESTLINE_ACTOR and refuse otherwise.

## 1.0.6 - 2026-09-15

- Detention, EDI backlog, budget variance, emissions and permit
  expiry aggregate in SQL; area reports count through the engine
  authorisation boundary.

## 1.0.5 - 2026-09-15

- Reference-collision check runs as one SQL EXISTS pass through a
  shared store aggregate instead of loading both tables.

## 1.0.4 - 2026-09-15

- Report and position services take an explicit date from the CLI
  boundary instead of reading the clock; dead store helper removed;
  invoice payment uses the declared transition graph directly.

## 1.0.3 - 2026-09-14

- Staff seat identity resolves by code first and refuses ambiguous
  names; derived writes refuse readonly fields; portal sharing
  requires a shipment-attached document; the reference-collision
  check compares shipment and booking references.

## 1.0.2 - 2026-09-14

- Specialist analytics, calculator, check and service modules are
  named for their freight domains rather than release batches.

## 1.0.1 - 2026-09-11

- Version, lockfile and registry-count assertions agree across the
  tree after the 1.0.0 release.

## 1.0.0 - 2026-09-09

- Twenty-seven further freight areas (banana, citrus, avocado, mango,
  pineapple, grape and berry export; semiconductor, wind turbine
  component, rail rolling stock, ship engine, transformer, data
  centre equipment and medical imaging; bauxite, alumina, urea,
  sulphur, bitumen and ethanol; vaccine, blood product, organ
  transport, currency shipment, bullion, gemstone and watch
  jewellery): 1,848 record types across 231 areas, 905 reports, 205
  reconciliation checks and 238 calculators, each area with position
  service, health analytics, guide section and exact outcome suites.
- Commodity health and report tests are table-driven from shared
  consignment rows; guide-derived area behaviour tests consolidate
  into one parametrized suite; packed-check scenarios share helpers.
- Editor configuration aligned with the formatter; security and
  troubleshooting guidance added to the README.

## 0.9.0 - 2026-03-20

- Twenty-eight commodity freight areas (tea, sesame, flax, hemp,
  sisal, coir, ramie, quinoa, lentil, chickpea, soybean, maize,
  sorghum, millet, zinc, lead, tin, cobalt, tungsten, molybdenum,
  vanadium, slate, limestone, silica sand, feldspar, kaolin,
  bentonite, perlite): 1,632 record types across 204 areas, 797
  reports, 178 checks and 210 calculators. Commodity positions are
  reachable through the service CLI.
- Unknown quantities stay unknown through ratio calculations;
  schema setup recreates a manually dropped entity table; health
  analytics and processed positions resolve through shared spec
  builders; behaviour cases derive from the executed guide.

## 0.8.1 - 2025-07-03

- Area behaviour helper no longer shadows an entity field named
  `moves`; port-operations behaviour cases pass again.

## 0.8.0 - 2025-06-30

- Twenty-four further freight areas (lithium brine, rare earths,
  graphite, phosphate, potash, ammonia, methanol, soda ash, salt,
  gypsum, copper concentrate, manganese ore, iron ore, coking coal,
  wood pellets, wheat, rice, barley malt, cashew, pistachio, olive
  oil, honey, cork, jute): 1,408 record types across 176 areas,
  685 reports, 150 checks and 182 calculators.
- Operations analytics, credit-note reconciliation and authorisation
  resolve through SQL joins and point queries instead of whole-table
  scans; migrated reference columns keep their foreign keys; schema
  setup is skipped when the catalogue fingerprint matches.
- Area behaviour tests share one parametrize scaffold; position
  services for the new areas assert exact cross-record outcomes.

## 0.7.1 - 2025-01-22

- Analytics dispatch passes the reference date to the invoice
  ageing command, which previously failed at runtime; every
  analytics command is now exercised on an empty database.

## 0.7.0 - 2025-01-10

- Sixteen further freight areas (agricultural machinery, clinical
  trials, edible oils, flexitanks, frozen meat, general average,
  granite and marble, leather hides, natural rubber, nickel, ship
  recycling, emissions trading, solar panels, spices, tobacco leaf,
  wool): 1,216 record types across 152 areas, 589 reports, 138
  checks and 170 calculators.
- Staff records require the staff-management seat on every write
  path, closing a role-escalation gap on update and transition.
- Catalogue and report registries derive from one area list; diary
  obligations and catalogue counts aggregate in chunked SQL; the
  analytics registry derives from module functions.
- Position services, health analytics, exact report outcomes and CLI
  scenarios for the new areas, wired through the shared registries.

## 0.6.1 - 2024-08-15

- Overpaid-invoice and duplicate-reference checks compare in SQL
  instead of scanning projected rows in Python; report spec modules
  use consistent quoting.

## 0.6.0 - 2024-08-07

- Twenty-eight further freight areas (offshore wind, subsea cable,
  canal transit, polar shipping, livestock, fertiliser, sugar, plastic
  resin, tyres, equine, floriculture, seafood, beverages, cosmetics,
  footwear, rail wagon leasing, chassis pooling, inland depots, dry
  docks, vessel chartering, port state control, oil spill response,
  shore power, LNG terminals, aluminium, cotton, glass and ceramics,
  cruise ship supply): 1,088 record types across 136 areas, 525
  reports, 122 checks and 138 calculators.
- Position services, health analytics, exact report outcomes and CLI
  scenarios for the new areas, wired through the shared registries.
- Shared test seeding helpers and position heads replace copied
  scaffolding; calculator ceiling and share helpers live in one home.

## 0.5.1 - 2024-02-18

- Restricted-party screening matches by token overlap with the real
  score recorded; read seats re-check authorisation after staff
  changes, so a mid-run suspension takes effect immediately.
- Quality totals aggregate in SQL; the unused per-entity search
  primitive is removed.

## 0.5.0 - 2024-02-08

- Sixteen specialist freight areas (cement aggregates, film production,
  sports events, orchestra touring, motorsport, satellite freight,
  battery and hydrogen logistics, carbon capture, hospital equipment,
  laboratory samples, seasonal retail, yacht transport, aircraft
  engines, crane hire and modular housing): 864 record types across
  108 areas, 413 reports, 98 checks and 114 calculators.
- Specialist position services and health analytics for all sixteen
  areas, wired through the shared service and analytics registries.
- Report and check runs authorise once per run through a read seat;
  catalogue search runs as chunked union queries with window counts.
- VAT rate and detention free days are injected from configuration
  with typed validation; CLI overrides still win.
- Specialist and marine test scenarios share builder modules instead
  of copied seeding.

## 0.4.0 - 2023-10-16

- Eighteen marine and allied areas (inland waterway, short sea, ro-ro,
  intermodal, ship agency, bunkering, salvage, offshore supply,
  towage, pilotage, empty repositioning, pallet pooling, dangerous
  goods, customs transit, free trade zone, ballast water, crew change
  and defence freight): 736 record types across 92 areas, 349
  reports, 82 checks and 98 calculators.
- Position services and network analytics for every marine and allied
  area, wired into the CLI with one shared analytics registry so
  parser choices and dispatch cannot drift.
- Report and check spec tables compacted to entry strings parsed with
  typed refusals; lane and marine aggregations join in SQL through
  bound aggregate primitives instead of whole-table Python scans.
- Invoice overpayment refused before writing; reference-field indexes
  for joins and group totals; search hits bounded in SQL.

## 0.3.0 - 2023-03-28

- Thirty-six trade-lane areas (breakbulk, feeder, cross-trade, bonded,
  tariff and origin, plant/animal health, pharma GDP, automotive,
  tank, steel, timber, produce, exhibition, humanitarian, energy,
  mining, construction, parcels, household goods, fine art,
  valuables, dry/gas/chemical/agri bulk, waste, paper, textiles,
  electronics, wine, luxury, coffee/cocoa, machinery and recycling
  metals): 592 record types across 74 areas, 277 reports, 54 checks
  and 63 calculators.
- Report and check boilerplate collapsed into spec tables; area
  modules renamed by domain; catalogue registry stamps entity area
  from the declaring module.
- Lane position services and lane analytics (pharma, tank, vehicle,
  bonded, feeder, exhibition) wired into the CLI and guide.
- Sentry error tracking initialised from the configured DSN;
  unexpected CLI failures report as typed `internal_error`.

## 0.2.0 - 2022-07-02

- Eighteen modal and practice areas: cold chain, air, rail and road
  freight, port operations, container leasing, freight audit,
  overseas agents, export controls, packaging, fumigation, cargo
  survey, demurrage, equipment control, electronic bills of lading,
  customer onboarding, credit control and treasury/FX (304 record
  types across 38 areas, 133 reports, 46 checks, 47 calculators).
- SQL aggregate primitives (group/field totals, projections, ref
  sets, due-row selection); reports, analytics, checks and sweeps no
  longer aggregate whole tables in Python.
- Portal exports require the `portal.export` seat; registry imports
  moved to module tops with a guard test.

## 0.1.0 - 2021-08-14

- Initial freight-forwarding operations CLI: 160 declared record
  types across parties, bookings, shipments, carriers, customs,
  documents, tracking, charges, compliance, operations, staffing
  and portal areas.
- Cross-record services, reports, reconciliation checks, diary,
  freight calculators, import/export with quarantine, scoped portal
  exports, authorised backup/restore, health and Prometheus metrics.
