"""Catalogue declarations: export controls."""

from manifestline.declarations import declare

LICENCE_APPLICATION = declare(
    "export_controls",
    "licence_application",
    "draft,submitted,queried,approved,refused",
    "reference:text:r applicant:text:r goods_description:text:r "
    "value_cents:cents:r submitted_on:date authority:text",
    transitions=(
        ("draft", "submitted"),
        ("submitted", "queried"),
        ("submitted", "approved"),
        ("submitted", "refused"),
        ("queried", "submitted"),
    ),
)
EXPORT_LICENCE = declare(
    "export_controls",
    "export_licence",
    "applied,under_review,granted,refused,expired",
    "number:text:r licence_application:ref:licence_application "
    "shipper:ref:shipper destination_country:text:r "
    "licence_kind:enum:individual|general|global:r value_cap_cents:cents "
    "quantity_cap:count valid_from:date valid_to:date",
    transitions=(
        ("applied", "under_review"),
        ("under_review", "granted"),
        ("under_review", "refused"),
        ("granted", "expired"),
    ),
)
LICENCE_CONDITION = declare(
    "export_controls",
    "licence_condition",
    "imposed,acknowledged,met,breached,waived",
    "code:text:r export_licence:ref:export_licence:r "
    "condition_kind:enum:end_use|reporting|quantity|destination|inspection:r "
    "description:text:r due_on:date",
    transitions=(
        ("imposed", "acknowledged"),
        ("imposed", "waived"),
        ("acknowledged", "met"),
        ("acknowledged", "breached"),
    ),
)
CONTROLLED_GOODS = declare(
    "export_controls",
    "controlled_goods",
    "identified,classified,held,cleared,rejected",
    "code:text:r shipment:ref:shipment description:text:r control_code:text:r "
    "quantity:count gross_grams:grams value_cents:cents",
    transitions=(
        ("identified", "classified"),
        ("classified", "held"),
        ("classified", "cleared"),
        ("held", "cleared"),
        ("held", "rejected"),
    ),
)
END_USE_STATEMENT = declare(
    "export_controls",
    "end_use_statement",
    "requested,received,verified,rejected,expired",
    "reference:text:r consignee:ref:consignee "
    "export_licence:ref:export_licence stated_use:text:r signed_on:date "
    "signatory:text military_use:bool",
    transitions=(
        ("requested", "received"),
        ("requested", "expired"),
        ("received", "verified"),
        ("received", "rejected"),
        ("verified", "expired"),
    ),
)
SCREENING_OVERRIDE = declare(
    "export_controls",
    "screening_override",
    "requested,approved,rejected,expired",
    "reference:text:r shipment:ref:shipment party_name:text:r "
    "list_name:text:r reason:text:r approved_by:text expires_on:date "
    "matches_count:count",
    transitions=(
        ("requested", "approved"),
        ("requested", "rejected"),
        ("approved", "expired"),
    ),
)
RESTRICTED_PARTY_RECORD = declare(
    "export_controls",
    "restricted_party_record",
    "listed,under_review,delisted,confirmed",
    "code:text:r party_name:text:r country:text "
    "list_source:enum:sanctions|denied_persons|entity_list|debarred:r "
    "listed_on:date aliases_count:count",
    transitions=(
        ("listed", "under_review"),
        ("under_review", "delisted"),
        ("under_review", "confirmed"),
        ("confirmed", "under_review"),
    ),
)
CONTROL_CLASSIFICATION = declare(
    "export_controls",
    "control_classification",
    "draft,classified,challenged,confirmed,superseded",
    "code:text:r controlled_goods:ref:controlled_goods:r "
    "classification_code:text:r "
    "regime:enum:wassenaar|dual_use|military|nuclear:r licence_required:bool "
    "classified_on:date review_fee_cents:cents",
    transitions=(
        ("draft", "classified"),
        ("classified", "challenged"),
        ("classified", "confirmed"),
        ("challenged", "confirmed"),
        ("confirmed", "superseded"),
    ),
)

ENTITIES = (
    LICENCE_APPLICATION,
    EXPORT_LICENCE,
    LICENCE_CONDITION,
    CONTROLLED_GOODS,
    END_USE_STATEMENT,
    SCREENING_OVERRIDE,
    RESTRICTED_PARTY_RECORD,
    CONTROL_CLASSIFICATION,
)
