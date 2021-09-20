"""Outcome tests for the projects catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_project_cargo_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "project_cargo")


def test_project_cargo_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "project_cargo")


def test_heavy_lift_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "heavy_lift")


def test_heavy_lift_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "heavy_lift")


def test_charter_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "charter")


def test_charter_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "charter")


def test_rigging_plan_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "rigging_plan")


def test_rigging_plan_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "rigging_plan")


def test_route_survey_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "route_survey")


def test_route_survey_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "route_survey")


def test_lifting_permit_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "lifting_permit")


def test_lifting_permit_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "lifting_permit")


def test_project_milestone_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "project_milestone")


def test_project_milestone_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "project_milestone")


def test_project_cost_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "project_cost")


def test_project_cost_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "project_cost")
