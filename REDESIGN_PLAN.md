# Systema Camporum v2: Student Digestibility & Equation Clarity Plan

Target: `systema-qft/index.html` + `systema-qft/assets/` (generated deterministically by `build_systema_qft.py` from `src/*`)
Source: `/plan-design-review` + `/plan-eng-review` on `main` (`71ca835`), calibrated against `systema-qft/DESIGN.md`

Status key: **PROPOSED** = surfaced by review, awaiting owner sign-off. **APPROVED** = confirmed by owner.

## Product Context
- An interactive, step-by-step graduate Quantum Field Theory and Standard Model learning system built on the *Systema Intelligentiae* natural-history architecture: 5 architectural floors, 24 sequenced graduate stops across 7 acts, 10 interactive decoded equations, a 28-node dependency cladogram, 5 live physics simulators, 12 standalone SVG plates, and a live `(+ - - -) / (- + + +)` metric translator.
- Primary v2 goal: make graduate QFT dramatically easier for a student to follow and digest without watering down mathematical truth. Add plain-language orientation descriptions, inline hover/tap glossary popovers, historical context on every topic and subtopic, complete symbol-by-symbol term tables under every equation, and direct clickable reading links (free chapter PDFs, arXiv reviews, Nobel lectures, Wikipedia/PDG).
- Visual reference (**APPROVED**): **Variant A** (Single-Column Guided Spine + Inline Floating Popover + Complete Symbol-by-Symbol Equation Table + Historical Context Callout + Further Reading Pills) in Studio Daylight (`#f6f4ee`) and Midnight Cinema (`#090c15`).

## Approved Mockups

| Screen/Section | Mockup Path | Direction | Notes |
|---|---|---|---|
| Student Lesson & Equation Digest (`#journey` / `#equations`) | `~/.gstack/projects/tuanucsb-systema-qft/designs/student-lesson-digest-20261126/variant-A.png` | Single-column guided spine + inline floating glossary popover + full symbol legend table + historical context strip + direct PDF reading pills | Keep single-column calm reading rhythm; every equation pairs formula + full symbol table; dotted-underline terms open lightweight popovers in place; zero decorative icons on headers. |

## Pass 1: Information Architecture (`4/10 -> 10/10`)

```text
STICKY HEADER (<= 54px, single row on desktop >= 1080px, ~1,370px <= 1,380px container)
+----------------------------------------------------------------------------------+
| Systema Camporum  Overview  Journey(24)  Equations(10)  Tree(28)  5 Labs  Books  |
|                                  [/ Search] [(+ - - -) Eqs] [Grad Proofs] [Theme]|
+----------------------------------------------------------------------------------+

SINGLE-COLUMN GUIDED LESSON SPINE (#journey / Variant A, max-width 880px centered)
+----------------------------------------------------------------------------------+
| Act II · Stop 05 of 24  [Mark Complete]                        [<- Prev] [Next ->]|
| 5. The Feynman Propagator (+i epsilon)                                           |
+----------------------------------------------------------------------------------+
| 1. 30-SECOND STUDENT DIGEST                  [<- Stop 01 Lightcone] [<- Stop 04] |
|    • Two plain-English bullets: what this tool computes & why you need it now.   |
|    (Replaces legacy plain_hook / book_merge cards cleanly — zero duplication.)   |
+----------------------------------------------------------------------------------+
| 2. HISTORICAL CONTEXT (1948-1949 · SHELTER ISLAND & POCONO)                      |
|    • Who hit the wall, what experiment forced their hand, and how they solved it.|
+----------------------------------------------------------------------------------+
| 3. SUBTOPICS & DOTTED-UNDERLINE GLOSSARY POPOVERS                                |
|    • 5.1 Real-axis poles  |  5.2 The +i epsilon shift  |  5.3 Backward positrons |
|    • Dotted terms ("off-shell", "Cauchy residue") open inline floating popovers. |
+----------------------------------------------------------------------------------+
| 4. MASTER EQUATION + "EVERY SYMBOL IN THIS EQUATION" TABLE                       |
|    [ Formula rendered synchronously via local vendored KaTeX in active metric ]  |
|    Symbol   | Name               | Plain Meaning                 | Units | Index |
|    D_F(x-y) | Feynman propagator | Amplitude from y to x         | [E]^2 | Scalar|
|    d^4p/... | 4-momentum measure | Sum over all virtual momenta  | [E]^4 | mu=0..3|
|    ... (100% of symbols in the formula listed — zero mystery letters!)           |
+----------------------------------------------------------------------------------+
| 5. ILLUSTRATION PLATE + COLLAPSIBLE 8-PART BOARD + GRAD PROOF + CHECKPOINT       |
|    <details> Upgraded at Stop 05: [Propagator] · Expand full 8-Part Board        |
|    <details> Grad Proof [(+ - - -) West Coast convention]                        |
+----------------------------------------------------------------------------------+
| 6. FURTHER READING & FREE PDFS                                                   |
|    [Free PDF · Tong Ch.2 p.38 ↗] [Free PDF · Srednicki Ch.8 ↗] [Wiki ↗]          |
+----------------------------------------------------------------------------------+
```

- **P1-1 APPROVED (1A + OV-2):** Restructure every stop in `#journey` (`880px` centered spine) into 6 predictable student beats, cleanly replacing legacy `plain_hook` and `book_merge` fields: (1) 30-Second Student Digest + Prerequisite Chips, (2) Historical Context Banner, (3) Numbered Subtopic Sections (`N.1`, `N.2`, `N.3`) with plain descriptions, mini historical notes, and dotted-underline glossary terms, (4) Master Equation + Complete "Every Symbol in This Equation" Table (`Symbol | Name | Plain Meaning | Units [E]^d | Hidden Indices`) in both `#journey` and `#equations`, (5) Visual Plate + collapsible `<details>` 8-Part Field Board summary + convention-badged Grad Proof + Checkpoint, and (6) Direct Further Reading & Free PDFs Shelf.
- **P1-2 APPROVED (1A + OV-2):** Add a compact `[/ Search]` button in the sticky header that opens a `<dialog id="searchDialog" closedby="any">` command palette (indexing all 24 stops, ~72 subtopics, 10 master equations, ~65 glossary terms, and historical physicists without overflowing the `1,380px` single-row header) plus a 2-sentence student orientation banner ("What you are looking at & what to try first") at the top of all 6 views and all 5 Physics Labs.

