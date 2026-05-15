"""Board Deck Agent — financials + KPIs → board deck with director-grade narrative."""

from .agent import author_deck_narrative, offline_narrative
from .core import build_kpi_walks, build_slide_plan
from .schema import BoardInputs, KPISnapshot, KPIWalk, SlidePlan

__version__ = "0.1.0"

__all__ = [
    "BoardInputs", "KPISnapshot", "KPIWalk", "SlidePlan",
    "build_kpi_walks", "build_slide_plan",
    "author_deck_narrative", "offline_narrative",
]
