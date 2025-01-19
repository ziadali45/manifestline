"""Outcome tests for the documents catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "document",
        "superseded>issued",
        {
            "reference": "DOCUMENT-D1",
            "doc_type": "bill_of_lading",
            "issued_on": "2027-04-01",
            "file_name": "document file_name",
        },
    ),
    (
        "document_check",
        "failed>passed",
        {
            "checker": "document_check checker",
            "checked_on": "2027-04-02",
            "notes": "document_check notes",
        },
    ),
    ("bill_of_lading_draft", "approved>sent", {"freight_terms": "prepaid", "originals": 6}),
    (
        "certificate_origin",
        "void>issued",
        {
            "number": "CERTIFICATE_ORIGIN-D1",
            "origin_country": "certificate_origin origin_country",
            "issued_on": "2027-04-04",
        },
    ),
    ("packing_list", "superseded>final", {"pieces": 8, "gross_grams": 7065, "net_grams": 7065}),
    (
        "commercial_invoice_doc",
        "superseded>final",
        {
            "invoice_no": "commercial_invoice_doc invoice_no",
            "total_cents": 182200,
            "currency": "commercial_invoice_doc currency",
        },
    ),
    (
        "delivery_order",
        "released>issued",
        {
            "number": "DELIVERY_ORDER-D1",
            "issued_on": "2027-04-07",
            "expires_on": "2027-04-07",
            "released_to": "delivery_order released_to",
        },
    ),
    (
        "document_amendment",
        "rejected>approved",
        {
            "field_name": "document_amendment field_name",
            "old_value": "document_amendment old_value",
            "new_value": "document_amendment new_value",
            "fee_cents": 209600,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_documents_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