## Pass 2: Interaction State Coverage (`2/10 -> 10/10`)

```text
FEATURE                   | LOADING                       | EMPTY                                          | ERROR / OFFLINE                              | SUCCESS                                      | PARTIAL / FOCUSED
--------------------------|-------------------------------|------------------------------------------------|----------------------------------------------|----------------------------------------------|--------------------------------------------
Inline Glossary Popover   | Instant (local JSON, 0ms)     | n/a (only attached to defined glossary keys)   | Fallback position clamps 12px inside screen  | Floating card: plain def + KaTeX + history   | Opening term B auto-closes term A (popover=auto)
Global `/` Search Dialog  | Instant grouped modal (<1ms)  | Warm hint + 4 clickable chips (off-shell,      | n/a (100% local index)                       | Grouped results: Stops / Equations / Terms / | Arrow-key highlight + Enter jumps & highlights
                          |                               | Ward identity, Schwinger, gamma^5)             |                                              | Physicists + A-Z browse tab                  | target section
Equation + Symbol Table   | Synchronous first-paint math  | Never empty: Eq #01 (SM) & Term 1 open on load | Local vendored assets/katex/ works 100%      | Formula + full symbol table visible at once  | #equations: clicking a formula chunk highlights
                          | (vendored KaTeX + defer JS)   |                                                | offline on GitHub Pages & file:// (0 CLS)    |                                              | its row in the symbol table (and vice versa)
Further Reading Links     | Static pills with source tag  | Every stop has >= 3 vetted links (never 0)     | External links open in new tab (noopener)    | Shows type badge: [Free PDF · Ch.8] / [Wiki] | Hover/focus previews exact chapter & why to read
```

- **P2-1 APPROVED (2A + OV-1 + OV-3):** Implement native HTML `popover="auto"` glossary/historical popovers (triggered by click/tap everywhere + 150ms hover open and 120ms hover-bridge close timer into `#glossPopover` on `(hover: hover) and (pointer: fine)` pointers, viewport-clamped within 12px of screen edges, `Esc`-dismissible), two-way highlighting between formula chunks and rows of the full Symbol-by-Symbol Table on `#equations` (via `chunk_idx`), warm zero-result search suggestions, and locally vendored `assets/katex/` + `<script defer src="assets/app.js">` for zero-CLS offline-proof math rendering.

## Pass 3: User Journey & Emotional Arc (`5/10 -> 10/10`)

```text
STEP | HORIZON        | STUDENT DOES                                 | STUDENT FEELS                                  | PLAN SPECIFIES
-----|----------------|----------------------------------------------|------------------------------------------------|--------------------------------------------------------------
1    | 5-sec visceral | Lands on Overview                            | "Finally, a calm map instead of a wall of γ^μ" | 3-Door "Start By Your Goal" strip (From Scratch / Decode an Eq / Labs & Quals)
2    | 30-sec scan    | Opens Stop 05; reads Digest + 1948 History   | Relieved: "Even Feynman had to wrestle w/ this"| 30-sec plain digest + Historical Context box precede equations
3    | 3-min study    | Taps dotted `off-shell` term; scans Eq Table | In control: zero mystery symbols, zero lost tab| Inline popover in place + 100% Symbol Table under every equation
4    | 5-min mastery  | Solves checkpoint; clicks "Mark Completed"   | Momentum & earned confidence                   | LocalStorage checkmark lights up Stop 05 (5 / 24 Completed)
5    | Semester return| Presses `/`, types "ghosts", clicks PDF link | "My go-to QFT companion alongside class"       | Instant `/` dialog + Metric Switch + Srednicki Ch. N / Tong PDF link
```

- **P3-1 APPROVED (3A):** Add an inline 3-Door "Start By Your Goal" strip below the Overview hero (*New to QFT -> Stop 01*, *Stuck on an Equation -> Equation Dissector*, *Hands-On & Exam Prep -> 5 Labs & Sign Traps*), frame every stop and subtopic around the historical human puzzle -> breakthrough arc, and add local `Mark Stop Complete (N / 24)` progress checkmarks on the Journey scrubber + `Resume Stop N` button.

## Pass 4: AI Slop Risk & Design Hard Rules (`6/10 -> 10/10`)

- **P4-1 APPROVED (4A):** Flatten nested `.sec-card > .eq-stage > .cards-3 > .eq-meta-box` stacks into clean hairline-separated sections and flat semantic Symbol Tables (`variant-A.png` single-sheet rhythm).
- **P4-2 APPROVED (4A):** Raise lesson body prose to `16.5px` (`line-height: 1.62`) and secondary table/popover/board prose to a strict `15px` minimum (`12.5px` `JetBrains Mono` reserved strictly for dimensional tags, year pills, and badges).
- **P4-3 APPROVED (4A):** Rewrite noun-pile section headings into plain scannable takeaways ("Why 1-particle waves leak outside the lightcone") and ban all decorative emoji/icons on banners in favor of monospace archival year pills (`1948-1949 · SHELTER ISLAND`).

## Pass 5: Design System Alignment (`6/10 -> 10/10`)

