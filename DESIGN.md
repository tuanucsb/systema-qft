# Systema Camporum — Design System & Pedagogical Architecture (`DESIGN.md`)

**Systema Camporum** (*System of Fields: Graduate Quantum Field Theory & The Standard Model*) applies the natural-history architecture and learning principles of **Systema Intelligentiae** and **Systema Ratio** to build a step-by-step graduate QFT learning system synthesizing the strongest pedagogical insights of six canonical texts:
1. **David Tong** — *Lectures on QFT*, *Gauge Theory*, & *The Standard Model* (Cambridge Part III, free PDFs): physical intuition, geometric clarity, clean derivations.
2. **Matthew D. Schwartz** — *Quantum Field Theory and the Standard Model*: modern Wilsonian Effective Field Theory (EFT) viewpoint, physical spin-1 redundancy motivation, collider observables, precision QED/QCD/EW.
3. **Mark Srednicki** — *Quantum Field Theory* (UCSB official prepublication draft, free PDF): modular **Spin-0 → Spin-1/2 → Spin-1** progression, functional path integrals, \(\overline{\text{MS}}\) loop mechanics.
4. **Michael E. Peskin & Daniel V. Schroeder** — *An Introduction to Quantum Field Theory*: calculation craftsmanship, Dirac trace technology, Feynman diagram rules, Callan–Symanzik RG, Yang–Mills quantization.
5. **Steven Weinberg** — *The Quantum Theory of Fields (Vols. 1–2)*: inevitability of quantum fields from Poincaré representations \(ISO(1,3)\), cluster decomposition, causality, and little-group spin/helicity structure.
6. **Timo Weigand** — *Quantum Field Theory I + II* (Heidelberg Lecture Notes): mathematical precision bridging canonical operator methods, LSZ reduction, and electroweak symmetry breaking.

---

## 1. Seven *Systema Intelligentiae* Principles Adapted for Graduate QFT

1. **Intuition First, Grad Proof & Derivation on Demand**: Every stop opens with a **30-Second Student Digest**, **Prerequisite Chips**, and an archival **Historical Context Banner** (*who hit the wall, what experiment forced their hand, and how they solved it*), followed by numbered subtopics, complete symbol tables, and a 1-click **Grad Derivation Mode (`Grad Proofs`)** with explicit convention badges.
2. **One Picture That Repeats (The 8-Part Field Spec-Board)**: Every field theory across all 24 stops tracks the **same 8-Part Field Board** (`dof` Field & Spin, `sym` Symmetry Group, `lag` Action & Lagrangian, `prop` Propagator, `vert` Vertices & Couplings, `rg` Loops & RG Flow, `vac` Vacuum & Phases, `obs` Experimental Observable), summarized in a 1-click collapsible disclosure showing which slots upgraded at Stop `N`.
3. **Everything Rests on Something Older (28-Node Dependency Tree)**: Interactive cladogram across 7 Acts × 8 Board Lanes where every QFT concept links backward (`rests_on`) and forward (`powers`), paired with keyboard-accessible Act-grouped Concept Cards on narrow screens (`< 820px`).
4. **Complete Symbol-by-Symbol Equation Tables + Live Metric Signature Switch**: Every master equation across all 24 stops and all 10 Decoded Equations pairs its formula with a 100% complete **Every Symbol in This Equation** legend (`Symbol | Name | Plain Meaning | Units [E]^d | Hidden Indices`) powered by a role-scoped `SYMBOLS_REGISTRY`. In the Equation Dissector (`#equations`), clicking any colored formula chunk highlights its matching symbol row (and vice versa). A global **Metric Switch** toggles formulas and symbol tables live between **West Coast `(+ − − −)`** (Schwartz, Tong, Peskin, Weigand) and **East Coast `(− + + +)`** (Srednicki, Weinberg).
5. **One Spine**: 5 Architectural Floors on Overview → 24 Sequenced Grad Stops across 7 Acts (`880px` Variant A Guided Spine) → 10 Master Decoded Equations (with 2-page Printable Cheat-Sheet) → 28-Node Dependency Cladogram → 5 Live Interactive Physics Simulators → 12 Standalone Vector Plates.
6. **Colour Carries Meaning**: Each Act and equation role owns one WCAG-compliant semantic color across Light (`#f6f4ee`) and Dark (`#090c15`) Studio themes; crimson (`--c-crisis`) marks theoretical breakdowns (acausality, negative-norm ghosts, UV/IR divergences, gauge anomalies).
7. **Empirical Honesty & Vetted Further Reading**: Every stop and master equation links directly to free chapter PDFs (Tong, Srednicki `Ch. N`, Weigand), arXiv reviews, Nobel lectures, PDG tables, and Wikipedia.

