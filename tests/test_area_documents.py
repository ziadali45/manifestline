"""Outcome tests for the documents catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_document_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document",
        {
            "reference": "DOCUMENT-D1",
            "doc_type": "bill_of_lading",
            "issued_on": "2027-04-01",
            "file_name": "document file_name",
        },
        invalid="superseded",
        valid="issued",
        duplicate=True,
    )


def test_document_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_check",
        {
            "checker": "document_check checker",
            "checked_on": "2027-04-02",
            "notes": "document_check notes",
        },
        invalid="failed",
        valid="passed",
    )


def test_bill_of_lading_draft_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bill_of_lading_draft",
        {"freight_terms": "prepaid", "originals": 6},
        invalid="approved",
        valid="sent",
    )


def test_certificate_origin_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "certificate_origin",
        {
            "number": "CERTIFICATE_ORIGIN-D1",
            "origin_country": "certificate_origin origin_country",
            "issued_on": "2027-04-04",
        },
        invalid="void",
        valid="issued",
        duplicate=True,
    )


def test_packing_list_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "packing_list",
        {"pieces": 8, "gross_grams": 7065, "net_grams": 7065},
        invalid="superseded",
        valid="final",
    )


def test_commercial_invoice_doc_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "commercial_invoice_doc",
        {
            "invoice_no": "commercial_invoice_doc invoice_no",
            "total_cents": 182200,
            "currency": "commercial_invoice_doc currency",
        },
        invalid="superseded",
        valid="final",
    )


def test_delivery_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delivery_order",
        {
            "number": "DELIVERY_ORDER-D1",
            "issued_on": "2027-04-07",
            "expires_on": "2027-04-07",
            "released_to": "delivery_order released_to",
        },
        invalid="released",
        valid="issued",
        duplicate=True,
    )


def test_document_amendment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_amendment",
        {
            "field_name": "document_amendment field_name",
            "old_value": "document_amendment old_value",
            "new_value": "document_amendment new_value",
            "fee_cents": 209600,
        },
        invalid="rejected",
        valid="approved",
    )