- **P5-1 APPROVED (5A + OV-3):** Tokenize all 4 new v2 primitives and sync canonical counts (`28` tree nodes, `10` equations, `5` labs) in `DESIGN.md` and `src/template_css.py`:
  - **`.gloss-term`:** `<button type="button">` at natural inline line-height with `border-block-end: 1.5px dotted var(--accent)`, `color: var(--ink)`, `cursor: help`, visually distinct from solid-underline external `<a>` links (`color: var(--accent)`, `:visited` in `var(--c-act6)`).
  - **`.hist-callout`:** Warm archival `light-dark()` tokens (`--bg-hist: light-dark(#f8f1df, #1c1912)`, `--border-hist: light-dark(#d8bc7e, #594822)`) with full `1px` border and >= 7:1 body contrast in both themes (zero `border-left: 3px solid`).
  - **`.gloss-popover`:** `max-width: 340px`, `--r-md` (`12px`), `2px solid var(--line-2)`, showing `Term + KaTeX Symbol`, `15px` plain definition, `13.5px` historical 1-liner, and `Stop N ->` jump button.
  - **`.reading-pill`:** Prefixed with `12px` `JetBrains Mono` source badges (`[Free PDF · Ch.8]`, `[arXiv]`, `[Wiki]`, `[Nobel]`, `[PDG]`) and distinct `:visited` state.

## Pass 6: Responsive & Accessibility (`5/10 -> 10/10`)

- **P6-1 APPROVED (6A + OV-3):** On phones (`< 640px`), render active `.gloss-popover` definitions as a docked bottom sheet (`inset: auto 10px 64px 10px`, `44x44px` close button + backdrop tap-dismiss) while keeping inline `.gloss-term` triggers at natural line-height so adjacent wrapped lines never overlap.
- **P6-2 APPROVED (6A):** On `< 768px`, collapse the 24-stop scrubber into a single-row horizontal scroll strip (`scroll-snap-type: inline proximity`) that auto-centers the current stop via `scrollIntoView({ inline: 'center', container: 'nearest' })`, saving ~150px above the fold.
- **P6-3 APPROVED (6A):** On `< 820px`, default `#tree` to Act-grouped keyboard-focusable Concept Cards with a 1-tap `[View Full 980px Cladogram]` toggle; make SVG nodes `<g tabindex="0" role="button">` on desktop; stack Symbol-by-Symbol Equation Tables under `@container (width < 640px)`.
- **P6-4 APPROVED (6A):** Keyboard & AT parity: `/` opens `<dialog id="searchDialog">` and focuses `#searchInput` (`ArrowUp`/`ArrowDown`/`Enter`/`Esc`), `.gloss-term` sets `aria-expanded` and restores focus to the exact word on `Esc`, and `#srAnnouncer` announces stop, equation, and search jumps.

## Pass 7: Unresolved Design Decisions (`2 resolved, 0 deferred`)

- **P7-1 APPROVED (7A + OV-3):** Auto-link **only the first occurrence** of each ~65-term glossary/physicist entry per stop or lab card on prose-only fields (never inside `<summary>`, `.quiz-opt`, or interactive buttons), expose a browsable `A-Z Glossary & Physicists` tab inside `/` Search, cite stable Srednicki chapter numbers (`Ch. N`), and verify all external URLs via `scripts/verify_links.py` (with HTTP 403 publisher bot-block reporting).
- **P7-2 APPROVED (D12 + OV-3 -> Task T7):** Include a dedicated `#printAllEquations` print container populated on `beforeprint` / button click plus `@media print` CSS so `Print All 10 Equations & Symbol Tables` renders all 10 equations and full symbol legends cleanly onto white pages.

## Eng Review Architecture & Code Decisions

```text
  BUILD TIME: python3 build_systema_qft.py
  +-------------------------------------------------------------------------+
  | src/data_glossary.py  src/data_journey_part{1,2}.py  src/data_equations |
  |   SYMBOLS_REGISTRY      24 stops (6-beat spine,        10 decoded eqs   |
  |   (role-scoped keys)     sym_id + row overrides)       (chunk_idx map)  |
  +------------------------------------+------------------------------------+
                                       |
                   +-------------------+-------------------+
                   |                                       |
                   v                                       v
     index.html (~290 KB, deduplicated SVGs)       assets/app.js (deferred)
     +-----------------------------------+         +-----------------------+
     | <link rel=stylesheet katex.css>   |         | Boot after KaTeX      |
     | <script defer katex.min.js>       |         | Build SEARCH_INDEX    |
     | <script defer auto-render.min.js> |         | Render active view    |
     | <script defer assets/app.js>      |         | Mark other 5 dirty    |
     | <script id="sc-data" type=json>   |         +-----------+-----------+
     +-----------------------------------+                     |
                                                               v
  CLIENT RENDER: linkGlossarySafe(proseStr, cardSeenSet) [PROSE FIELDS ONLY]
  +-------------------------------------------------------------------------+
  | 1. Split proseStr on /(\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])/g             |
  |    +-- Math span `\( ... \)` -> esc(token) ONLY (never linked!)         |
  |    +-- Text span -> Unicode lookaround MASTER_GLOSS_RE (`u` flag,       |
  |        longest-phrase-first `(?<![\p{L}\p{N}_])...(?![\p{L}\p{N}_])`)   |
  |        -> first hit per cardSeenSet emits <button class="gloss-term">   |
  +-------------------------------------------------------------------------+
                                       |
                                       v
  TOP-LAYER OVERLAYS (with scoped renderInlineMathIn() on open)
  +----------------------------------+   +----------------------------------+
  | <div id="glossPopover" popover>  |   | <dialog id="searchDialog">       |
  | >=640px: clamp 12px in viewport  |   | `/` shortcut or header button    |
  |  + 120ms hover-bridge timer      |   | Grouped hits + A-Z Glossary tab  |
  | <640px: docked bottom sheet      |   | <dialog id="nodeDialog"> (KaTeX) |
  +----------------------------------+   +----------------------------------+
```

