"""Catalogue declarations: electronic_bl."""

from manifestline.declarations import declare

EBL_RECORD = declare(
    "electronic_bl",
    "ebl_record",
    "draft,issued,transferred,surrendered,void",
    "number:text:r shipment:ref:shipment shipper:ref:shipper "
    "consignee:ref:consignee platform_code:text:r issue_place:text:r "
    "issued_on:date freight_cents:cents originals_count:count",
    transitions=(
        ("draft", "issued"),
        ("draft", "void"),
        ("issued", "transferred"),
        ("issued", "surrendered"),
        ("issued", "void"),
        ("transferred", "surrendered"),
        ("transferred", "void"),
    ),
)
EBL_TRANSFER = declare(
    "electronic_bl",
    "ebl_transfer",
    "initiated,endorsed,accepted,rejected,completed",
    "reference:text:r ebl_record:ref:ebl_record:r from_holder:text:r "
    "to_holder:text:r transfer_kind:enum:to_order|named_party|bank_pledge:r "
    "initiated_on:date fee_cents:cents",
    transitions=(
        ("initiated", "endorsed"),
        ("initiated", "rejected"),
        ("endorsed", "accepted"),
        ("endorsed", "rejected"),
        ("accepted", "completed"),
    ),
)
EBL_SURRENDER = declare(
    "electronic_bl",
    "ebl_surrender",
    "requested,verified,surrendered,rejected",
    "reference:text:r ebl_record:ref:ebl_record:r surrender_place:text:r "
    "delivery_agent:text:r requested_on:date surrender_fee_cents:cents "
    "telex_release:bool",
    transitions=(
        ("requested", "verified"),
        ("requested", "rejected"),
        ("verified", "surrendered"),
        ("verified", "rejected"),
    ),
)
PLATFORM_ENROLMENT = declare(
    "electronic_bl",
    "platform_enrolment",
    "applied,identity_checked,active,suspended,closed",
    "code:text:r platform_code:text:r party_name:text:r "
    "party_kind:enum:shipper|consignee|bank|forwarder|carrier:r "
    "enrolled_on:date annual_fee_cents:cents seats_count:count",
    transitions=(
        ("applied", "identity_checked"),
        ("applied", "closed"),
        ("identity_checked", "active"),
        ("identity_checked", "closed"),
        ("active", "suspended"),
        ("active", "closed"),
        ("suspended", "active"),
        ("suspended", "closed"),
    ),
)
DIGITAL_SIGNATURE = declare(
    "electronic_bl",
    "digital_signature",
    "pending,signed,verified,revoked,expired",
    "reference:text:r ebl_record:ref:ebl_record signer_name:text:r "
    "signer_role:enum:carrier_agent|shipper|bank_officer|forwarder:r "
    "certificate_ref:text:r signed_on:date signature_count:count",
    transitions=(
        ("pending", "signed"),
        ("pending", "expired"),
        ("signed", "verified"),
        ("signed", "revoked"),
        ("verified", "revoked"),
        ("verified", "expired"),
    ),
)
EBL_AMENDMENT = declare(
    "electronic_bl",
    "ebl_amendment",
    "requested,approved,rejected,applied",
    "reference:text:r ebl_record:ref:ebl_record:r field_name:text:r "
    "old_value:text new_value:text:r reason:text amendment_fee_cents:cents "
    "requested_on:date",
    transitions=(
        ("requested", "approved"),
        ("requested", "rejected"),
        ("approved", "applied"),
    ),
)
TITLE_HOLDER = declare(
    "electronic_bl",
    "title_holder",
    "current,pledged,transferred,extinguished",
    "code:text:r ebl_record:ref:ebl_record holder_name:text:r "
    "holder_kind:enum:shipper|consignee|bank|buyer|seller:r acquired_on:date "
    "share_bp:bp endorsement_count:count",
    transitions=(
        ("current", "pledged"),
        ("current", "transferred"),
        ("current", "extinguished"),
        ("pledged", "current"),
        ("pledged", "transferred"),
        ("transferred", "extinguished"),
    ),
)
EBL_AUDIT_EVENT = declare(
    "electronic_bl",
    "ebl_audit_event",
    "recorded,reviewed,flagged,cleared",
    "reference:text:r ebl_record:ref:ebl_record "
    "event_kind:enum:issue|transfer|surrender|amendment|signature|access:r "
    "actor_name:text:r occurred_on:date:r detail:text "
    "severity:enum:low|medium|high:r attachment_count:count",
    transitions=(
        ("recorded", "reviewed"),
        ("recorded", "flagged"),
        ("reviewed", "cleared"),
        ("reviewed", "flagged"),
        ("flagged", "cleared"),
    ),
)

ENTITIES = (
    EBL_RECORD,
    EBL_TRANSFER,
    EBL_SURRENDER,
    PLATFORM_ENROLMENT,
    DIGITAL_SIGNATURE,
    EBL_AMENDMENT,
    TITLE_HOLDER,
    EBL_AUDIT_EVENT,
)
