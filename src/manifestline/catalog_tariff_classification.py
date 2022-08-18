"""Catalogue declarations: tariff_classification."""

from manifestline.declarations import declare

HS_CLASSIFICATION_CASE = declare(
    "tariff_classification",
    "hs_classification_case",
    "draft,under_review,classified,challenged,closed",
    "reference:text:r shipment:ref:shipment product_description:text:r "
    "proposed_hs_code:text:r chapter:count duty_bp:bp "
    "customs_value_cents:cents requested_on:date",
    transitions=(
        "draft>under_review draft>closed under_review>classified "
        "under_review>challenged classified>challenged classified>closed "
        "challenged>under_review challenged>closed"
    ),
)
BINDING_TARIFF_RULING = declare(
    "tariff_classification",
    "binding_tariff_ruling",
    "applied,pending_authority,issued,expired,revoked",
    "hs_classification_case:ref:hs_classification_case:r reference:text:r "
    "ruling_code:text:r authority:text:r duty_bp:bp covered_lines:count "
    "fee_cents:cents valid_from:date valid_until:date",
    transitions=(
        "applied>pending_authority applied>revoked pending_authority>issued "
        "pending_authority>revoked issued>expired issued>revoked"
    ),
)
CLASSIFICATION_OPINION = declare(
    "tariff_classification",
    "classification_opinion",
    "requested,drafting,issued,superseded",
    "hs_classification_case:ref:hs_classification_case:r reference:text:r "
    "adviser:text:r opinion_kind:enum:internal|broker|legal:r "
    "confidence_bp:bp fee_cents:cents issued_on:date",
    transitions="requested>drafting requested>superseded drafting>issued issued>superseded",
)
TARIFF_LINE_ASSESSMENT = declare(
    "tariff_classification",
    "tariff_line_assessment",
    "draft,assessed,disputed,finalised",
    "hs_classification_case:ref:hs_classification_case:r reference:text:r "
    "hs_code:text:r description:text:r quantity:count unit_value_cents:cents "
    "duty_bp:bp assessed_duty_cents:cents",
    transitions=(
        "draft>assessed assessed>disputed assessed>finalised disputed>assessed disputed>finalised"
    ),
)
DUTY_RELIEF_CLAIM = declare(
    "tariff_classification",
    "duty_relief_claim",
    "draft,submitted,approved,rejected,paid",
    "tariff_line_assessment:ref:tariff_line_assessment:r reference:text:r "
    "relief_kind:enum:preference|quota|exemption|suspension:r "
    "claimed_cents:cents:r approved_cents:cents claimed_on:date",
    transitions="draft>submitted submitted>approved submitted>rejected approved>paid",
)
CLASSIFICATION_APPEAL = declare(
    "tariff_classification",
    "classification_appeal",
    "prepared,filed,hearing,upheld,overturned",
    "hs_classification_case:ref:hs_classification_case:r reference:text:r "
    "grounds:enum:heading|valuation|origin|procedure:r "
    "disputed_duty_cents:cents filed_on:date hearing_on:date",
    transitions="prepared>filed filed>hearing hearing>upheld hearing>overturned",
)
COMMODITY_CODE_MAPPING = declare(
    "tariff_classification",
    "commodity_code_mapping",
    "draft,active,under_review,retired",
    "code:text:r internal_sku:text:r hs_code:text:r description:text "
    "duty_bp:bp review_cents:cents effective_from:date",
    transitions=(
        "draft>active draft>retired active>under_review active>retired "
        "under_review>active under_review>retired"
    ),
)
TARIFF_SCHEDULE_UPDATE = declare(
    "tariff_classification",
    "tariff_schedule_update",
    "announced,reviewing,adopted,effective,withdrawn",
    "reference:text:r jurisdiction:text:r "
    "schedule_kind:enum:mfn|preferential|seasonal|quota:r lines_changed:count "
    "implementation_cents:cents effective_on:date",
    transitions=(
        "announced>reviewing announced>withdrawn reviewing>adopted "
        "reviewing>withdrawn adopted>effective"
    ),
)

ENTITIES = (
    HS_CLASSIFICATION_CASE,
    BINDING_TARIFF_RULING,
    CLASSIFICATION_OPINION,
    TARIFF_LINE_ASSESSMENT,
    DUTY_RELIEF_CLAIM,
    CLASSIFICATION_APPEAL,
    COMMODITY_CODE_MAPPING,
    TARIFF_SCHEDULE_UPDATE,
)
