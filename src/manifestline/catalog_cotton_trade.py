"""Catalogue declarations: cotton_trade."""

from manifestline.declarations import declare

COTTON_CONTRACT = declare(
    "cotton_contract",
    "agreed,allocated,shipped,delivered,cancelled",
    "reference:text:r staple_class:enum:short|medium|long|extra_long:r "
    "origin_region:enum:west_africa|central_asia|south_asia|americas|australia:r "
    "bale_count:count freight_cents:cents ship_on:date",
    transitions="agreed>allocated agreed>cancelled allocated>shipped shipped>delivered",
)
COTTON_BALE_LOT = declare(
    "cotton_bale_lot",
    "assembled,classed,compressed,shipped,rejected",
    "cotton_contract:ref:cotton_contract:r code:text:r "
    "grade:enum:middling|strict_middling|low_middling|good_ordinary:r gin_name:text:r "
    "bale_count:count lot_weight_grams:grams moisture_bp:bp lot_cents:cents baled_on:date",
    transitions="assembled>classed assembled>rejected classed>compressed compressed>shipped",
)
COTTON_FIBRE_TEST = declare(
    "cotton_fibre_test",
    "sampled,analysed,certified,failed",
    "cotton_contract:ref:cotton_contract:r code:text:r "
    "instrument:enum:hvi|afis|manual_classing:r strength_bp:bp sample_count:count "
    "test_cents:cents tested_on:date",
    transitions="sampled>analysed analysed>certified analysed>failed",
)
COTTON_GIN_RUN = declare(
    "cotton_gin_run",
    "scheduled,ginning,baled,completed,aborted",
    "cotton_contract:ref:cotton_contract:r code:text:r gin_stand_count:count "
    "seed_cotton_grams:grams lint_turnout_bp:bp ginning_cents:cents run_on:date",
    transitions="scheduled>ginning ginning>baled baled>completed ginning>aborted",
)
COTTON_WAREHOUSE_RECEIPT = declare(
    "cotton_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "cotton_contract:ref:cotton_contract:r code:text:r warehouse_name:text:r bale_count:count "
    "receipt_weight_grams:grams fire_watch:bool storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
COTTON_EXPORT_LICENCE = declare(
    "cotton_export_licence",
    "applied,reviewed,issued,expired,refused",
    "cotton_contract:ref:cotton_contract:r code:text:r destination_country:text:r "
    "quota_grams:grams duty_bp:bp licence_cents:cents issued_on:date",
    transitions="applied>reviewed reviewed>issued reviewed>refused issued>expired",
)
COTTON_PHYTOSANITARY_CERTIFICATE = declare(
    "cotton_phytosanitary_certificate",
    "inspected,treated,certified,rejected",
    "cotton_contract:ref:cotton_contract:r code:text:r pest_risk:enum:low|medium|high:r "
    "bale_count:count fumigant_grams:grams certificate_cents:cents inspected_on:date",
    transitions="inspected>treated treated>certified inspected>rejected treated>rejected",
)
COTTON_PRICE_FIXATION = declare(
    "cotton_price_fixation",
    "offered,fixed,hedged,settled,cancelled",
    "cotton_contract:ref:cotton_contract:r code:text:r exchange:enum:ice|mcx|zce|none:r "
    "basis_cents:cents contract_count:count fixation_cents:cents fixed_on:date",
    transitions="offered>fixed offered>cancelled fixed>hedged hedged>settled",
)
ENTITIES = (
    COTTON_CONTRACT,
    COTTON_BALE_LOT,
    COTTON_FIBRE_TEST,
    COTTON_GIN_RUN,
    COTTON_WAREHOUSE_RECEIPT,
    COTTON_EXPORT_LICENCE,
    COTTON_PHYTOSANITARY_CERTIFICATE,
    COTTON_PRICE_FIXATION,
)
