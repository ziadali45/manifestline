"""Catalogue declarations: tracking."""

from manifestline.declarations import declare

MILESTONE = declare(
    "milestone",
    "expected,reached,missed,waived",
    "shipment:ref:shipment:r "
    "kind:enum:booked|loaded|departed|transhipped|arrived|customs_cleared|delivered:r "
    "expected_on:date reached_on:date",
    transitions=(("expected", "reached"), ("expected", "missed"), ("expected", "waived")),
)
TRACKING_EVENT = declare(
    "tracking_event",
    "recorded,verified,corrected",
    "shipment:ref:shipment:r location:text:r event_on:date:r description:text",
)
EXCEPTION_CASE = declare(
    "exception_case",
    "open,investigating,resolved,closed",
    "shipment:ref:shipment:r "
    "kind:enum:delay|damage|shortage|documentation|customs_hold:r opened_on:date "
    "owner:text cost_cents:cents",
    transitions="open>investigating open>resolved open>closed investigating>resolved "
    "investigating>closed",
)
ARRIVAL_NOTICE = declare(
    "arrival_notice",
    "draft,sent,acknowledged",
    "shipment:ref:shipment:r consignee:ref:consignee sent_on:date eta:date",
)
DELIVERY_APPOINTMENT = declare(
    "delivery_appointment",
    "booked,confirmed,completed,missed",
    "shipment:ref:shipment:r appointment_on:date:r location:text contact:text",
)
PROOF_OF_DELIVERY = declare(
    "proof_of_delivery",
    "pending,received,disputed",
    "shipment:ref:shipment:r received_on:date signed_by:text pieces:count",
)
DELAY_NOTICE = declare(
    "delay_notice",
    "draft,sent,acknowledged",
    "shipment:ref:shipment:r reason:text:r revised_eta:date sent_on:date",
)
STATUS_SUBSCRIPTION = declare(
    "status_subscription",
    "active,paused,closed",
    "shipment:ref:shipment:r subscriber_email:text:r channel:enum:email|webhook|portal:r",
)

ENTITIES = (
    MILESTONE,
    TRACKING_EVENT,
    EXCEPTION_CASE,
    ARRIVAL_NOTICE,
    DELIVERY_APPOINTMENT,
    PROOF_OF_DELIVERY,
    DELAY_NOTICE,
    STATUS_SUBSCRIPTION,
)
