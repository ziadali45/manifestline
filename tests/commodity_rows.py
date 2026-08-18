"""Shared consignment rows for the commodity area outcome tests.

One home for the worked example row of each commodity consignment;
the import, dispatch and diary/search/export suites all drive the
same row so the three surfaces stay comparable.
"""

from __future__ import annotations

from typing import Any

FIBRES_ROWS: dict[str, dict[str, Any]] = {
    "tea_consignment": {
        "reference": "TEA-704",
        "leaf_kind": "assam",
        "pack_kind": "chest",
        "chest_count": 640,
        "freight_cents": 918000,
        "ship_on": "2029-04-18",
    },
    "sesame_consignment": {
        "reference": "SES-714",
        "seed_kind": "hulled",
        "grade_kind": "bakery_grade",
        "bag_count": 880,
        "freight_cents": 764000,
        "ship_on": "2029-05-20",
    },
    "flax_consignment": {
        "reference": "FLX-724",
        "retting_kind": "dew_retted",
        "output_kind": "linen_yarn",
        "bale_count": 520,
        "freight_cents": 832000,
        "ship_on": "2029-08-21",
    },
    "hemp_consignment": {
        "reference": "HMP-734",
        "cultivar_kind": "futura_75",
        "output_kind": "insulation_batt",
        "bale_count": 460,
        "freight_cents": 796000,
        "ship_on": "2029-09-24",
    },
    "sisal_consignment": {
        "reference": "SIS-744",
        "grade_kind": "ug",
        "output_kind": "baler_twine",
        "bale_count": 610,
        "freight_cents": 884000,
        "ship_on": "2029-10-26",
    },
    "coir_consignment": {
        "reference": "COI-754",
        "coir_kind": "brown",
        "output_kind": "growing_medium",
        "bale_count": 540,
        "freight_cents": 812000,
        "ship_on": "2029-11-27",
    },
    "ramie_consignment": {
        "reference": "RAM-764",
        "cultivar_kind": "zhongzhu",
        "output_kind": "spinning_fibre",
        "bale_count": 380,
        "freight_cents": 698000,
        "ship_on": "2029-12-28",
    },
}

GRAINS_ROWS: dict[str, dict[str, Any]] = {
    "quinoa_consignment": {
        "reference": "QNO-731",
        "seed_kind": "tricolor",
        "pack_kind": "retail_pouch",
        "bag_count": 2400,
        "freight_cents": 1845000,
        "ship_on": "2030-04-18",
    },
    "lentil_consignment": {
        "reference": "LEN-742",
        "lentil_kind": "green",
        "pack_kind": "bulk_bag",
        "bag_count": 3600,
        "freight_cents": 1498000,
        "ship_on": "2030-05-22",
    },
    "chickpea_consignment": {
        "reference": "CHK-753",
        "chickpea_kind": "kabuli",
        "pack_kind": "retail_pouch",
        "bag_count": 2800,
        "freight_cents": 1326000,
        "ship_on": "2030-06-14",
    },
    "soybean_consignment": {
        "reference": "SOY-764",
        "soybean_kind": "high_protein",
        "format_kind": "container_bag",
        "bag_count": 5200,
        "freight_cents": 2174000,
        "ship_on": "2030-07-09",
    },
    "maize_export_shipment": {
        "reference": "MAI-775",
        "maize_kind": "yellow",
        "grade_class": "grade_two",
        "wagon_count": 420,
        "freight_cents": 2860000,
        "ship_on": "2030-08-21",
    },
    "sorghum_consignment": {
        "reference": "SOR-786",
        "sorghum_kind": "white",
        "pack_kind": "bulk_bag",
        "bag_count": 3000,
        "freight_cents": 1142000,
        "ship_on": "2030-09-17",
    },
    "millet_consignment": {
        "reference": "MIL-797",
        "millet_kind": "pearl",
        "pack_kind": "flour_bag",
        "bag_count": 2200,
        "freight_cents": 986000,
        "ship_on": "2030-10-15",
    },
}

