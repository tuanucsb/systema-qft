#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds Systema Camporum v2: deterministic static HTML, deferred assets/app.js, favicon.svg, .nojekyll & 12 SVG plates.

ASCII Build Pipeline:
  src/data_overview.py       src/data_glossary.py       src/data_journey_part{1,2}.py
  (Acts, Floors, Guides)     (SYMBOLS_REGISTRY, 66      (24 Stops, 6-Beat Spine,
                              Glossary/Physicist Terms)  72 Subtopics, Reading Pills)
            \                            |                           /
             +---------------------------+--------------------------+
                                         |
                                         v
                         validate_build_data() [FK & Schema Gate]
                                         |
                     +-------------------+-------------------+
                     |                                       |
                     v                                       v
       index.html (deduplicated SVGs,            assets/app.js (loaded with
       local assets/katex/ CSS+JS)               <script defer> after KaTeX)
"""
from pathlib import Path
from src.data_overview import (
    ACTS,
    BOARD_LANES,
    FIVE_FLOORS,
    LAB_GUIDES,
    MIRROR_TRAPS,
    SPEC_COMPARISON_ROWS,
    SIX_THREADS,
    THREE_DOORS,
    VIEW_GUIDES,
)
from src.data_glossary import GLOSSARY_TERMS, SYMBOLS_REGISTRY
from src.data_journey import JOURNEY_STOPS
from src.data_equations import MASTER_EQUATIONS
from src.data_tree_and_how import BOOKS_COMPENDIUM, EMPIRICAL_LEDGER, MYTHS_AND_TRAPS, TREE_NODES
from src.svg_plates import build_plates
from src.template_app import render_app
from src.template_js import APP_JS

ROOT = Path(__file__).resolve().parent

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="14" fill="#121726"/>
  <polygon points="28,12 12,50 44,50" fill="#192036" stroke="#eff3fc" stroke-width="2.5"/>
  <line x1="35" y1="24" x2="54" y2="15" stroke="#38bdf8" stroke-width="3" stroke-linecap="round"/>
  <line x1="37" y1="29" x2="54" y2="24" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/>
  <line x1="39" y1="34" x2="54" y2="33" stroke="#fbbf24" stroke-width="3" stroke-linecap="round"/>
  <line x1="41" y1="39" x2="54" y2="42" stroke="#818cf8" stroke-width="3" stroke-linecap="round"/>
  <line x1="42" y1="44" x2="54" y2="51" stroke="#f472b6" stroke-width="3" stroke-linecap="round"/>
</svg>
"""


def validate_build_data():
    if len(JOURNEY_STOPS) != 24:
        raise ValueError(f"Expected 24 Journey stops, got {len(JOURNEY_STOPS)}")
    if len(MASTER_EQUATIONS) != 10:
        raise ValueError(f"Expected 10 Master Equations, got {len(MASTER_EQUATIONS)}")
    if len(TREE_NODES) != 28:
        raise ValueError(f"Expected 28 Tree nodes, got {len(TREE_NODES)}")
    if len(GLOSSARY_TERMS) < 60:
        raise ValueError(f"Expected >= 60 Glossary terms, got {len(GLOSSARY_TERMS)}")

    stop_ids = {s["id"] for s in JOURNEY_STOPS}
    for s in JOURNEY_STOPS:
        if len(s.get("digest", [])) < 2:
            raise ValueError(f"{s['id']} missing 2-bullet digest")
        hist = s.get("history", {})
        if not hist.get("era") or not hist.get("headline") or not hist.get("story"):
            raise ValueError(f"{s['id']} missing archival history fields")
        if len(s.get("subtopics", [])) < 2:
            raise ValueError(f"{s['id']} needs >= 2 subtopics")
        if len(s.get("symbol_rows", [])) < 3:
            raise ValueError(f"{s['id']} needs >= 3 symbol_rows")
        if len(s.get("readings", [])) < 3:
            raise ValueError(f"{s['id']} needs >= 3 readings")
        for pr in s.get("prereqs", []):
            if pr["stop"] not in stop_ids:
                raise ValueError(f"{s['id']} has unknown prereq stop {pr['stop']}")
        for row in s["symbol_rows"]:
            if row["sym_id"] not in SYMBOLS_REGISTRY:
                raise ValueError(f"{s['id']} references unknown sym_id '{row['sym_id']}'")

    for eq in MASTER_EQUATIONS:
        if len(eq.get("symbol_rows", [])) < 3:
            raise ValueError(f"{eq['id']} needs >= 3 symbol_rows")
        if len(eq.get("readings", [])) < 3:
            raise ValueError(f"{eq['id']} needs >= 3 readings")
        for row in eq["symbol_rows"]:
            if row["sym_id"] not in SYMBOLS_REGISTRY:
                raise ValueError(f"{eq['id']} references unknown sym_id '{row['sym_id']}'")
            cidx = row.get("chunk_idx")
            if cidx is not None and not (0 <= cidx < len(eq["chunks"])):
                raise ValueError(f"{eq['id']} row {row['sym_id']} has out-of-range chunk_idx {cidx}")

    for gt in GLOSSARY_TERMS:
        if gt["stop"] not in stop_ids:
            raise ValueError(f"Glossary entry {gt['id']} references unknown stop {gt['stop']}")


def main():
    validate_build_data()

    plates_inline = build_plates(standalone=False)
    plates_print = build_plates(standalone=True)

    out_plates = ROOT / "plates"
    out_plates.mkdir(parents=True, exist_ok=True)
    for p in plates_print:
        (out_plates / f'{p["slug"]}.svg').write_text(p["svg"], encoding="utf-8")

    out_assets = ROOT / "assets"
    out_assets.mkdir(parents=True, exist_ok=True)
    app_js_text = APP_JS.lstrip("\n")
    (out_assets / "app.js").write_text(app_js_text, encoding="utf-8")

    html_doc = render_app(
        ACTS,
        BOARD_LANES,
        FIVE_FLOORS,
        MIRROR_TRAPS,
        SPEC_COMPARISON_ROWS,
        SIX_THREADS,
        THREE_DOORS,
        VIEW_GUIDES,
        LAB_GUIDES,
        SYMBOLS_REGISTRY,
        GLOSSARY_TERMS,
        JOURNEY_STOPS,
        MASTER_EQUATIONS,
        TREE_NODES,
        MYTHS_AND_TRAPS,
        EMPIRICAL_LEDGER,
        BOOKS_COMPENDIUM,
        plates_inline,
    )
    (ROOT / "index.html").write_text(html_doc, encoding="utf-8")
    (ROOT / "favicon.svg").write_text(FAVICON_SVG, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(
        f"Built {ROOT / 'index.html'} ({len(html_doc):,} bytes), "
        f"assets/app.js ({len(app_js_text):,} bytes), favicon.svg, .nojekyll, "
        f"and {len(plates_print)} standalone SVG plates."
    )


if __name__ == "__main__":
    main()
