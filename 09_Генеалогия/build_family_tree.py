#!/usr/bin/env python3
"""Собирает родословное древо из person-register.csv и relationship-register.csv."""

from __future__ import annotations

import csv
import html
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path

CASE_DIR = Path(__file__).resolve().parent
SUBJECT_ID = "P-0001"
EXCLUDE_STATUS = frozenset(
    {
        "кандидат",
        "кандидат-родственник",
        "кандидат-предок",
        "однофамилец",
    }
)

REL_PARENT = "parent-of"
REL_SPOUSE = "spouse-of"
REL_SAME = "same-person"
# При слиянии карточек оставляем более «семейную» запись из реестра.
CANONICAL_OVER: dict[str, str] = {
    "P-0023": "P-0018",
    "P-0024": "P-0016",
    "P-0044": "P-0040",
}
MAX_ROW_WIDTH = 7


@dataclass
class Person:
    pid: str
    label: str
    status: str
    birth: str
    death: str
    living: str
    gen: int = 0


@dataclass
class Edge:
    rel: str
    a: str
    b: str
    rel_status: str


def read_persons() -> dict[str, Person]:
    out: dict[str, Person] = {}
    with (CASE_DIR / "person-register.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["candidate_status"] in EXCLUDE_STATUS:
                continue
            short = row["preferred_label"].split("(")[0].strip()
            short = re.sub(r"\s+", " ", short)
            out[row["person_id"]] = Person(
                pid=row["person_id"],
                label=short,
                status=row["candidate_status"],
                birth=(row.get("birth_estimate") or "").strip(),
                death=(row.get("death_estimate") or "").strip(),
                living=(row.get("living_status") or "").strip(),
            )
    return out


def read_edges(persons: dict[str, Person]) -> list[Edge]:
    edges: list[Edge] = []
    with (CASE_DIR / "relationship-register.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            a, b = row["person_a_id"], row["person_b_id"]
            if a not in persons or b not in persons:
                continue
            rtype = row["relationship_type"]
            if rtype == "half":
                continue
            if rtype not in (REL_PARENT, REL_SPOUSE, REL_SAME):
                continue
            edges.append(
                Edge(
                    rel=rtype,
                    a=a,
                    b=b,
                    rel_status=row.get("status") or "",
                )
            )
    return edges


def build_canonical_map(edges: list[Edge]) -> dict[str, str]:
    parent: dict[str, str] = {}

    def find(x: str) -> str:
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for alias, canon in CANONICAL_OVER.items():
        union(alias, canon)

    for e in edges:
        if e.rel == REL_SAME:
            union(e.a, e.b)

    groups: dict[str, list[str]] = defaultdict(list)
    for pid in parent:
        groups[find(pid)].append(pid)

    canon_map: dict[str, str] = {}
    for root, members in groups.items():
        chosen = root
        for m in members:
            over = CANONICAL_OVER.get(m)
            if over and over in members:
                chosen = over
                break
        for m in members:
            canon_map[m] = chosen
    return canon_map


def remap_edges(edges: list[Edge], canon: dict[str, str]) -> list[Edge]:
    out: list[Edge] = []
    seen: set[tuple[str, str, str]] = set()
    for e in edges:
        if e.rel == REL_SAME:
            continue
        a, b = canon.get(e.a, e.a), canon.get(e.b, e.b)
        if a == b:
            continue
        key = (e.rel, a, b) if e.rel != REL_SPOUSE else tuple(
            sorted((e.rel, a, b))
        )
        if key in seen:
            continue
        seen.add(key)
        out.append(Edge(rel=e.rel, a=a, b=b, rel_status=e.rel_status))
    return out


def reachable(persons: dict[str, Person], edges: list[Edge], root: str) -> set[str]:
    parents_of: dict[str, set[str]] = defaultdict(set)
    children_of: dict[str, set[str]] = defaultdict(set)
    spouses: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        if e.rel == REL_PARENT:
            parents_of[e.b].add(e.a)
            children_of[e.a].add(e.b)
        elif e.rel == REL_SPOUSE:
            spouses[e.a].add(e.b)
            spouses[e.b].add(e.a)

    seen: set[str] = {root}
    stack = [root]
    while stack:
        pid = stack.pop()
        for n in (
            parents_of[pid]
            | children_of[pid]
            | spouses[pid]
        ):
            if n in persons and n not in seen:
                seen.add(n)
                stack.append(n)
    return seen


def assign_generations(
    persons: dict[str, Person], edges: list[Edge], root: str, active: set[str]
) -> None:
    parents_of: dict[str, set[str]] = defaultdict(set)
    children_of: dict[str, set[str]] = defaultdict(set)
    spouses: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        if e.rel == REL_PARENT and e.a in active and e.b in active:
            parents_of[e.b].add(e.a)
            children_of[e.a].add(e.b)
        elif e.rel == REL_SPOUSE and e.a in active and e.b in active:
            spouses[e.a].add(e.b)
            spouses[e.b].add(e.a)

    gens: dict[str, int] = {root: 0}
    for _ in range(len(active) + 5):
        changed = False
        for pid in active:
            g = gens.get(pid, 0)
            for p in parents_of[pid]:
                ng = g - 1
                if gens.get(p, ng) > ng:
                    gens[p] = ng
                    changed = True
            for c in children_of[pid]:
                ng = g + 1
                if gens.get(c, ng) < ng:
                    gens[c] = ng
                    changed = True
            for s in spouses[pid]:
                if s in gens and gens[s] != g:
                    mid = min(g, gens[s])
                    if gens.get(pid, mid) != mid:
                        gens[pid] = mid
                        changed = True
                    if gens.get(s, mid) != mid:
                        gens[s] = mid
                        changed = True
        if not changed:
            break
    for pid in active:
        persons[pid].gen = gens.get(pid, 0)


def years_line(p: Person) -> str:
    b = re.sub(r"\s*\(.*", "", p.birth).strip() if p.birth else ""
    d = re.sub(r"\s*\(.*", "", p.death).strip() if p.death else ""
    if p.living == "living":
        d = d or "жив"
    if b and d:
        return f"{b} – {d}"
    if b:
        return f"р. {b}"
    if d:
        return f"† {d}"
    return ""


def card_class(p: Person) -> str:
    if p.pid == SUBJECT_ID:
        return "subject"
    if p.status == "гипотеза":
        return "hypothesis"
    return ""


def rel_line_style(e: Edge) -> str:
    if e.rel_status == "hypothesis":
        return "dashed"
    return "solid"


def _order_with_spouses(
    pids: list[str], spouses: dict[str, set[str]]
) -> list[str]:
    pool = set(pids)
    ordered: list[str] = []
    for pid in sorted(pids, key=lambda x: x):
        if pid not in pool:
            continue
        ordered.append(pid)
        pool.remove(pid)
        for sp in sorted(spouses.get(pid, ())):
            if sp in pool:
                ordered.append(sp)
                pool.remove(sp)
    return ordered


def layout_boxes(
    persons: dict[str, Person], active: set[str], edges: list[Edge]
) -> dict[str, tuple[float, float]]:
    spouses: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        if e.rel == REL_SPOUSE:
            spouses[e.a].add(e.b)
            spouses[e.b].add(e.a)

    by_gen: dict[int, list[str]] = defaultdict(list)
    for pid in active:
        by_gen[persons[pid].gen].append(pid)

    box_w, box_h, gap_x, gap_y, subrow_dy = 188.0, 68.0, 16.0, 48.0, 76.0
    pos: dict[str, tuple[float, float]] = {}
    gens_sorted = sorted(by_gen.keys())
    row_units: list[tuple[int, list[list[str]]]] = []
    max_cols = 1
    for g in gens_sorted:
        ordered = _order_with_spouses(by_gen[g], spouses)
        chunks = [
            ordered[i : i + MAX_ROW_WIDTH]
            for i in range(0, len(ordered), MAX_ROW_WIDTH)
        ]
        row_units.append((g, chunks))
        max_cols = max(max_cols, max(len(c) for c in chunks))

    total_w = max_cols * box_w + (max_cols - 1) * gap_x
    y_cursor = 0.0
    for _g, chunks in row_units:
        for chunk in chunks:
            row_w = len(chunk) * box_w + (len(chunk) - 1) * gap_x
            x0 = (total_w - row_w) / 2
            for i, pid in enumerate(chunk):
                pos[pid] = (x0 + i * (box_w + gap_x), y_cursor)
            y_cursor += box_h + 8.0
        y_cursor += gap_y - 8.0
    return pos


def svg_escape(s: str) -> str:
    return html.escape(s, quote=True)


def build_svg(
    persons: dict[str, Person], edges: list[Edge], active: set[str]
) -> str:
    pos = layout_boxes(persons, active, edges)
    box_w, box_h = 188.0, 68.0
    max_x = max(x for x, _ in pos.values()) + box_w if pos else box_w
    max_y = max(y for _, y in pos.values()) + box_h if pos else box_h
    pad = 24.0
    w, h = max_x + pad * 2, max_y + pad * 2

    lines: list[str] = []
    lines.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
        f'role="img" aria-labelledby="treeTitle treeDesc">'
    )
    lines.append(
        '<title id="treeTitle">Родословное древо Щербинских (Антон Витольдович)</title>'
    )
    lines.append(
        '<desc id="treeDesc">Собрано из реестров дела 09_Генеалогия. '
        "Пунктир — гипотеза или неполные сведения.</desc>"
    )
    lines.append(
        "<style>"
        ".box{fill:#fff;stroke:#812f34;stroke-width:1.2}"
        ".box.subject{fill:#f8efed;stroke-width:2.4}"
        ".box.hypothesis{stroke-dasharray:6 4;stroke:#725011}"
        ".lbl{font:600 13px system-ui,sans-serif;fill:#242323}"
        ".sub{font:11px system-ui,sans-serif;fill:#625d5a}"
        ".edge{fill:none;stroke:#812f34;stroke-width:1.2}"
        ".edge.dashed{stroke-dasharray:5 4;stroke:#725011}"
        "</style>"
    )

    parent_edges = [e for e in edges if e.rel == REL_PARENT and e.a in active and e.b in active]
    for e in parent_edges:
        ax, ay = pos[e.a]
        bx, by = pos[e.b]
        x1, y1 = ax + box_w / 2, ay + box_h
        x2, y2 = bx + box_w / 2, by
        mid_y = (y1 + y2) / 2
        cls = rel_line_style(e)
        lines.append(
            f'<path class="edge {cls}" d="M{x1:.1f},{y1:.1f} V{mid_y:.1f} '
            f'H{x2:.1f} V{y2:.1f}"/>'
        )

    for pid in active:
        p = persons[pid]
        x, y = pos[pid]
        x += pad
        y += pad
        cls = card_class(p)
        lines.append(f'<rect class="box {cls}" x="{x:.1f}" y="{y:.1f}" '
                     f'width="{box_w}" height="{box_h}" rx="4"/>')
        name = p.label
        if len(name) > 26:
            name = name[:24] + "…"
        lines.append(f'<text class="lbl" x="{x + 10:.1f}" y="{y + 22:.1f}">{svg_escape(name)}</text>')
        yrs = years_line(p)
        if yrs:
            lines.append(
                f'<text class="sub" x="{x + 10:.1f}" y="{y + 40:.1f}">{svg_escape(yrs)}</text>'
            )
        st = p.status
        if st == "гипотеза":
            st_txt = "гипотеза"
        elif p.living == "living":
            st_txt = "семья"
        else:
            st_txt = "single-source"
        lines.append(
            f'<text class="sub" x="{x + 10:.1f}" y="{y + 56:.1f}">{svg_escape(st_txt)} · {pid}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines)


def mermaid_id(pid: str) -> str:
    return pid.replace("-", "_")


def build_mermaid(persons: dict[str, Person], edges: list[Edge], active: set[str]) -> str:
    lines = ["flowchart TB"]
    for pid in sorted(active, key=lambda x: persons[x].gen):
        p = persons[pid]
        yrs = years_line(p)
        node_lbl = p.label.replace('"', "'")
        if yrs:
            node_lbl += f"<br/><small>{yrs}</small>"
        cls = ""
        if p.pid == SUBJECT_ID:
            cls = ":::subject"
        elif p.status == "гипотеза":
            cls = ":::hypothesis"
        lines.append(f'  {mermaid_id(pid)}["{node_lbl}"]{cls}')

    for e in edges:
        if e.rel == REL_PARENT and e.a in active and e.b in active:
            link = "-.->" if e.rel_status == "hypothesis" else "-->"
            lines.append(f"  {mermaid_id(e.a)} {link} {mermaid_id(e.b)}")
        elif e.rel == REL_SPOUSE and e.a in active and e.b in active and e.a < e.b:
            link = "-.-" if e.rel_status == "hypothesis" else "---"
            lines.append(f"  {mermaid_id(e.a)} {link} {mermaid_id(e.b)}")

    lines.append("  classDef subject fill:#f8efed,stroke:#812f34,stroke-width:2px")
    lines.append("  classDef hypothesis stroke-dasharray:5 5,stroke:#725011")
    return "\n".join(lines)


def build_markdown(
    persons: dict[str, Person],
    mermaid: str,
    generated: str,
    active_count: int,
) -> str:
    subject = persons[SUBJECT_ID].label.split("(")[0].strip()
    mermaid_block = mermaid
    return (
        f"# Родословное древо (Антон Витольдович Щербинский)\n\n"
        f"**Обновлено:** {generated} — собрано скриптом "
        f"[`build_family_tree.py`](build_family_tree.py) из реестров "
        f"[`person-register.csv`](person-register.csv) и "
        f"[`relationship-register.csv`](relationship-register.csv).\n\n"
        f"После правок в CSV запустите: `python build_family_tree.py`\n\n"
        f"## Картинка\n\n"
        f"![Родословное древо](family-tree.svg)\n\n"
        f"## Схема (Mermaid)\n\n"
        f"```mermaid\n{mermaid_block}\n```\n\n"
        f"## Отчёт в браузере\n\n"
        f"- [report.html](report.html) — HTML со встроенным SVG (скачать и открыть локально).\n\n"
        f"## Обозначения\n\n"
        f"| Метка | Смысл |\n|---|---|\n"
        f"| Заливка | **{subject}** — центр древа |\n"
        f"| Пунктир | гипотеза или неполные сведения |\n"
        f"| Сплошная линия | связь из реестра (чаще single-source, семья) |\n\n"
        f"На схеме **{active_count}** человек; кандидаты и однофамильцы из реестра "
        f"скрыты. Дубликаты карточек (например P-0018/P-0023) объединены.\n"
    )


def build_report_html(svg: str, generated: str) -> str:
    svg_inner = re.sub(r"<\?xml[^>]*\?>", "", svg)
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Родословное древо — Щербинские</title>
<style>
body {{ margin:0; font:1.05rem/1.65 Georgia,serif; color:#242323; background:#eeeae6; }}
.shell {{ max-width:960px; margin:24px auto; background:#fff; border-top:6px solid #242323; padding:32px 40px 48px; }}
h1 {{ font-size:clamp(1.75rem,4vw,2.5rem); margin:0 0 8px; }}
.meta {{ color:#625d5a; font:.85rem system-ui,sans-serif; margin-bottom:24px; }}
.tree-wrap {{ overflow-x:auto; margin:24px 0; }}
.legend {{ font:.85rem system-ui,sans-serif; color:#625d5a; }}
.legend li {{ margin-bottom:6px; }}
a {{ color:#812f34; }}
</style>
</head>
<body>
<div class="shell">
  <h1>Родословное древо</h1>
  <p class="meta">Антон Витольдович Щербинский и ближайшие предки/потомки · сгенерировано {generated}</p>
  <div class="tree-wrap">{svg_inner}</div>
  <ul class="legend">
    <li>Пунктирная рамка или линия — гипотеза или связь без документа.</li>
    <li>Источник данных: реестры в папке <code>09_Генеалогия</code>. Обновление: <code>python build_family_tree.py</code>.</li>
    <li><a href="Родословное_дерево.md">Родословное_дерево.md</a> на GitHub — та же SVG + Mermaid.</li>
  </ul>
</div>
</body>
</html>
"""


def main() -> None:
    persons = read_persons()
    if SUBJECT_ID not in persons:
        raise SystemExit(f"Нет {SUBJECT_ID} в реестре")
    raw_edges = read_edges(persons)
    canon = build_canonical_map(raw_edges)
    edges = remap_edges(raw_edges, canon)
    active = {canon.get(p, p) for p in reachable(persons, raw_edges, SUBJECT_ID)}
    active.discard(None)
    assign_generations(persons, edges, SUBJECT_ID, active)

    generated = date.today().isoformat()
    svg = build_svg(persons, edges, active)
    mermaid = build_mermaid(persons, edges, active)

    (CASE_DIR / "family-tree.svg").write_text(svg, encoding="utf-8")
    (CASE_DIR / "family-tree.mmd").write_text(mermaid + "\n", encoding="utf-8")
    (CASE_DIR / "Родословное_дерево.md").write_text(
        build_markdown(persons, mermaid, generated, len(active)), encoding="utf-8"
    )
    (CASE_DIR / "report.html").write_text(build_report_html(svg, generated), encoding="utf-8")
    print(f"OK: {len(active)} человек → family-tree.svg, Родословное_дерево.md, report.html")


if __name__ == "__main__":
    main()