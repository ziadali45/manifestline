"""Catalogue declarations: origin_certification."""

from manifestline.declarations import declare

ORIGIN_CERTIFICATE_APPLICATION = declare(
    "origin_certification",
    "origin_certificate_application",
    "draft,submitted,under_review,approved,rejected",
    "reference:text:r shipment:ref:shipment exporter_name:text:r "
    "destination_country:text:r goods_description:text:r "
    "certificate_kind:enum:non_preferential|preferential|form_a|eur1:r "
    "invoice_value_cents:cents applied_on:date",
    transitions=(
        "draft>submitted submitted>under_review submitted>rejected "
        "under_review>approved under_review>rejected"
    ),
)
PREFERENTIAL_ORIGIN_CLAIM = declare(
    "origin_certification",
    "preferential_origin_claim",
    "draft,evidenced,accepted,rejected",
    "origin_certificate_application:ref:origin_certificate_application:r "
    "reference:text:r agreement_code:text:r "
    "origin_criterion:enum:wholly_obtained|substantial_transformation|"
    "value_added|change_of_heading:r local_content_bp:bp "
    "duty_saved_cents:cents claimed_on:date",
    transitions="draft>evidenced evidenced>accepted evidenced>rejected",
)
SUPPLIER_ORIGIN_DECLARATION = declare(
    "origin_certification",
    "supplier_origin_declaration",
    "requested,received,verified,expired,rejected",
    "code:text:r shipper:ref:shipper supplier_name:text:r product_code:text:r "
    "declaration_kind:enum:long_term|single_shipment|annual:r "
    "admin_cents:cents valid_from:date valid_until:date",
    transitions=(
        "requested>received requested>rejected received>verified received>rejected verified>expired"
    ),
)
ORIGIN_VERIFICATION_VISIT = declare(
    "origin_certification",
    "origin_verification_visit",
    "scheduled,conducted,reported,closed,cancelled",
    "origin_certificate_application:ref:origin_certificate_application:r "
    "reference:text:r factory_name:text:r inspector:text:r visited_on:date "
    "findings_count:count travel_cents:cents",
    transitions=("scheduled>conducted scheduled>cancelled conducted>reported reported>closed"),
)
ORIGIN_CERTIFICATE_ISSUANCE = declare(
    "origin_certification",
    "origin_certificate_issuance",
    "prepared,issued,dispatched,voided",
    "origin_certificate_application:ref:origin_certificate_application:r "
    "number:text:r issuing_chamber:text:r issued_on:date copies:count "
    "fee_cents:cents",
    transitions="prepared>issued prepared>voided issued>dispatched issued>voided",
)
ORIGIN_AUDIT_CASE = declare(
    "origin_certification",
    "origin_audit_case",
    "opened,evidence_gathering,responded,closed,escalated",
    "reference:text:r "
    "origin_certificate_application:ref:origin_certificate_application "
    "audit_kind:enum:customs|chamber|internal:r exposure_cents:cents "
    "documents_count:count opened_on:date",
    transitions=(
        "opened>evidence_gathering opened>escalated evidence_gathering>responded "
        "responded>closed responded>escalated escalated>closed"
    ),
)
RULES_OF_ORIGIN_ASSESSMENT = declare(
    "origin_certification",
    "rules_of_origin_assessment",
    "draft,calculated,reviewed,accepted",
    "origin_certificate_application:ref:origin_certificate_application:r "
    "reference:text:r product_code:text:r ex_works_price_cents:cents "
    "non_originating_cents:cents value_added_bp:bp assessed_on:date",
    transitions="draft>calculated calculated>reviewed reviewed>accepted reviewed>draft",
)
ORIGIN_CERTIFICATE_AMENDMENT = declare(
    "origin_certification",
    "origin_certificate_amendment",
    "requested,approved,rejected,reissued",
    "origin_certificate_issuance:ref:origin_certificate_issuance:r "
    "reference:text:r field_name:text:r old_value:text new_value:text:r "
    "copies_reissued:count amendment_fee_cents:cents requested_on:date",
    transitions="requested>approved requested>rejected approved>reissued",
)

ENTITIES = (
    ORIGIN_CERTIFICATE_APPLICATION,
    PREFERENTIAL_ORIGIN_CLAIM,
    SUPPLIER_ORIGIN_DECLARATION,
    ORIGIN_VERIFICATION_VISIT,
    ORIGIN_CERTIFICATE_ISSUANCE,
    ORIGIN_AUDIT_CASE,
    RULES_OF_ORIGIN_ASSESSMENT,
    ORIGIN_CERTIFICATE_AMENDMENT,
)
