"""Catalogue declarations: fumigation."""

from manifestline.declarations import declare

TREATMENT_PROVIDER = declare(
    "fumigation",
    "treatment_provider",
    "applied,accredited,suspended,withdrawn",
    "code:text:r provider_name:text:r country:text:r accreditation_no:text "
    "licence_expires_on:date crew_count:count day_rate_cents:cents",
    transitions=(
        ("applied", "accredited"),
        ("applied", "withdrawn"),
        ("accredited", "suspended"),
        ("suspended", "accredited"),
        ("accredited", "withdrawn"),
    ),
)
FUMIGATION_ORDER = declare(
    "fumigation",
    "fumigation_order",
    "booked,scheduled,in_treatment,completed,cancelled",
    "reference:text:r shipment:ref:shipment container:ref:container "
    "treatment_provider:ref:treatment_provider commodity:text:r "
    "fumigant:enum:methyl_bromide|phosphine|sulfuryl_fluoride|heat:r "
    "dose_grams:grams quoted_cents:cents:r treatment_on:date",
    transitions=(
        ("booked", "scheduled"),
        ("booked", "cancelled"),
        ("scheduled", "in_treatment"),
        ("scheduled", "cancelled"),
        ("in_treatment", "completed"),
    ),
)
TREATMENT_CERTIFICATE = declare(
    "fumigation",
    "treatment_certificate",
    "draft,issued,amended,revoked",
    "number:text:r fumigation_order:ref:fumigation_order:r issued_on:date:r "
    "standard:enum:ispm15|importing_country|carrier:r exposure_hours:count "
    "fee_cents:cents",
    transitions=(
        ("draft", "issued"),
        ("issued", "amended"),
        ("issued", "revoked"),
        ("amended", "revoked"),
    ),
)
GAS_READING = declare(
    "fumigation",
    "gas_reading",
    "recorded,within_range,alarm,cleared",
    "reference:text:r fumigation_order:ref:fumigation_order:r "
    "reading_ppm:count:r taken_on:date:r location:text:r probe_count:count",
    transitions=(
        ("recorded", "within_range"),
        ("recorded", "alarm"),
        ("within_range", "cleared"),
        ("alarm", "cleared"),
    ),
)
VENTILATION_RECORD = declare(
    "fumigation",
    "ventilation_record",
    "started,ventilating,cleared,extended",
    "reference:text:r fumigation_order:ref:fumigation_order:r "
    "started_on:date:r clearance_ppm:count:r fans_count:count "
    "duration_hours:count",
    transitions=(
        ("started", "ventilating"),
        ("ventilating", "cleared"),
        ("ventilating", "extended"),
        ("extended", "ventilating"),
    ),
)
PHYTOSANITARY_CERT = declare(
    "fumigation",
    "phytosanitary_cert",
    "applied,inspected,issued,rejected,expired",
    "number:text:r shipment:ref:shipment commodity:text:r "
    "origin_country:text:r inspected_on:date fee_cents:cents:r pest_free:bool",
    transitions=(
        ("applied", "inspected"),
        ("inspected", "issued"),
        ("inspected", "rejected"),
        ("issued", "expired"),
    ),
)
REINSPECTION = declare(
    "fumigation",
    "reinspection",
    "requested,scheduled,passed,failed",
    "reference:text:r fumigation_order:ref:fumigation_order:r "
    "reason:enum:live_pests|certificate_query|damage|random:r "
    "requested_on:date live_pests_count:count fee_cents:cents",
    transitions=(
        ("requested", "scheduled"),
        ("scheduled", "passed"),
        ("scheduled", "failed"),
        ("failed", "requested"),
    ),
)
FUMIGATION_INVOICE = declare(
    "fumigation",
    "fumigation_invoice",
    "draft,issued,paid,disputed,voided",
    "number:text:r fumigation_order:ref:fumigation_order:r "
    "invoice:ref:invoice amount_cents:cents:r due_on:date "
    "gas_cost_cents:cents labour_cents:cents",
    transitions=(
        ("draft", "issued"),
        ("draft", "voided"),
        ("issued", "paid"),
        ("issued", "disputed"),
        ("disputed", "paid"),
        ("disputed", "voided"),
    ),
)

ENTITIES = (
    TREATMENT_PROVIDER,
    FUMIGATION_ORDER,
    TREATMENT_CERTIFICATE,
    GAS_READING,
    VENTILATION_RECORD,
    PHYTOSANITARY_CERT,
    REINSPECTION,
    FUMIGATION_INVOICE,
)