- **E1-1 APPROVED (D4 — Architecture):** Tokenize prose strings on `\( ... \)` and `\[ ... \]` math spans BEFORE running a single-pass longest-phrase-first alternation RegExp (`MASTER_GLOSS_RE`), preventing glossary `<button>` injection inside KaTeX math or nested interactive elements, and drive one reusable `<div id="glossPopover" popover="auto">` singleton positioned via viewport-clamped `getBoundingClientRect()` on desktop (`>= 640px`) to avoid Safari's CSS Anchor Positioning unanchored-center bug.
- **E2-1 APPROVED (D5 — Code Quality / DRY):** Centralize atomic math symbols into `SYMBOLS_REGISTRY` in `src/data_glossary.py` and render every symbol table across `#journey`, `#equations`, and `#printAllEquations` through one shared `renderSymbolTable()` helper in `src/template_js.py`.
- **E3-1 APPROVED (D6 — Test Coverage):** Add a committed two-tier automated test suite (`tests/test_build_and_schema.py` + `tests/e2e_v2.mjs`, Task T8) validating schema completeness, `SYMBOLS_REGISTRY` foreign keys, XML SVGs, strict KaTeX `throwOnError: true`, external link formatting, and desktop/mobile Playwright user flows with `0` console errors.
- **E4-1 APPROVED (D7 — Performance):** Memoize `texHTML(tex, display)` in a `Map` cache, render only the active visible view on boot/metric-flip (marking hidden views dirty in a `Set` until visited), scope `renderInlineMathIn()` strictly to the active container instead of `document.body`, and pre-build a flat lowercase `SEARCH_INDEX` array once on boot for `< 1ms` search filtering.
- **OV-1 APPROVED (D8 — Local Vendored KaTeX & Deferred App Script):** Vendor KaTeX `0.16.11` locally under `assets/katex/` (`katex.min.js`, `katex.min.css`, `auto-render.min.js`, and WOFF2 math fonts) and extract application JS into `<script defer src="assets/app.js">` loaded right after KaTeX, guaranteeing synchronous first-paint equations with zero CDN dependency, zero layout shift (CLS), and zero custom fallback parser complexity.
- **OV-2 APPROVED (D9 — Header Width & Stop Scroll Budget):** Use a compact `[/ Search]` header button opening `<dialog id="searchDialog" closedby="any">` so the sticky header stays on a single `<= 54px` row on `>= 1080px` screens, replace legacy `plain_hook`/`book_merge` cards cleanly with the 6-beat spine, and wrap the 8-Part Field Board in a collapsible `<details>` disclosure summarizing which slots upgraded at Stop `N`.
- **OV-3 APPROVED (D10 — Role-Scoped Symbols, Unicode Boundaries, Dialog/Print Math & SVG Dedup):** Use role-scoped keys in `SYMBOLS_REGISTRY` (`sym-ieps`, `sym-dimreg-eps`, `sym-pol-eps`, `sym-levi-eps`, etc.) with per-equation `{dim, indices, plain, metric_note}` overrides; scope two-way chunk-to-row highlighting to `#equations` via `chunk_idx`; run `linkGlossarySafe()` strictly on prose fields using Unicode lookarounds `(?<![\p{L}\p{N}_])...(?![\p{L}\p{N}_])` (`u` flag), natural line-height inline triggers, and a `120ms` hover bridge into `#glossPopover`; call `renderInlineMathIn()` on `#glossPopover` and `#nodeDialog` open; mount `#printAllEquations` on `beforeprint`/print-button click; deduplicate the 12 SVGs so they are not serialized twice (~140 KB saved); label header Metric Switch as `(+ - - -) Equations` + badge Grad Proofs; and consolidate stop-schema authoring into a single task (`T3`).

### Inline ASCII Diagram Comment Targets
Embed concise ASCII pipeline/state diagrams as code comments in:
1. `build_systema_qft.py` — build-time data assembly (`src/data_*` -> `#sc-data` JSON + deduplicated `#svg-plate-store` + `assets/app.js`).
2. `src/data_glossary.py` — role-scoped `SYMBOLS_REGISTRY` resolution order (`registry default -> per-row override -> active West/East metric`).
3. `src/template_js.py` — `linkGlossarySafe()` math-split + Unicode lookaround pipeline and `#glossPopover` hover-bridge / viewport-clamping state machine.

## Test Coverage Diagram

```text
CODE PATHS                                                       USER FLOWS
[+] build_systema_qft.py & src/data_*                            [+] Onboarding & Guided Lesson (#overview -> #journey)
  |-- validate_schema_and_fks()                                    |-- [★★★ TESTED] [->E2E] 3-Door goal click -> Stop 01 6-beat spine
  |   |-- [★★★ TESTED] 24 stops + 10 eqs + ~65 glossary entries    |-- [★★★ TESTED] [->E2E] Prereq chip jump + Mark Complete localStorage
  |   +-- [★★★ TESTED] Missing/typo sym_id FK raises build error   +-- [★★★ TESTED] [->E2E] Collapsible 8-Part Board + Grad Proof badge
  |-- validate_all_katex_strict()                                [+] Inline Glossary Popover (Desktop & 375x812 Mobile)
  |   |-- [★★★ TESTED] West + East + overrides (throwOnError:true) |-- [★★★ TESTED] [->E2E] First-occurrence-only dotted button per card
  |   +-- [★★★ TESTED] Malformed LaTeX fails test_build_and_schema |-- [★★★ TESTED] [->E2E] Hover bridge (120ms) + click + Esc focus restore
  +-- deduplicate_svg_plates()                                     |-- [★★★ TESTED] [->E2E] Right-edge clamp (>=12px) on 1440x900
      +-- [★★★ TESTED] 12 XML-valid SVGs stored once (0 dup JSON)  +-- [★★★ TESTED] [->E2E] <640px docked bottom sheet + close button

[+] assets/app.js (generated from src/template_js.py)            [+] Equations, Metric Switch, Search & Print
  |-- linkGlossarySafe(proseStr, cardSeenSet)                      |-- [★★★ TESTED] [->E2E] #equations chunk <-> symbol row 2-way highlight
  |   |-- [★★★ TESTED] Math spans \(...\) / \[...\] untouched      |-- [★★★ TESTED] [->E2E] Metric toggle flips active view + marks dirty
  |   |-- [★★★ TESTED] Unicode boundaries (+i\epsilon, g_{\mu\nu}) |-- [★★★ TESTED] [->E2E] `/` opens #searchDialog, 0-hit chips, A-Z tab
  |   +-- [★★★ TESTED] Never runs inside <summary> or .quiz-opt    |-- [★★★ TESTED] [->E2E] #nodeDialog & #glossPopover render KaTeX on open
  |-- renderSymbolTable(rows, metric, interactiveChunks)           |-- [★★★ TESTED] [->E2E] <820px accessible Tree cards + keyboard Enter
  |   +-- [★★★ TESTED] Role-scoped lookup + row override merge     +-- [★★★ TESTED] [->E2E] beforeprint/Print button mounts all 10 equations
  +-- dirtyViews lazy render + texHTML Map cache
      +-- [★★★ TESTED] Hidden views skip DOM rebuild until visited

COVERAGE: 18/18 planned paths & flows covered in Task T8 (tests/test_build_and_schema.py + tests/e2e_v2.mjs)
QUALITY: ★★★:18  |  CRITICAL GAPS: 0
```

