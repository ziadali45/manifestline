"""Catalogue declarations: natural_rubber_logistics."""

from manifestline.declarations import declare

NATURAL_RUBBER_CONSIGNMENT = declare(
    "natural_rubber_consignment",
    "contracted,baled,shipped,delivered,cancelled",
    "reference:text:r rubber_grade:enum:tsr10|tsr20|rss3|latex_concentrate|crepe:r "
    "pack_form:enum:bale|pallet_box|drum|tank:r bale_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>baled contracted>cancelled baled>shipped shipped>delivered",
)
NATURAL_RUBBER_BALE_LOT = declare(
    "natural_rubber_bale_lot",
    "pressed,wrapped,palletised,shipped,rejected",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "wrap_kind:enum:polythene|rubber_sheet|bare:r bale_count:count lot_weight_grams:grams "
    "lot_cents:cents packed_on:date",
    transitions="pressed>wrapped pressed>rejected wrapped>palletised palletised>shipped "
    "palletised>rejected",
)
NATURAL_RUBBER_DIRT_CONTENT_TEST = declare(
    "natural_rubber_dirt_content_test",
    "sampled,tested,passed,failed,retested",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "dirt_content_bp:bp volatile_matter_bp:bp sample_count:count test_cents:cents "
    "tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
NATURAL_RUBBER_LATEX_TANK_LOADING = declare(
    "natural_rubber_latex_tank_loading",
    "inspected,loading,loaded,sealed,rejected",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "dry_rubber_content_bp:bp loaded_grams:grams ammonia_preserved:bool loading_cents:cents "
    "loaded_on:date",
    transitions="inspected>loading inspected>rejected loading>loaded loaded>sealed "
    "loading>rejected",
)
NATURAL_RUBBER_SMOKEHOUSE_RUN = declare(
    "natural_rubber_smokehouse_run",
    "queued,smoking,dried,graded,failed",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "smokehouse_name:text:r sheet_count:count run_hours:count smoking_cents:cents "
    "run_on:date",
    transitions="queued>smoking smoking>dried dried>graded smoking>failed failed>queued",
)
NATURAL_RUBBER_WAREHOUSE_RECEIPT = declare(
    "natural_rubber_warehouse_receipt",
    "expected,received,stored,released,mould_damaged",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "warehouse_name:text:r pallet_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>mould_damaged "
    "mould_damaged>stored",
)
NATURAL_RUBBER_DEFORESTATION_DECLARATION = declare(
    "natural_rubber_deforestation_declaration",
    "drafted,mapped,verified,rejected",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "plot_count:count geolocated_share_bp:bp declaration_cents:cents verified_on:date",
    transitions="drafted>mapped mapped>verified mapped>rejected",
)
NATURAL_RUBBER_PRICE_FIXATION = declare(
    "natural_rubber_price_fixation",
    "offered,fixed,confirmed,expired",
    "natural_rubber_consignment:ref:natural_rubber_consignment:r code:text:r "
    "exchange:enum:sicom|ose|shfe:r contract_count:count fixation_cents:cents fixed_on:date",
    transitions="offered>fixed offered>expired fixed>confirmed",
)
ENTITIES = (
    NATURAL_RUBBER_CONSIGNMENT,
    NATURAL_RUBBER_BALE_LOT,
    NATURAL_RUBBER_DIRT_CONTENT_TEST,
    NATURAL_RUBBER_LATEX_TANK_LOADING,
    NATURAL_RUBBER_SMOKEHOUSE_RUN,
    NATURAL_RUBBER_WAREHOUSE_RECEIPT,
    NATURAL_RUBBER_DEFORESTATION_DECLARATION,
    NATURAL_RUBBER_PRICE_FIXATION,
)
