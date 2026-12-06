# Systema Camporum · Graduate Quantum Field Theory & The Standard Model

**Live Interactive Edition:** https://tuanucsb.github.io/systema-qft/

**Systema Camporum** (*System of Fields*) applies the natural-history architecture and step-by-step learning system of *Systema Intelligentiae* to graduate-level Quantum Field Theory and the Standard Model—synthesizing the strongest pedagogical chapters from **David Tong**, **Matthew D. Schwartz**, **Mark Srednicki**, **Peskin & Schroeder**, **Steven Weinberg**, and **Timo Weigand**.

## v2 Highlights

- **Variant A 6-Beat Student Lesson Spine (`Journey`, 24 Stops)**: Every stop opens with a **30-Second Student Digest**, clickable **Prerequisite Chips**, an archival **Historical Context Callout**, **3 Numbered Subtopics** (`72` total) with mini historical notes, a complete **Every Symbol in This Equation** legend, a collapsible **8-Part Field Board**, a convention-badged **Grad Proof** drawer, a worked **Checkpoint**, and **Further Reading & Free PDFs** pills.
- **Inline Dotted-Underline Glossary & Physicist Popovers (`66` Entries)**: Hover or tap any dotted-underline QFT term or historical physicist to open an in-place top-layer popover (`popover="auto"`, docked bottom sheet on `< 640px`) with formula, plain definition, historical origin, and 1-click lesson jump.
- **Complete Symbol-by-Symbol Equation Tables & 2-Page Print Cheat-Sheet (`Equations`, 10 Master Equations)**: Powered by a role-scoped `SYMBOLS_REGISTRY`, with two-way highlighting between colored formula chunks and symbol rows plus a 1-click printable 10-equation reference sheet.
- **Command-Palette `/` Search & `A–Z` Glossary Dialog**: Instant keyboard-driven search across all stops, subtopics, equations, concepts, and physicists, plus `Completed: N / 24` local progress tracking.
- **100% Self-Hosted Local KaTeX (`assets/katex/`) & Live Metric Switch**: Synchronous zero-CLS math rendering offline and online, with live translation between West Coast `(+ − − −)` and East Coast `(− + + +)` conventions.
- **28-Node Dependency Cladogram (`Tree`), 5 Live Simulators (`5 Labs`) & 12 Vector Plates (`plates/*.svg`)**: Includes accessible Act-grouped Concept Cards on narrow screens (`< 820px`).

## Build & Verify Locally

```bash
python3 build_systema_qft.py
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 scripts/verify_links.py
node tests/e2e_v2.mjs
```