Legend: `★★★` behavior + edge + error | `[->E2E]` Playwright integration assertion (`tests/e2e_v2.mjs`)

## Failure Modes

| Codepath / Component | Realistic Failure Mode | Test Covers It? | Error Handling Exists? | User Impact if Triggered |
|---|---|---|---|---|
| `SYMBOLS_REGISTRY` lookup (`renderSymbolTable`) | Author writes a typo `sym_id` on Stop 17 or Eq 06 | YES (`test_build_and_schema.py` FK check) | YES (build fails loud; JS renders `[missing: id]` guard instead of crashing) | Caught at build time; never silent blank table |
| `linkGlossarySafe()` prose tokenizer | Glossary term substring (`loop`, `pole`, `trace`) appears inside `\( ... \)` LaTeX or adjacent to `\epsilon` | YES (unit + Playwright DOM check inside `.katex`) | YES (math-span split skips `\( ... \)`/`\[ ... \]` completely; Unicode lookarounds) | Zero corrupted equations or nested `<button>` tags |
| `#glossPopover` desktop positioning | Term sits near right or bottom viewport edge, clipping popover off-screen | YES (`e2e_v2.mjs` bounding-box assertion) | YES (`Math.min/max` clamps `left`/`top` `12px` inside `innerWidth`/`innerHeight`) | Card stays readable inside viewport |
| Local KaTeX asset loading (`assets/katex/`) | Student opens site offline or corporate firewall blocks third-party CDNs | YES (`e2e_v2.mjs` external-network block check) | YES (100% self-hosted relative `assets/katex/*` + graceful `textContent` fallback in `texHTML`) | Crisp math renders offline with `0` network errors |
| `localStorage` progress & theme persistence | Safari Private Browsing or strict iframe blocks `localStorage.setItem` | YES (`e2e_v2.mjs` storage-disabled check) | YES (`try / catch` wrapper falls back to in-memory `Set`) | Checkmarks work for session without uncaught exceptions |
| `#printAllEquations` cheat-sheet print | Student presses `Cmd+P` while viewing Eq #01 (only 1 equation mounted in live stage) | YES (`e2e_v2.mjs` print trigger check) | YES (`beforeprint` + button click synchronously populates `#printAllEquations` with all 10 equations) | All 10 equations + symbol tables print cleanly |
| External reading URLs (`scripts/verify_links.py`) | Publisher (`aps.org` / `sciencedirect.com`) returns HTTP `403` to automated `HEAD` requests or URL 404s | YES (`scripts/verify_links.py` + URL schema check) | YES (`GET` fallback with browser UA; `404/5xx` fail hard, `403` logged as bot-protected warning) | Zero dead links shipped |

**Critical gaps flagged:** `0` (every failure mode has both automated test coverage and explicit runtime/build handling).

## NOT in scope
- **User accounts or cloud sync:** Progress checkmarks (`Completed N / 24`) persist locally in `localStorage` so the site stays 100% static and zero-backend on GitHub Pages.
- **Replacing the 12 standalone vector plates:** Existing `plates/*.svg` illustrations stay; v2 deduplicates their in-page storage and upgrades the pedagogical prose, equation tables, tooltips, history, search, and layout around them.
- **Full multi-language translation:** Keep English as the single canonical graduate QFT edition so mathematical terminology maps 1-to-1 onto English QFT textbooks.
- **Dual-metric templating of the ~96 Grad Proof prose steps:** Deferred to `TODOS.md` (`P2`, Decision `D11`); v2 labels the Metric Switch `(+ - - -) Equations` and badges Grad Proof drawers explicitly with `(+ - - -) West Coast convention`.
- **CI/CD package registry publishing:** Distribution remains direct static deployment of committed `index.html` + `assets/` + `plates/` to GitHub Pages on `main`.

## What already exists
- `DESIGN.md` and `src/template_css.py`: `Fraunces` + `Plus Jakarta Sans` + `JetBrains Mono`, 7 semantic act colors + `--c-crisis`, and `light-dark()` + `<meta name="color-scheme">` theme persistence — **reused and extended** with v2 tokens (`--bg-hist`, `.gloss-term`, `.gloss-popover`, `.reading-pill`).
- `src/template_js.py`: Live West `(+ - - -)` vs East `(- + + +)` metric switch, directional view transitions, `<dialog closedby="any">` with Safari backdrop fallback, and all 5 physics simulator engines — **reused and extended** with `Map`-cached `texHTML()`, dirty-view lazy rendering, `#searchDialog`, and `#glossPopover`.
- `build_systema_qft.py` + `src/svg_plates.py`: Deterministic zero-dependency Python static builder and 12 SVG vector plates — **reused and upgraded** to emit `assets/app.js` and deduplicate inline SVG storage.

