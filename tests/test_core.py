"""Deterministic tests for board deck building."""

import json
from pathlib import Path

import pytest

from board_deck_agent import (
    BoardInputs,
    build_kpi_walks,
    build_slide_plan,
    offline_narrative,
)

SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "q1.json"


@pytest.fixture()
def inp():
    return BoardInputs.model_validate(json.loads(SAMPLE.read_text(encoding="utf-8")))


def test_walks_compute_direction(inp):
    walks = build_kpi_walks(inp.snapshots, inp.prior_snapshots)
    rev = next(w for w in walks if w.label == "Revenue")
    assert rev.direction == "up"
    assert rev.delta_pct > 0


def test_slide_plan_has_five_slides(inp):
    plan = build_slide_plan(inp)
    sections = {s.section for s in plan.slides}
    assert sections == {"cover", "financials", "highlights", "risks"}
    assert len(plan.slides) >= 5


def test_walks_skip_missing_priors():
    snap = BoardInputs(
        company="X", period="P2", prior_period="P1",
        snapshots=[{"label": "A", "period": "P2", "value": 100, "unit": "$"}],
        prior_snapshots=[],
    )
    walks = build_kpi_walks(snap.snapshots, snap.prior_snapshots)
    assert walks == []


def test_narrative_includes_company_name(inp):
    plan = build_slide_plan(inp)
    body = offline_narrative(plan).body_markdown
    assert inp.company in body
    assert inp.period in body
