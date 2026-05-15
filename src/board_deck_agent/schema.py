"""Schemas for board KPIs, walks, and slide plan."""

from __future__ import annotations

from pydantic import BaseModel, Field


class KPISnapshot(BaseModel):
    label: str
    period: str
    value: float
    unit: str = "$"


class KPIWalk(BaseModel):
    label: str
    from_period: str
    to_period: str
    from_value: float
    to_value: float
    delta_abs: float
    delta_pct: float
    direction: str  # "up" | "down" | "flat"


class Slide(BaseModel):
    section: str
    title: str
    bullets: list[str] = Field(default_factory=list)
    table: list[list[str]] = Field(default_factory=list)


class SlidePlan(BaseModel):
    title: str
    slides: list[Slide]


class BoardInputs(BaseModel):
    company: str
    period: str
    prior_period: str
    snapshots: list[KPISnapshot]
    prior_snapshots: list[KPISnapshot]
    qualitative_highlights: list[str] = Field(default_factory=list)
    qualitative_risks: list[str] = Field(default_factory=list)
