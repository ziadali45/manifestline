"""Catalogue declarations: sustainability."""

from manifestline.declarations import declare

EMISSION_RECORD = declare(
    "emission_record",
    "recorded,verified,corrected",
    "shipment:ref:shipment:r co2_grams:grams:r "
    "method:enum:default|carrier|measured:r recorded_on:date",
)
CARBON_REPORT = declare(
    "carbon_report",
    "draft,published,superseded",
    "period_label:text:r total_co2_grams:grams published_on:date",
)
FUEL_RECORD = declare(
    "fuel_record",
    "recorded,verified,corrected",
    "carrier:ref:carrier:r fuel_type:enum:vlsfo|mgo|lng|biofuel|jet:r "
    "quantity_grams:grams:r recorded_on:date",
)
OFFSET_PURCHASE = declare(
    "offset_purchase",
    "ordered,retired,cancelled",
    "reference:text:r co2_grams:grams:r cost_cents:cents purchased_on:date registry:text",
)
EFFICIENCY_MEASURE = declare(
    "efficiency_measure",
    "proposed,adopted,measured,retired",
    "title:text:r saving_bp:bp owner:text adopted_on:date",
)
GREEN_CORRIDOR = declare(
    "green_corridor",
    "proposed,active,closed",
    "code:text:r origin:text:r destination:text:r",
)
SUSTAINABILITY_CERTIFICATE = declare(
    "sustainability_certificate",
    "applied,granted,expired,refused",
    "reference:text:r scheme:text:r issued_on:date expires_on:date",
)
MODAL_SHIFT = declare(
    "modal_shift",
    "proposed,approved,implemented,rejected",
    "shipment:ref:shipment from_mode:enum:sea|air|road|rail:r "
    "to_mode:enum:sea|air|road|rail:r saving_bp:bp",
)

ENTITIES = (
    EMISSION_RECORD,
    CARBON_REPORT,
    FUEL_RECORD,
    OFFSET_PURCHASE,
    EFFICIENCY_MEASURE,
    GREEN_CORRIDOR,
    SUSTAINABILITY_CERTIFICATE,
    MODAL_SHIFT,
)
