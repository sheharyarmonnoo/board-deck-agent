"""KPI walks + brutalist slide plan."""

from __future__ import annotations

from .schema import BoardInputs, KPISnapshot, KPIWalk, Slide, SlidePlan


def _direction(d: float) -> str:
    if abs(d) < 1e-9:
        return "flat"
    return "up" if d > 0 else "down"


def build_kpi_walks(curr: list[KPISnapshot], prior: list[KPISnapshot]) -> list[KPIWalk]:
    prior_map = {p.label: p for p in prior}
    walks: list[KPIWalk] = []
    for c in curr:
        p = prior_map.get(c.label)
        if not p:
            continue
        delta = c.value - p.value
        pct = (delta / p.value) if p.value else 0.0
        walks.append(KPIWalk(
            label=c.label, from_period=p.period, to_period=c.period,
            from_value=p.value, to_value=c.value,
            delta_abs=delta, delta_pct=pct, direction=_direction(delta),
        ))
    return walks


def _fmt(snap: KPISnapshot) -> str:
    if snap.unit == "$":
        return f"${snap.value:,.0f}"
    if snap.unit == "%":
        return f"{snap.value*100:.1f}%"
    return f"{snap.value:,.0f} {snap.unit}"


def build_slide_plan(inp: BoardInputs) -> SlidePlan:
    walks = build_kpi_walks(inp.snapshots, inp.prior_snapshots)

    cover = Slide(section="cover",
                  title=f"{inp.company} — Board Update — {inp.period}")

    walk_table = [["KPI", inp.prior_period, inp.period, "Δ", "Δ%"]]
    for w in walks:
        walk_table.append([
            w.label, f"{w.from_value:,.0f}", f"{w.to_value:,.0f}",
            f"{w.delta_abs:+,.0f}", f"{w.delta_pct:+.1%}",
        ])
    walk_slide = Slide(section="financials", title="KPI Walks", table=walk_table)

    snap_table = [["KPI", "Value"]]
    for s in inp.snapshots:
        snap_table.append([s.label, _fmt(s)])
    snap_slide = Slide(section="financials", title=f"{inp.period} Snapshot",
                       table=snap_table)

    highlights = Slide(section="highlights", title="Highlights",
                       bullets=inp.qualitative_highlights or ["(no highlights captured)"])
    risks = Slide(section="risks", title="Risks & Watch Items",
                  bullets=inp.qualitative_risks or ["(no risks captured)"])

    return SlidePlan(title=f"{inp.company} — Board Update — {inp.period}",
                     slides=[cover, snap_slide, walk_slide, highlights, risks])
