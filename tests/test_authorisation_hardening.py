"""Seat identity, derived-write and portal scope hardening."""

from datetime import date

from conftest import ACTOR, refuses
from manifestline import checks, portal
from manifestline.engine import Engine


def _staff(engine: Engine, actor: str, code: str, name: str, role: str) -> dict:
    return engine.create(actor, "staff_member", {"code": code, "name": name, "role": role})


def test_code_wins_over_name_collision(engine: Engine) -> None:
    _staff(engine, ACTOR, "boss", "Boss", "admin")
    _staff(engine, "boss", "shared", "Operator One", "operator")
    _staff(engine, "boss", "view1", "shared", "viewer")
    # "shared" is the operator's code and the viewer's name: the code
    # seat wins, so write permission is granted.
    engine.authorize("shared", "write")


def test_ambiguous_name_refused(engine: Engine) -> None:
    _staff(engine, ACTOR, "boss", "Boss", "admin")
    _staff(engine, "boss", "op1", "Sam", "operator")
    _staff(engine, "boss", "op2", "Sam", "operator")
    with refuses("forbidden"):
        engine.authorize("Sam", "read")
    engine.authorize("op1", "read")


def test_share_document_without_shipment_refused(engine: Engine) -> None:
    shipper = engine.create(ACTOR, "shipper", {"code": "S1", "name": "S", "country": "EG"})
    account = engine.create(
        ACTOR, "client_account", {"code": "CA1", "shipper": shipper["id"], "currency": "USD"}
    )
    user = engine.create(
        ACTOR,
        "portal_user",
        {"client_account": account["id"], "display_name": "Pat", "email": "p@x.example"},
    )
    document = engine.create(
        ACTOR, "document", {"reference": "DOC1", "doc_type": "commercial_invoice"}
    )
    with refuses("forbidden"):
        portal.share_document(engine, ACTOR, document["id"], user["id"], shared_on="2026-12-28")


def test_reference_collision_check_is_live(engine: Engine) -> None:
    shipper = engine.create(ACTOR, "shipper", {"code": "S1", "name": "S", "country": "EG"})
    engine.create(
        ACTOR,
        "booking",
        {
            "reference": "REF-1",
            "shipper": shipper["id"],
            "mode": "sea",
            "origin": "Cairo",
            "destination": "Genoa",
        },
    )
    consignee = engine.create(ACTOR, "consignee", {"code": "C1", "name": "Buyer", "country": "DE"})
    shipment = engine.create(
        ACTOR,
        "shipment",
        {
            "reference": "REF-1",
            "shipper": shipper["id"],
            "consignee": consignee["id"],
            "mode": "sea",
            "origin": "EGALY",
            "destination": "DEHAM",
        },
    )
    findings = checks.duplicate_shipment_references(engine, ACTOR, date(2026, 12, 28))
    assert [item["id"] for item in findings] == [shipment["id"]]


def test_cli_has_no_default_actor(monkeypatch, tmp_path) -> None:  # type: ignore[no-untyped-def]
    from manifestline.cli import main

    monkeypatch.delenv("MANIFESTLINE_ACTOR", raising=False)
    assert main(["--db", str(tmp_path / "x.db"), "catalog"]) == 2
    assert main(["--db", str(tmp_path / "x.db"), "--actor", "boss", "catalog"]) == 0
