"""Catalogue declarations: film_production."""

from manifestline.declarations import declare

FILM_SHIPMENT = declare(
    "film_shipment",
    "booked,packed,in_transit,on_location,returned,cancelled",
    "reference:text:r department:enum:camera|lighting|grip|sound|wardrobe|props:r "
    "case_count:count freight_cents:cents call_on:date",
    transitions="booked>packed booked>cancelled packed>in_transit in_transit>on_location "
    "on_location>returned",
)
FILM_CAMERA_PACKAGE = declare(
    "film_camera_package",
    "reserved,checked_out,on_set,returned,serviced",
    "film_shipment:ref:film_shipment:r code:text:r camera_body:text:r "
    "format:enum:digital|film_35mm|film_16mm|imax:r lens_count:count rental_cents:cents "
    "checkout_on:date",
    transitions="reserved>checked_out checked_out>on_set on_set>returned returned>serviced",
)
FILM_LOCATION_PERMIT = declare(
    "film_location_permit",
    "applied,reviewed,approved,active,expired",
    "film_shipment:ref:film_shipment:r code:text:r location_name:text:r jurisdiction:text:r "
    "crew_count:count permit_cents:cents valid_from:date",
    transitions="applied>reviewed reviewed>approved approved>active active>expired",
)
FILM_COSTUME_RAIL = declare(
    "film_costume_rail",
    "prepared,fitted,transported,returned,cleaned",
    "film_shipment:ref:film_shipment:r code:text:r "
    "period:enum:contemporary|period|fantasy|uniform:r garment_count:count rail_length_mm:mm "
    "laundry_cents:cents fitted_on:date",
    transitions="prepared>fitted fitted>transported transported>returned returned>cleaned",
)
FILM_GENERATOR_HIRE = declare(
    "film_generator_hire",
    "quoted,booked,delivered,running,collected",
    "film_shipment:ref:film_shipment:r code:text:r output_kw:count cable_length_mm:mm "
    "hire_cents:cents delivered_on:date",
    transitions="quoted>booked booked>delivered delivered>running running>collected",
)
FILM_STUNT_RIGGING = declare(
    "film_stunt_rigging",
    "designed,rigged,rehearsed,performed,struck",
    "film_shipment:ref:film_shipment:r code:text:r rig_type:enum:wire|descender|vehicle|pyro:r "
    "performer_count:count rigging_cents:cents rehearsal_on:date",
    transitions="designed>rigged rigged>rehearsed rehearsed>performed performed>struck",
)
FILM_DAILIES_TRANSFER = declare(
    "film_dailies_transfer",
    "recorded,ingested,verified,archived,failed",
    "film_shipment:ref:film_shipment:r code:text:r codec:enum:prores|raw|h264|dnx:r "
    "card_count:count transfer_minutes:count transfer_cents:cents recorded_on:date",
    transitions="recorded>ingested ingested>verified verified>archived ingested>failed "
    "failed>ingested",
)
FILM_SET_CATERING_RUN = declare(
    "film_set_catering_run",
    "planned,prepared,delivered,served,cleared",
    "film_shipment:ref:film_shipment:r code:text:r "
    "meal_type:enum:breakfast|lunch|dinner|night_shoot:r meal_count:count dietary_count:count "
    "catering_cents:cents service_on:date",
    transitions="planned>prepared prepared>delivered delivered>served served>cleared",
)

ENTITIES = (
    FILM_SHIPMENT,
    FILM_CAMERA_PACKAGE,
    FILM_LOCATION_PERMIT,
    FILM_COSTUME_RAIL,
    FILM_GENERATOR_HIRE,
    FILM_STUNT_RIGGING,
    FILM_DAILIES_TRANSFER,
    FILM_SET_CATERING_RUN,
)
