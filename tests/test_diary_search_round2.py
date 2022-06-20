"""Diary and search over round-two areas."""

from datetime import date

from conftest import ACTOR, make
from manifestline import diary, search
from manifestline.engine import Engine


def test_diary_includes_round2_due_dates(engine: Engine) -> None:
    make(engine, "credit_hold", reference="CH-D1", placed_on="2027-03-20", review_on="2027-03-20")
    make(engine, "fx_deal", reference="FX-D1", value_on="2027-03-18")
    entries = diary.diary(engine, ACTOR, today=date(2027, 3, 15), horizon_days=30)
    entities = {entry["entity"] for entry in entries}
    assert "credit_hold" in entities
    assert "fx_deal" in entities
    summary = diary.diary_summary(engine, ACTOR, today=date(2027, 3, 15))
    assert summary["total"] == len(entries)


def test_search_finds_round2_records(engine: Engine) -> None:
    make(engine, "reefer_booking", reference="RB-SEARCH-1", commodity="frozen peas")
    make(engine, "audit_case", reference="AUD-SEARCH-1", period_start="2027-01-01")
    result = search.search(engine, ACTOR, "SEARCH-1")
    assert result["total"] >= 2
    assert "reefer_booking" in result["results"]
    assert "audit_case" in result["results"]


def test_search_escapes_like_wildcards(engine: Engine) -> None:
    make(engine, "reefer_booking", reference="RB-100", commodity="citrus")
    result = search.search(engine, ACTOR, "RB_100")
    assert result["total"] == 0
    result = search.search(engine, ACTOR, "RB-100")
    assert result["total"] == 1