## TODOS.md Updates

Approved in `D11` (`11A`) to write to `systema-qft/TODOS.md` during Task `T1`:

```markdown
# TODOS

## Pedagogy & Conventions

### Dual-Metric (`+ - - -` / `- + + +`) Templating for Grad Proof Drawers & Checkpoint Solutions

**What:** Add `{{m:west_tex|east_tex}}` inline metric-switch tokens to all ~96 Grad Proof derivation steps and 24 Checkpoint solution explanations in `src/data_journey_part1.py` and `src/data_journey_part2.py`.

**Why:** Lets Srednicki and Weinberg (`- + + +`) readers follow every intermediate denominator (`-p^2 - m^2 + i\epsilon`) and Wick-rotation sign inside Grad Proofs without mentally flipping signs from West Coast `(+ - - -)`.

**Context:** In v2, the header Metric Switch updates all 24 Stop Master Equations, all 10 Decoded Master Equations, and all `SYMBOLS_REGISTRY` tables, while Grad Proof drawers carry an explicit `(+ - - -) West Coast convention` badge so students are never misled. `src/template_js.py` already tracks `state.metric` (`west` vs `east`). Adding a small `resolveMetricTokens(str, state.metric)` pass before KaTeX rendering allows prose strings to embed `{{m:p^2 - m^2|-p^2 - m^2}}` cleanly. Start with Stops 01-12 in `src/data_journey_part1.py` where propagator and loop-integral signs appear most heavily.

**Effort:** M (human: ~4h / CC: ~15m)
**Priority:** P2
**Depends on:** v2 `SYMBOLS_REGISTRY` (`T2`) and consolidated 24-stop v2 schema (`T3`)
```

## Worktree Parallelization Strategy

### 1. Dependency Table (Module / Directory Level)

| Step | Modules Touched | Depends On |
|---|---|---|
| `T1` Build, Vendored KaTeX & Design System | `build_systema_qft.py`, `assets/katex/`, `src/svg_plates.py`, `src/template_css.py`, `src/template_app.py`, `DESIGN.md`, `TODOS.md` | — |
| `T2` Glossary & Role-Scoped `SYMBOLS_REGISTRY` | `src/data_glossary.py`, `src/template_js.py`, `src/template_app.py` | `T1` |
| `T3` Consolidated 24-Stop v2 Content Spine | `src/data_journey_part1.py`, `src/data_journey_part2.py` | `T2` (`SYMBOLS_REGISTRY` keys) |
| `T4` Master Equations Tables & Link Verifier | `src/data_equations.py`, `scripts/verify_links.py`, `src/template_js.py` | `T2` (`SYMBOLS_REGISTRY` keys) |
| `T5` Search `<dialog>`, Lazy Views & Progress | `src/data_overview.py`, `src/template_app.py`, `src/template_js.py` | `T2` |
| `T6` Mobile Sheet, 1-Row Scrubber & Accessible Tree | `src/template_css.py`, `src/template_js.py` | `T1`, `T5` |
| `T7` Printable 10-Equation Cheat-Sheet | `src/template_app.py`, `src/template_css.py`, `src/template_js.py` | `T4`, `T6` |
| `T8` Automated Python + Playwright Test Suite | `tests/` | `T1`–`T7` |

### 2. Parallel Lanes
- **Foundation (`Sequential`):** `T1 -> T2` (establishes local `assets/katex/`, build pipeline, CSS tokens, and canonical `SYMBOLS_REGISTRY` + glossary IDs).
- **Lane A (`Content Data — Independent`):** `T3` (`src/data_journey_part1.py`, `src/data_journey_part2.py`).
- **Lane B (`Equations Data & Link Script — Mostly Independent`):** `T4` data & `scripts/verify_links.py` (`src/data_equations.py`, `scripts/`).
- **Lane C (`UI Shell, Search, Responsive & Print — Sequential on shared template_*`):** `T5 -> T6 -> T7` (`src/data_overview.py`, `src/template_app.py`, `src/template_css.py`, `src/template_js.py`).
- **Verification Gate (`Sequential`):** `T8` (`tests/test_build_and_schema.py`, `tests/e2e_v2.mjs`).

### 3. Execution Order
Run `T1 -> T2` first to lock `SYMBOLS_REGISTRY` keys and build plumbing. Then launch **Lane A** (`T3` stop content), **Lane B** (`T4` equation data + link verifier), and **Lane C** (`T5 -> T6 -> T7` interactive UI/CSS/print) in parallel worktrees (or parallel subagents on disjoint files). Merge Lanes A + B + C, rebuild `index.html` + `assets/app.js`, and run **Gate `T8`**.

### 4. Conflict Flags
- `T4` (chunk-to-row highlight handler) and **Lane C** (`T5`/`T6`/`T7`) both touch `src/template_js.py` — keep `T4`'s JS listener inside **Lane C** so **Lane B** edits only `src/data_equations.py` and `scripts/verify_links.py` with zero merge conflicts.

## Implementation Tasks
Synthesized from `/plan-design-review` and `/plan-eng-review`. Each task derives from an approved finding above. Tick each checkbox as it ships.

- [x] **T1 (P1, human: ~2.5h / CC: ~10m)** — Build, Local KaTeX & Design Tokens — Vendor KaTeX `0.16.11` locally into `assets/katex/`, split deferred `assets/app.js` in `build_systema_qft.py`, deduplicate the 12 SVGs (~140 KB saved), write `TODOS.md`, and sync `DESIGN.md` counts (`28` tree nodes, `10` equations, `5` labs) + v2 CSS tokens (`--bg-hist`, `16.5px`/`15px` prose floor, `.gloss-term`, `.gloss-popover`, `.reading-pill`)
  - Surfaced by: Outside Voice OV-1 (`D8`), OV-3 (`D10`), TODOS `D11`, and Design Pass 4/5 (`P4-1..P5-1`)
  - Files: `build_systema_qft.py`, `assets/katex/`, `src/svg_plates.py`, `src/template_css.py`, `src/template_app.py`, `DESIGN.md`, `TODOS.md`
  - Verify: `python3 build_systema_qft.py` emits `index.html` + `assets/app.js`; offline load renders KaTeX with `0` network requests and `>= 4.5:1` theme contrast
