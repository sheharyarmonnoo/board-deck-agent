<p align="center">
  <img src=".github/assets/hero.svg" alt="Board Deck Agent" width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/sheharyarmonnoo/board-deck-agent/actions/workflows/ci.yml"><img alt="ci" src="https://img.shields.io/github/actions/workflow/status/sheharyarmonnoo/board-deck-agent/ci.yml?branch=main&style=for-the-badge&label=CI&color=0a0a0a"></a>
  <a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/LICENSE-MIT-ff4d2e?style=for-the-badge"></a>
  <img alt="python" src="https://img.shields.io/badge/PYTHON-3.11%2B-0a0a0a?style=for-the-badge">
  <a href="https://p-portfolio-sigma.vercel.app"><img alt="made by" src="https://img.shields.io/badge/MADE%20BY-SHEHARYAR%20MONNOO-0a0a0a?style=for-the-badge"></a>
</p>

<h1 align="center">Board Deck Agent</h1>

<p align="center"><strong>Financials + KPIs → board deck PPTX with director-grade narrative.</strong></p>

<p align="center">
  <code>finance-ai-labs</code> &middot; <code>Board reporting · PE-backed CFO</code>
</p>

---

## The problem

> Every board cycle, the same 24 slides get rebuilt. Same KPI walks. Same variance commentary.
> An agent should own the first draft so the CFO is reviewing, not retyping.

## What it does

- Financials + KPI ingest from JSON / CSV
- PPTX generation via python-pptx with brutalist house style
- KPI walks (revenue, EBITDA, FCF) with prior-period bridges
- Director-grade variance commentary
- Forward outlook section anchored to the operating model

## Architecture

```mermaid
flowchart LR
  K[KPI feed] --> A[Narrative agent]
  F[Financials] --> A
  M[Operating model] --> A
  A --> T[Template engine]
  T --> D[Board deck PPTX]
```

## Quickstart

```bash
git clone https://github.com/sheharyarmonnoo/board-deck-agent.git
cd board-deck-agent && pip install -e ".[dev]"
python -m board_deck_agent examples/q1.json
```

Set your LLM key in `.env`:

```bash
cp .env.example .env
# OPENAI_API_KEY=sk-...    (or ANTHROPIC_API_KEY)
```

## Sample output

See [`examples/`](examples/) for sample inputs and expected outputs. Run:

```bash
python -m board_deck_agent examples/sample.json
```

## Project layout

```
src/board_deck_agent/        package
examples/            sample inputs + expected outputs
tests/               pytest
docs/                deeper notes
.github/             CI + assets
```

## Roadmap

- [ ] Multi-tenant input adapters
- [ ] Provider-agnostic prompt registry
- [ ] Streamlit dashboard
- [ ] Audit-trail export

## Why this exists

This repo is part of [`finance-ai-labs`](https://github.com/sheharyarmonnoo/finance-ai-labs) — a set of agentic-AI products
covering the workflows a PE-backed CFO actually owns: M&A underwriting, GL automation, payor analytics, covenant
compliance, 13-week cash, board reporting, and the rest of the operating cadence. The agents do the mechanics. The CFO
keeps the judgment.

## Built by

[**Sheharyar Monnoo**](https://p-portfolio-sigma.vercel.app) — Director of Finance at a PE-backed healthcare platform.
Building the finance operating system for the next-decade CFO.

[Portfolio](https://p-portfolio-sigma.vercel.app) · [LinkedIn](https://www.linkedin.com/in/sheharyarm/) · [Book a call](https://p-portfolio-sigma.vercel.app)

---

<p align="center"><sub>MIT licensed · Built with pydantic, openpyxl, and a homegrown agentic loop — no framework magic.</sub></p>
