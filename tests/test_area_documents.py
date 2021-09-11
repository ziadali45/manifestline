"""Outcome tests for the documents catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_document_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "document")


def test_document_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "document")


def test_document_check_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "document_check")


def test_document_check_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "document_check")


def test_bill_of_lading_draft_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "bill_of_lading_draft")


def test_bill_of_lading_draft_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "bill_of_lading_draft")


def test_certificate_origin_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "certificate_origin")


def test_certificate_origin_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "certificate_origin")


def test_packing_list_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "packing_list")


def test_packing_list_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "packing_list")


def test_commercial_invoice_doc_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "commercial_invoice_doc")


def test_commercial_invoice_doc_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "commercial_invoice_doc")


def test_delivery_order_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "delivery_order")


def test_delivery_order_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "delivery_order")


def test_document_amendment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "document_amendment")


def test_document_amendment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "document_amendment")
