# Changelog

## Unreleased

## 0.3.0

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

## 0.2.0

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

## 0.1.0

- Initial freight-forwarding operations CLI: 160 declared record
  types across parties, bookings, shipments, carriers, customs,
  documents, tracking, charges, compliance, operations, staffing
  and portal areas.
- Cross-record services, reports, reconciliation checks, diary,
  freight calculators, import/export with quarantine, scoped portal
  exports, authorised backup/restore, health and Prometheus metrics.