---

## 2. Semantic Color, v2 Primitives & Typography System

| Domain / Act | Token | Light Hex | Dark Hex | Meaning |
|---|---|---|---|---|
| Theoretical Crisis / Trap | `--c-crisis` | `#c81e3a` | `#ff6b84` | Causality leaks, ghosts, anomalies, sign traps |
| Archival History Surface | `--bg-hist` / `--border-hist` | `#f8f1df` / `#d8bc7e` | `#1c1912` / `#594822` | Historical puzzle & breakthrough callout banners |
| Act I · Spacetime & Symmetry | `--c-act1` | `#155e75` | `#38bdf8` | Poincaré group, Noether currents, action principle |
| Act II · Spin-0 & Path Integrals | `--c-act2` | `#0f766e` | `#2dd4bf` | Scalar oscillators, \(i\epsilon\) poles, \(\mathcal{Z}[J]\) |
| Act III · Perturbation & S-Matrix | `--c-act3` | `#b45309` | `#fbbf24` | Wick's theorem, LSZ amputation, \(d\sigma/d\Omega\) |
| Act IV · Spin-1/2 Fermions | `--c-act4` | `#4338ca` | `#818cf8` | Weyl/Dirac spinors, Pauli statistics, traces |
| Act V · Spin-1 & QED | `--c-act5` | `#1d4ed8` | `#60a5fa` | Gauge redundancy, Ward identities, QED scattering |
| Act VI · Loops, RG & EFT | `--c-act6` | `#7e22ce` | `#c084fc` | DimReg, counterterms, Wilsonian EFT, \(\beta(g)\) |
| Act VII · Yang–Mills & SM | `--c-act7` | `#be185d` | `#f472b6` | QCD, ghosts, Higgs SSB, EW mixing, anomalies, CKM |

### v2 Student Digestibility Primitives
- **`.gloss-term`:** Inline `<button type="button">` at natural line-height with `border-block-end: 1.5px dotted var(--accent)` and `cursor: help`, auto-linked on first occurrence per card across prose-only fields.
- **`.gloss-popover`:** Singleton `<div id="glossPopover" popover="auto">` (`max-width: 340px` floating card clamped `12px` inside desktop viewports; docked bottom sheet on `< 640px`) displaying `Term + KaTeX Symbol`, `15px` plain definition, historical 1-liner, and `Stop N ->` jump button.
- **`.hist-callout`:** Full `1px` archival border (`--bg-hist`, `--border-hist`, zero `border-left: 3px` stripe) paired with monospace year/location pills (`1948-1949 · SHELTER ISLAND`).
- **`.reading-pill`:** Clickable external resource chip prefixed with a `12px` `JetBrains Mono` source badge (`[Free PDF · Ch.8]`, `[arXiv]`, `[Nobel]`, `[PDG]`, `[Wiki]`) and distinct `:visited` styling.

### Typography & Self-Hosted Math
- **Display**: `Fraunces` (`600..900`, optical size `9..144`)
- **Lesson Body Prose**: `Plus Jakarta Sans` (`16.5px`, `line-height: 1.62`, `tabular-nums`)
- **Secondary Prose (Symbol Tables, Popovers, Subtopics, Board)**: `15px` strict minimum
- **Code, Dimensions, Year Pills & Badges**: `JetBrains Mono` (`500/700`, `12px–12.5px`)
- **Mathematics**: Self-hosted local `KaTeX` (`0.16.11` in `assets/katex/`) paired with `<script defer src="assets/app.js">` for synchronous, offline-proof first-paint rendering with zero layout shift.
