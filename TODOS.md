# TODOS

## Pedagogy & Conventions

### Dual-Metric (`+ - - -` / `- + + +`) Templating for Grad Proof Drawers & Checkpoint Solutions

**What:** Add `{{m:west_tex|east_tex}}` inline metric-switch tokens to all ~96 Grad Proof derivation steps and 24 Checkpoint solution explanations in `src/data_journey_part1.py` and `src/data_journey_part2.py`.

**Why:** Lets Srednicki and Weinberg (`- + + +`) readers follow every intermediate denominator (`-p^2 - m^2 + i\epsilon`) and Wick-rotation sign inside Grad Proofs without mentally flipping signs from West Coast `(+ - - -)`.

**Context:** In v2, the header Metric Switch updates all 24 Stop Master Equations, all 10 Decoded Master Equations, and all `SYMBOLS_REGISTRY` tables, while Grad Proof drawers carry an explicit `(+ - - -) West Coast convention` badge so students are never misled. `src/template_js.py` already tracks `state.metric` (`west` vs `east`). Adding a small `resolveMetricTokens(str, state.metric)` pass before KaTeX rendering allows prose strings to embed `{{m:p^2 - m^2|-p^2 - m^2}}` cleanly. Start with Stops 01-12 in `src/data_journey_part1.py` where propagator and loop-integral signs appear most heavily.

**Effort:** M
**Priority:** P2
**Depends on:** v2 `SYMBOLS_REGISTRY` (`T2`) and consolidated 24-stop v2 schema (`T3`)

## Completed