- [x] **T2 (P1, human: ~4h / CC: ~18m)** — Glossary & Role-Scoped `SYMBOLS_REGISTRY` — Create `src/data_glossary.py` with role-scoped `SYMBOLS_REGISTRY` (`sym-ieps`, `sym-dimreg-eps`, `sym-pol-eps`, etc.) + ~65 QFT terms/physicists, prose-only math-splitting Unicode auto-linker (`linkGlossarySafe`), shared `renderSymbolTable()`, and singleton `<div id="glossPopover" popover="auto">` (150ms hover open, 120ms hover bridge, tap/click everywhere, `Esc` focus restore, viewport clamping, and `renderInlineMathIn()` on `#glossPopover` & `#nodeDialog` open)
  - Surfaced by: Architecture `E1-1` (`D4`), Code Quality `E2-1` (`D5`), and Outside Voice `OV-3` (`D10`)
  - Files: `src/data_glossary.py`, `src/template_js.py`, `src/template_app.py`
  - Verify: First-occurrence-only dotted triggers on prose fields; zero `<button>` tags inside `.katex`, `<summary>`, or `.quiz-opt`; hover bridge and `Esc` focus return work cleanly
- [x] **T3 (P1, human: ~9h / CC: ~35m)** — Consolidated 24-Stop v2 Content Spine — Upgrade all 24 stops in `src/data_journey_part1.py` and `src/data_journey_part2.py` in a single pass: replace `plain_hook`/`book_merge` with 30-Second Digest + Prerequisite chips, archival Historical Context box, 2-3 numbered Subtopics with mini-history, complete `SYMBOLS_REGISTRY` Equation Table (with per-stop overrides), collapsible `<details>` 8-Part Field Board summary, `(+ - - -) West Coast` Grad Proof badge, and 3-5 vetted `Ch. N` / PDF / arXiv / Wiki reading pills
  - Surfaced by: Outside Voice `OV-2` (`D9`), `OV-3` (`D10`), and Design Pass 1/3 (`P1-1`, `P3-1`)
  - Files: `src/data_journey_part1.py`, `src/data_journey_part2.py`
  - Verify: Schema check confirms all 24 stops have non-empty digest, prereqs, history, `>= 2` subtopics, valid `sym_id` rows, and `>= 3` reading links
- [x] **T4 (P1, human: ~4h / CC: ~15m)** — Master Equations Symbol Tables & Link Verifier — Add 100% complete `SYMBOLS_REGISTRY` tables with `chunk_idx` two-way chunk-to-row highlighting and 3-5 curated reading pills to all 10 Master Equations in `src/data_equations.py`, plus `scripts/verify_links.py` (with HTTP 403 publisher bot-protection handling)
  - Surfaced by: Code Quality `E2-1` (`D5`), Outside Voice `OV-3` (`D10`), and Design Pass 1/7 (`P1-1`, `P7-1`)
  - Files: `src/data_equations.py`, `src/template_js.py`, `scripts/verify_links.py`
  - Verify: Clicking any `.eq-chunk` highlights matching symbol rows (and vice versa); `python3 scripts/verify_links.py` passes with `0` dead `404/5xx` URLs
- [x] **T5 (P1, human: ~4h / CC: ~15m)** — Command-Palette Search `<dialog>`, Lazy Views & Progress — Add compact `[/ Search]` header button opening `<dialog id="searchDialog" closedby="any">` (pre-built `SEARCH_INDEX`, grouped hits, warm 0-result suggestion chips, and `A-Z Glossary & Physicists` tab), 3-Door Overview strip, 2-sentence orientation banners on all 6 views and 5 Labs, dirty-set lazy view rendering + `texHTML` `Map` cache, and `localStorage` `Completed N / 24` checkmarks
  - Surfaced by: Performance `E4-1` (`D7`), Outside Voice `OV-2` (`D9`), and Design Pass 1/2/3 (`P1-2`, `P2-1`, `P3-1`)
  - Files: `src/template_app.py`, `src/template_js.py`, `src/data_overview.py`
  - Verify: Header stays single-row `<= 54px` at `>= 1080px`; pressing `/` filters in `< 5ms`; `"zzz"` shows 4 suggestion chips; `Completed N / 24` persists across reload
- [x] **T6 (P1, human: ~4h / CC: ~15m)** — Mobile Bottom-Sheet, 1-Row Scrubber & Accessible Tree — Dock `.gloss-popover` as a bottom sheet on `< 640px`, collapse the 24-stop scrubber into a 1-row auto-centering scroll strip on `< 768px`, default `#tree` on `< 820px` to Act-grouped keyboard-accessible cards (with full SVG toggle and `<g tabindex="0" role="button">` on desktop), and stack Symbol Tables via `@container (width < 640px)`
  - Surfaced by: Design Pass 6 (`P6-1..P6-4`) and Outside Voice `OV-3` (`D10`)
  - Files: `src/template_css.py`, `src/template_js.py`
  - Verify: At `375x812`, Stop title sits above the fold, `scrollWidth <= innerWidth`, bottom-sheet popover opens/closes cleanly, and `Tab`/`Enter` reaches all 28 `#tree` nodes
- [x] **T7 (P2, human: ~1.5h / CC: ~6m)** — Pre-Rendered Printable 10-Equation Cheat-Sheet — Add `#printAllEquations` container populated with all 10 Master Equations + full Symbol Tables on `beforeprint` and `Print All 10 Equations & Symbol Tables` button click, styled via `@media print`
  - Surfaced by: Design `D12` (`P7-2`) and Outside Voice `OV-3` (`D10`)
  - Files: `src/template_app.py`, `src/template_css.py`, `src/template_js.py`
  - Verify: Triggering print mounts all 10 equations + symbol legends in `#printAllEquations` with chrome/nav hidden under `@media print`
