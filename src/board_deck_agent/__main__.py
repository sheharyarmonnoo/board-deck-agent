"""CLI: python -m board_deck_agent examples/q1.json"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .agent import offline_narrative
from .core import build_slide_plan
from .schema import BoardInputs


def main() -> int:
    ap = argparse.ArgumentParser(prog="board-deck-agent")
    ap.add_argument("inputs", type=Path)
    ap.add_argument("--out", type=Path, default=Path("out"))
    args = ap.parse_args()

    raw = json.loads(args.inputs.read_text(encoding="utf-8"))
    inp = BoardInputs.model_validate(raw)
    plan = build_slide_plan(inp)
    narr = offline_narrative(plan)

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "slide_plan.json").write_text(plan.model_dump_json(indent=2), encoding="utf-8")
    (args.out / "board_narrative.md").write_text(narr.body_markdown, encoding="utf-8")

    print(f"Slides authored: {len(plan.slides)}")
    print(f"Title          : {plan.title}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
