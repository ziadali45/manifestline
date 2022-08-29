"""Outcome tests for the documents catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_document_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document",
        "superseded",
        "issued",
        True,
        reference="DOCUMENT-D1",
        doc_type="bill_of_lading",
        issued_on="2027-04-01",
        file_name="document file_name",
    )


def test_document_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_check",
        "failed",
        "passed",
        checker="document_check checker",
        checked_on="2027-04-02",
        notes="document_check notes",
    )


def test_bill_of_lading_draft_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "bill_of_lading_draft", "approved", "sent", freight_terms="prepaid", originals=6
    )


def test_certificate_origin_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "certificate_origin",
        "void",
        "issued",
        True,
        number="CERTIFICATE_ORIGIN-D1",
        origin_country="certificate_origin origin_country",
        issued_on="2027-04-04",
    )


def test_packing_list_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "packing_list", "superseded", "final", pieces=8, gross_grams=7065, net_grams=7065
    )


def test_commercial_invoice_doc_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "commercial_invoice_doc",
        "superseded",
        "final",
        invoice_no="commercial_invoice_doc invoice_no",
        total_cents=182200,
        currency="commercial_invoice_doc currency",
    )


def test_delivery_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delivery_order",
        "released",
        "issued",
        True,
        number="DELIVERY_ORDER-D1",
        issued_on="2027-04-07",
        expires_on="2027-04-07",
        released_to="delivery_order released_to",
    )


def test_document_amendment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "document_amendment",
        "rejected",
        "approved",
        field_name="document_amendment field_name",
        old_value="document_amendment old_value",
        new_value="document_amendment new_value",
        fee_cents=209600,
    )
