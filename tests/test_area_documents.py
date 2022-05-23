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
            "file_name": "file_name value",
        },
        invalid="superseded",
        valid="issued",
        duplicate=True,
    )


def test_document_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_check",
        {"checker": "checker value", "checked_on": "2027-04-01", "notes": "notes value"},
        invalid="failed",
        valid="passed",
    )


def test_bill_of_lading_draft_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bill_of_lading_draft",
        {"freight_terms": "prepaid", "originals": 7},
        invalid="approved",
        valid="sent",
    )


def test_certificate_origin_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "certificate_origin",
        {
            "number": "CERTIFICATE_ORIGIN-D1",
            "origin_country": "origin_country value",
            "issued_on": "2027-04-01",
        },
        invalid="void",
        valid="issued",
        duplicate=True,
    )


def test_packing_list_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "packing_list",
        {"pieces": 7, "gross_grams": 5000, "net_grams": 5000},
        invalid="superseded",
        valid="final",
    )


def test_commercial_invoice_doc_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "commercial_invoice_doc",
        {"invoice_no": "invoice_no value", "total_cents": 123400, "currency": "currency value"},
        invalid="superseded",
        valid="final",
    )


def test_delivery_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delivery_order",
        {
            "number": "DELIVERY_ORDER-D1",
            "issued_on": "2027-04-01",
            "expires_on": "2027-04-01",
            "released_to": "released_to value",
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
            "field_name": "field_name value",
            "old_value": "old_value value",
            "new_value": "new_value value",
            "fee_cents": 123400,
        },
        invalid="rejected",
        valid="approved",
    )