METALS_ROWS: dict[str, dict[str, Any]] = {
    "zinc_concentrate_consignment": {
        "reference": "ZNC-704",
        "concentrate_kind": "sphalerite",
        "destination_kind": "smelter",
        "bag_count": 1440,
        "freight_cents": 1845000,
        "ship_on": "2029-09-19",
    },
    "lead_concentrate_consignment": {
        "reference": "PBC-704",
        "concentrate_kind": "silver_bearing",
        "destination_kind": "primary_smelter",
        "bag_count": 1080,
        "freight_cents": 1598000,
        "ship_on": "2029-10-17",
    },
    "tin_concentrate_consignment": {
        "reference": "SNC-704",
        "concentrate_kind": "cassiterite",
        "destination_kind": "smelter",
        "drum_count": 720,
        "freight_cents": 1246000,
        "ship_on": "2029-08-21",
    },
    "cobalt_consignment": {
        "reference": "COB-704",
        "product_kind": "cobalt_hydroxide",
        "destination_kind": "battery_precursor_plant",
        "drum_count": 640,
        "freight_cents": 2134000,
        "ship_on": "2029-11-19",
    },
    "tungsten_consignment": {
        "reference": "WOL-704",
        "concentrate_kind": "scheelite",
        "destination_kind": "apt_plant",
        "drum_count": 480,
        "freight_cents": 1728000,
        "ship_on": "2029-09-24",
    },
    "molybdenum_consignment": {
        "reference": "MOL-704",
        "product_kind": "molybdenite_concentrate",
        "destination_kind": "roaster",
        "drum_count": 560,
        "freight_cents": 1492000,
        "ship_on": "2029-10-22",
    },
    "vanadium_consignment": {
        "reference": "VAN-704",
        "product_kind": "ferrovanadium",
        "destination_kind": "steel_mill",
        "drum_count": 600,
        "freight_cents": 1364000,
        "ship_on": "2029-11-24",
    },
}

MINERALS_ROWS: dict[str, dict[str, Any]] = {
    "slate_consignment": {
        "reference": "SLT-704",
        "slate_kind": "roofing",
        "finish_kind": "natural_cleft",
        "crate_count": 640,
        "freight_cents": 9840000,
        "ship_on": "2029-09-19",
    },
    "limestone_consignment": {
        "reference": "LIM-812",
        "limestone_kind": "high_calcium",
        "product_kind": "cement_feed",
        "wagon_count": 240,
        "freight_cents": 12750000,
        "ship_on": "2029-10-02",
    },
    "silica_sand_consignment": {
        "reference": "SIL-633",
        "sand_kind": "glass",
        "grade_kind": "fine",
        "bulk_bag_count": 880,
        "freight_cents": 8640000,
        "ship_on": "2029-08-27",
    },
    "feldspar_consignment": {
        "reference": "FEL-518",
        "feldspar_kind": "potash",
        "product_kind": "ceramic_glaze",
        "bulk_bag_count": 560,
        "freight_cents": 7920000,
        "ship_on": "2029-11-08",
    },
    "kaolin_consignment": {
        "reference": "KAO-441",
        "kaolin_kind": "china_clay",
        "product_kind": "paper_coating",
        "pallet_count": 720,
        "freight_cents": 9180000,
        "ship_on": "2029-07-23",
    },
    "bentonite_consignment": {
        "reference": "BEN-927",
        "bentonite_kind": "sodium",
        "product_kind": "drilling_mud",
        "bulk_bag_count": 960,
        "freight_cents": 10320000,
        "ship_on": "2029-12-03",
    },
    "perlite_consignment": {
        "reference": "PER-356",
        "perlite_kind": "expanded_coarse",
        "product_kind": "growing_medium",
        "bulk_bag_count": 480,
        "freight_cents": 6840000,
        "ship_on": "2029-06-17",
    },
}


FRUIT_ROWS: dict[str, dict[str, Any]] = {
    "banana_consignment": {
        "reference": "BAN-814",
        "cultivar_kind": "cavendish",
        "pack_kind": "carton",
        "carton_count": 2640,
        "freight_cents": 1386000,
        "ship_on": "2030-03-14",
    },
    "citrus_consignment": {
        "reference": "CIT-825",
        "variety_kind": "navel_orange",
        "pack_kind": "carton",
        "carton_count": 1980,
        "freight_cents": 1122000,
        "ship_on": "2030-04-16",
    },
    "avocado_consignment": {
        "reference": "AVO-836",
        "variety_kind": "hass",
        "pack_kind": "tray_pack",
        "tray_count": 1760,
        "freight_cents": 1584000,
        "ship_on": "2030-05-18",
    },
    "mango_consignment": {
        "reference": "MGO-847",
        "variety_kind": "alphonso",
        "pack_kind": "carton",
        "carton_count": 1540,
        "freight_cents": 1298000,
        "ship_on": "2030-06-20",
    },
    "pineapple_consignment": {
        "reference": "PIN-858",
        "variety_kind": "md2",
        "pack_kind": "carton",
        "carton_count": 2200,
        "freight_cents": 1034000,
        "ship_on": "2030-07-22",
    },
    "grape_consignment": {
        "reference": "GRP-869",
        "variety_kind": "thompson",
        "pack_kind": "carton",
        "carton_count": 1870,
        "freight_cents": 1474000,
        "ship_on": "2030-08-24",
    },
    "berry_consignment": {
        "reference": "BER-870",
        "berry_kind": "strawberry",
        "pack_kind": "clamshell",
        "punnet_count": 3520,
        "freight_cents": 968000,
        "ship_on": "2030-09-26",
    },
}
