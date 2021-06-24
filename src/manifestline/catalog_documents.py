"""Catalogue declarations: documents."""

from manifestline.declarations import declare

DOCUMENT = declare(
    "documents",
    "document",
    "draft,issued,superseded,void",
    "reference:text:r shipment:ref:shipment "
    "doc_type:enum:bill_of_lading|air_waybill|packing_list|commercial_invoice|certificate|permit:r "
    "issued_on:date file_name:text",
    transitions=(
        ("draft", "issued"),
        ("draft", "void"),
        ("issued", "superseded"),
        ("issued", "void"),
    ),
)
DOCUMENT_CHECK = declare(
    "documents",
    "document_check",
    "pending,passed,failed,waived",
    "document:ref:document:r checker:text checked_on:date notes:text",
)
BILL_OF_LADING_DRAFT = declare(
    "documents",
    "bill_of_lading_draft",
    "draft,sent,approved,issued",
    "shipment:ref:shipment:r shipper:ref:shipper consignee:ref:consignee "
    "freight_terms:enum:prepaid|collect originals:count",
)
CERTIFICATE_ORIGIN = declare(
    "documents",
    "certificate_origin",
    "draft,issued,void",
    "number:text:r shipment:ref:shipment:r origin_country:text:r issued_on:date",
)
PACKING_LIST = declare(
    "documents",
    "packing_list",
    "draft,final,superseded",
    "shipment:ref:shipment:r pieces:count:r gross_grams:grams net_grams:grams",
)
COMMERCIAL_INVOICE_DOC = declare(
    "documents",
    "commercial_invoice_doc",
    "draft,final,superseded",
    "shipment:ref:shipment:r invoice_no:text:r total_cents:cents currency:text",
)
DELIVERY_ORDER = declare(
    "documents",
    "delivery_order",
    "draft,issued,released,expired",
    "number:text:r shipment:ref:shipment:r issued_on:date expires_on:date released_to:text",
)
DOCUMENT_AMENDMENT = declare(
    "documents",
    "document_amendment",
    "requested,approved,rejected,applied",
    "document:ref:document:r field_name:text:r old_value:text new_value:text:r fee_cents:cents",
)

ENTITIES = (
    DOCUMENT,
    DOCUMENT_CHECK,
    BILL_OF_LADING_DRAFT,
    CERTIFICATE_ORIGIN,
    PACKING_LIST,
    COMMERCIAL_INVOICE_DOC,
    DELIVERY_ORDER,
    DOCUMENT_AMENDMENT,
)
