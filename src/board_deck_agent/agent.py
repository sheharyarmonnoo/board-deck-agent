"""LLM-authored board narrative with offline fallback."""

from __future__ import annotations

import os
from dataclasses import dataclass

from .schema import SlidePlan

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


@dataclass
class Narrative:
    title: str
    body_markdown: str


def offline_narrative(plan: SlidePlan) -> Narrative:
    body = f"# {plan.title}\n\n"
    for s in plan.slides:
        body += f"## {s.title}\n\n"
        if s.bullets:
            for b in s.bullets:
                body += f"- {b}\n"
        if s.table:
            head = " | ".join(s.table[0])
            sep = " | ".join("---" for _ in s.table[0])
            body += f"\n| {head} |\n| {sep} |\n"
            for row in s.table[1:]:
                body += "| " + " | ".join(row) + " |\n"
        body += "\n"
    return Narrative(title=plan.title, body_markdown=body)


def author_deck_narrative(plan: SlidePlan) -> Narrative:
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
        return offline_narrative(plan)
    from openai import OpenAI
    client = OpenAI()
    facts = offline_narrative(plan).body_markdown
    r = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "You are a CFO authoring a board narrative. Director-grade voice."},
            {"role": "user", "content": f"Add variance commentary and forward outlook on top of this:\n\n{facts}"},
        ],
    )
    return Narrative(title=plan.title,
                     body_markdown=r.choices[0].message.content or facts)