- [x] **T8 (P1, human: ~3.5h / CC: ~15m)** — Two-Tier Automated Build, Schema, KaTeX & Playwright E2E Suite — Create `tests/test_build_and_schema.py` (schema, `SYMBOLS_REGISTRY` FK integrity, XML SVGs, strict KaTeX `throwOnError: true` across West/East/overrides, URL format) and `tests/e2e_v2.mjs` (desktop `1440x900` + mobile `375x812` Playwright tests covering all 9 flows, math-span tokenizer safety, offline KaTeX, print mount, and `0` console errors)
  - Surfaced by: Test Review `E3-1` (`D6`) and Outside Voice `OV-3` (`D10`)
  - Files: `tests/test_build_and_schema.py`, `tests/e2e_v2.mjs`
  - Verify: `python3 -m unittest tests/test_build_and_schema.py` and `node tests/e2e_v2.mjs` both exit `0`

## Design Review Completion Summary

```text
  +====================================================================+
  |         DESIGN PLAN REVIEW — COMPLETION SUMMARY                    |
  +====================================================================+
  | System Audit         | DESIGN.md present; UI scope: all 6 views    |
  | Step 0               | 5/10 initial; all 7 passes + mockups run    |
  | Pass 1  (Info Arch)  |  4/10 -> 10/10 after fixes                  |
  | Pass 2  (States)     |  2/10 -> 10/10 after fixes                  |
  | Pass 3  (Journey)    |  5/10 -> 10/10 after fixes                  |
  | Pass 4  (AI Slop)    |  6/10 -> 10/10 after fixes                  |
  | Pass 5  (Design Sys) |  6/10 -> 10/10 after fixes                  |
  | Pass 6  (Responsive) |  5/10 -> 10/10 after fixes                  |
  | Pass 7  (Decisions)  | 2 resolved (P7-1, P7-2), 0 deferred         |
  +--------------------------------------------------------------------+
  | NOT in scope         | written (5 items)                           |
  | What already exists  | written                                     |
  | TODOS.md updates     | 1 promoted to T7, 1 tracked in TODOS.md     |
  | Approved Mockups     | 3 generated, 1 approved (Variant A)         |
  | Decisions made       | 8 design + 8 eng/outside-voice decisions    |
  | Decisions deferred   | 0                                           |
  | Overall design score | 5/10 -> 10/10                               |
  +====================================================================+
```

## Eng Review Completion Summary

- **Step 0: Scope Challenge** — Scope accepted as-is (`FULL_REVIEW` mode across all 8 v2 tasks)
- **Architecture Review:** `1` issue found & resolved (`E1-1`: math-splitting prose tokenizer + singleton viewport-clamped `popover="auto"`)
- **Code Quality Review:** `1` issue found & resolved (`E2-1`: canonical role-scoped `SYMBOLS_REGISTRY` + shared `renderSymbolTable()`)
- **Test Review:** Coverage diagram + test plan artifact produced, `1` suite gap identified & resolved (`E3-1`: two-tier Python + Playwright test suite `T8`)
- **Performance Review:** `1` issue found & resolved (`E4-1`: `texHTML` `Map` cache + dirty-view lazy rendering + scoped `renderInlineMathIn` + flat `SEARCH_INDEX`)
- **Outside Voice:** Ran (`claude` independent subagent) — `3` cross-model tensions surfaced & all `3` resolved (`OV-1` local vendored KaTeX + deferred `assets/app.js`, `OV-2` compact `[/ Search]` `<dialog>` + collapsible 8-Part Board, `OV-3` role-scoped symbol overrides + Unicode boundaries + dialog/print KaTeX + ~140 KB SVG dedup)
- **NOT in scope:** Written (`5` items)
- **What already exists:** Written
- **TODOS.md updates:** `1` item proposed & approved (`D11`: `P2` Dual-Metric Templating for Grad Proof Drawers & Checkpoint Solutions)
- **Failure modes:** `0` critical gaps flagged (`7/7` new codepaths covered by tests + explicit error handling)
- **Parallelization:** `3` parallel lanes after `T1 -> T2` foundation (`Lane A` Stop Content, `Lane B` Equations Data & Link Script, `Lane C` UI/Search/Responsive/Print), followed by `T8` verification gate
- **Lake Score:** `7/7` completeness-scored recommendations chose the complete `10/10` option

### Unresolved Decisions
None.

## GSTACK REVIEW REPORT

| Review | Trigger | Why | Runs | Status | Findings |
|--------|---------|-----|------|--------|----------|
| CEO Review | `/plan-ceo-review` | Scope & strategy | 0 | — | — |
| Codex Review | `/codex review` | Independent 2nd opinion | 1 | issues_found | 3 cross-model tensions surfaced (claude subagent), 3/3 resolved in plan |
| Eng Review | `/plan-eng-review` | Architecture & tests (required) | 1 | clean | 7 issues (4 review + 3 outside-voice), 0 critical gaps, FULL_REVIEW |
| Design Review | `/plan-design-review` | UI/UX gaps | 1 | clean | score: 5/10 -> 10/10, 8 decisions |
| DX Review | `/plan-devex-review` | Developer experience gaps | 0 | — | — |

- **CROSS-MODEL:** Independent outside-voice subagent challenged CDN fallback math, sticky-header width, symbol overloading (`\epsilon`, `\mu`, `\Pi`), prose-only Unicode regex boundaries, dialog/print math rendering, and duplicate SVG serialization; all 3 tension groups were approved by the owner (`D8`, `D9`, `D10`) and folded into `T1`–`T8`.
- **VERDICT:** DESIGN + ENG CLEARED — ready to implement

NO UNRESOLVED DECISIONS
