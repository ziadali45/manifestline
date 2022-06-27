"""Catalogue declarations: packaging."""

from manifestline.declarations import declare

PACKING_SPEC = declare(
    "packaging",
    "packing_spec",
    "draft,approved,in_use,superseded",
    "code:text:r product:text:r "
    "material:enum:timber|plywood|cardboard|steel|plastic:r "
    "max_gross_grams:grams:r length_mm:mm width_mm:mm height_mm:mm "
    "unit_cost_cents:cents",
    transitions=(
        ("draft", "approved"),
        ("approved", "in_use"),
        ("approved", "superseded"),
        ("in_use", "superseded"),
    ),
)
CRATING_ORDER = declare(
    "packaging",
    "crating_order",
    "requested,quoted,in_production,completed,cancelled",
    "reference:text:r shipment:ref:shipment packing_spec:ref:packing_spec "
    "crate_count:count:r timber_mm:mm quoted_cents:cents:r needed_on:date "
    "crate_style:enum:closed|open|palletised|skid:r",
    transitions=(
        ("requested", "quoted"),
        ("requested", "cancelled"),
        ("quoted", "in_production"),
        ("quoted", "cancelled"),
        ("in_production", "completed"),
    ),
)
TIMBER_TREATMENT = declare(
    "packaging",
    "timber_treatment",
    "booked,treated,certified,failed",
    "reference:text:r crating_order:ref:crating_order:r "
    "method:enum:heat|methyl_bromide|kiln_dried:r treated_on:date "
    "core_temp_c:count stamp_code:text pieces_count:count cost_cents:cents",
    transitions=(
        ("booked", "treated"),
        ("treated", "certified"),
        ("treated", "failed"),
        ("failed", "booked"),
    ),
)
PACKING_PHOTO = declare(
    "packaging",
    "packing_photo",
    "captured,reviewed,accepted,rejected",
    "reference:text:r crating_order:ref:crating_order:r "
    "stage:enum:before|during|sealed|labelled:r file_name:text:r "
    "captured_on:date size_bytes:count",
    transitions=(
        ("captured", "reviewed"),
        ("reviewed", "accepted"),
        ("reviewed", "rejected"),
    ),
)
CARTON_LABEL = declare(
    "packaging",
    "carton_label",
    "designed,printed,applied,voided",
    "code:text:r packing_spec:ref:packing_spec:r "
    "label_kind:enum:handling|hazard|address|barcode:r copies:count:r "
    "printed_on:date print_cost_cents:cents",
    transitions=(
        ("designed", "printed"),
        ("designed", "voided"),
        ("printed", "applied"),
        ("printed", "voided"),
    ),
)
PALLET_BUILD = declare(
    "packaging",
    "pallet_build",
    "planned,building,built,dispatched,rejected",
    "reference:text:r shipment:ref:shipment "
    "pallet_type:enum:eur|gma|plastic|presswood:r carton_count:count:r "
    "gross_grams:grams height_mm:mm wrap_layers:count",
    transitions=(
        ("planned", "building"),
        ("building", "built"),
        ("building", "rejected"),
        ("built", "dispatched"),
    ),
)
PACKAGING_MATERIAL = declare(
    "packaging",
    "packaging_material",
    "in_stock,low_stock,reordered,discontinued",
    "code:text:r material_name:text:r unit:enum:sheet|roll|kg|piece:r "
    "stock_count:count:r reorder_level:count unit_cost_cents:cents:r",
    transitions=(
        ("in_stock", "low_stock"),
        ("in_stock", "discontinued"),
        ("low_stock", "reordered"),
        ("low_stock", "discontinued"),
        ("reordered", "in_stock"),
    ),
)
PACK_INSPECTION = declare(
    "packaging",
    "pack_inspection",
    "scheduled,inspected,passed,failed,rework",
    "reference:text:r crating_order:ref:crating_order:r inspected_on:date:r "
    "inspector:text:r defects_count:count drop_test_mm:mm result_note:text",
    transitions=(
        ("scheduled", "inspected"),
        ("inspected", "passed"),
        ("inspected", "failed"),
        ("failed", "rework"),
        ("rework", "inspected"),
    ),
)

ENTITIES = (
    PACKING_SPEC,
    CRATING_ORDER,
    TIMBER_TREATMENT,
    PACKING_PHOTO,
    CARTON_LABEL,
    PALLET_BUILD,
    PACKAGING_MATERIAL,
    PACK_INSPECTION,
)
