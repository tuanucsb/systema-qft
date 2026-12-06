# -*- coding: utf-8 -*-
"""Kinetic Editorial CSS for Systema Camporum v2 (Variant A Guided Lesson Spine, Glossary Popover, Complete Symbol Tables, Command-Palette Search & Print Cheat-Sheet)."""

APP_CSS = r"""
:root {
  color-scheme: light dark;
  --target-size: 44px;

  --bg-light: #f6f4ee;
  --bg-dark: #090c15;
  --surface-light: #ffffff;
  --surface-dark: #121726;
  --surface-2-light: #eeeae0;
  --surface-2-dark: #192036;
  --surface-3-light: #e2dccf;
  --surface-3-dark: #232c48;

  --bg-hist-l: #f8f1df;
  --bg-hist-d: #1c1912;
  --border-hist-l: #d8bc7e;
  --border-hist-d: #6b5628;
  --ink-hist-l: #201a0e;
  --ink-hist-d: #f5ebd4;

  --ink-light: #11141c;
  --ink-dark: #eff3fc;
  --ink-2-light: #303846;
  --ink-2-dark: #cad3ee;
  --ink-3-light: #50596b;
  --ink-3-dark: #9aa7cb;

  --line-light: #d5cfc2;
  --line-dark: #283152;
  --line-2-light: #b3aa99;
  --line-2-dark: #3e4b7a;

  --accent-light: #0b726b;
  --accent-dark: #2ee6c5;
  --accent-ink-light: #ffffff;
  --accent-ink-dark: #04241e;

  --c-crisis-l: #c81e3a;  --c-crisis-d: #ff6b84;
  --c-act1-l: #155e75;    --c-act1-d: #38bdf8;
  --c-act2-l: #0f766e;    --c-act2-d: #2dd4bf;
  --c-act3-l: #a15207;    --c-act3-d: #fbbf24;
  --c-act4-l: #4338ca;    --c-act4-d: #818cf8;
  --c-act5-l: #1d4ed8;    --c-act5-d: #60a5fa;
  --c-act6-l: #7e22ce;    --c-act6-d: #c084fc;
  --c-act7-l: #be185d;    --c-act7-d: #f472b6;

  /* Fallback tokens before light-dark() */
  --bg: var(--bg-light);
  --surface: var(--surface-light);
  --surface-2: var(--surface-2-light);
  --surface-3: var(--surface-3-light);
  --bg-hist: var(--bg-hist-l);
  --border-hist: var(--border-hist-l);
  --ink-hist: var(--ink-hist-l);
  --ink: var(--ink-light);
  --ink-2: var(--ink-2-light);
  --ink-3: var(--ink-3-light);
  --line: var(--line-light);
  --line-2: var(--line-2-light);
  --accent: var(--accent-light);
  --accent-ink: var(--accent-ink-light);
  --c-crisis: var(--c-crisis-l);
  --c-act1: var(--c-act1-l);
  --c-act2: var(--c-act2-l);
  --c-act3: var(--c-act3-l);
  --c-act4: var(--c-act4-l);
  --c-act5: var(--c-act5-l);
  --c-act6: var(--c-act6-l);
  --c-act7: var(--c-act7-l);
  --scrollbar-thumb: #6f6a5e;
  --scrollbar-track: #ece7dc;

  @media (prefers-color-scheme: dark) {
    --bg: var(--bg-dark);
    --surface: var(--surface-dark);
    --surface-2: var(--surface-2-dark);
    --surface-3: var(--surface-3-dark);
    --bg-hist: var(--bg-hist-d);
    --border-hist: var(--border-hist-d);
    --ink-hist: var(--ink-hist-d);
    --ink: var(--ink-dark);
    --ink-2: var(--ink-2-dark);
    --ink-3: var(--ink-3-dark);
    --line: var(--line-dark);
    --line-2: var(--line-2-dark);
    --accent: var(--accent-dark);
    --accent-ink: var(--accent-ink-dark);
    --c-crisis: var(--c-crisis-d);
    --c-act1: var(--c-act1-d);
    --c-act2: var(--c-act2-d);
    --c-act3: var(--c-act3-d);
    --c-act4: var(--c-act4-d);
    --c-act5: var(--c-act5-d);
    --c-act6: var(--c-act6-d);
    --c-act7: var(--c-act7-d);
    --scrollbar-thumb: #7580b0;
    --scrollbar-track: #101526;
  }

  &:has(> head > meta[name="color-scheme"][content="dark"]) {
    color-scheme: dark;
    --bg: var(--bg-dark);
    --surface: var(--surface-dark);
    --surface-2: var(--surface-2-dark);
    --surface-3: var(--surface-3-dark);
    --bg-hist: var(--bg-hist-d);
    --border-hist: var(--border-hist-d);
    --ink-hist: var(--ink-hist-d);
    --ink: var(--ink-dark);
    --ink-2: var(--ink-2-dark);
    --ink-3: var(--ink-3-dark);
    --line: var(--line-dark);
    --line-2: var(--line-2-dark);
    --accent: var(--accent-dark);
    --accent-ink: var(--accent-ink-dark);
    --c-crisis: var(--c-crisis-d);
    --c-act1: var(--c-act1-d);
    --c-act2: var(--c-act2-d);
    --c-act3: var(--c-act3-d);
    --c-act4: var(--c-act4-d);
    --c-act5: var(--c-act5-d);
    --c-act6: var(--c-act6-d);
    --c-act7: var(--c-act7-d);
    --scrollbar-thumb: #7580b0;
    --scrollbar-track: #101526;
  }

  &:has(> head > meta[name="color-scheme"][content="light"]) {
    color-scheme: light;
    --bg: var(--bg-light);
    --surface: var(--surface-light);
    --surface-2: var(--surface-2-light);
    --surface-3: var(--surface-3-light);
    --bg-hist: var(--bg-hist-l);
    --border-hist: var(--border-hist-l);
    --ink-hist: var(--ink-hist-l);
    --ink: var(--ink-light);
    --ink-2: var(--ink-2-light);
    --ink-3: var(--ink-3-light);
    --line: var(--line-light);
    --line-2: var(--line-2-light);
    --accent: var(--accent-light);
    --accent-ink: var(--accent-ink-light);
    --c-crisis: var(--c-crisis-l);
    --c-act1: var(--c-act1-l);
    --c-act2: var(--c-act2-l);
    --c-act3: var(--c-act3-l);
    --c-act4: var(--c-act4-l);
    --c-act5: var(--c-act5-l);
    --c-act6: var(--c-act6-l);
    --c-act7: var(--c-act7-l);
    --scrollbar-thumb: #6f6a5e;
    --scrollbar-track: #ece7dc;
  }

  @supports (color: light-dark(white, black)) {
    --bg: light-dark(var(--bg-light), var(--bg-dark));
    --surface: light-dark(var(--surface-light), var(--surface-dark));
    --surface-2: light-dark(var(--surface-2-light), var(--surface-2-dark));
    --surface-3: light-dark(var(--surface-3-light), var(--surface-3-dark));
    --bg-hist: light-dark(var(--bg-hist-l), var(--bg-hist-d));
    --border-hist: light-dark(var(--border-hist-l), var(--border-hist-d));
    --ink-hist: light-dark(var(--ink-hist-l), var(--ink-hist-d));
    --ink: light-dark(var(--ink-light), var(--ink-dark));
    --ink-2: light-dark(var(--ink-2-light), var(--ink-2-dark));
    --ink-3: light-dark(var(--ink-3-light), var(--ink-3-dark));
    --line: light-dark(var(--line-light), var(--line-dark));
    --line-2: light-dark(var(--line-2-light), var(--line-2-dark));
    --accent: light-dark(var(--accent-light), var(--accent-dark));
    --accent-ink: light-dark(var(--accent-ink-light), var(--accent-ink-dark));
    --c-crisis: light-dark(var(--c-crisis-l), var(--c-crisis-d));
    --c-act1: light-dark(var(--c-act1-l), var(--c-act1-d));
    --c-act2: light-dark(var(--c-act2-l), var(--c-act2-d));
    --c-act3: light-dark(var(--c-act3-l), var(--c-act3-d));
    --c-act4: light-dark(var(--c-act4-l), var(--c-act4-d));
    --c-act5: light-dark(var(--c-act5-l), var(--c-act5-d));
    --c-act6: light-dark(var(--c-act6-l), var(--c-act6-d));
    --c-act7: light-dark(var(--c-act7-l), var(--c-act7-d));
    --scrollbar-thumb: light-dark(#6f6a5e, #7580b0);
    --scrollbar-track: light-dark(#ece7dc, #101526);
  }

  accent-color: var(--accent);
  scrollbar-color: var(--scrollbar-thumb) var(--scrollbar-track);

  --display: 'Fraunces', Georgia, serif;
  --body: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  --mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;

  --r-sm: 8px;
  --r-md: 12px;
  --r-lg: 16px;
}

@supports not (scrollbar-color: auto) {
  ::-webkit-scrollbar { width: 10px; height: 10px; }
  ::-webkit-scrollbar-thumb { background: var(--scrollbar-thumb); border-radius: 999px; }
  ::-webkit-scrollbar-track { background: var(--scrollbar-track); }
}

/* Directional View Transitions */
@keyframes slide-to-left { to { transform: translateX(-36px); opacity: 0; } }
@keyframes slide-from-right { from { transform: translateX(36px); opacity: 0; } }
@keyframes slide-to-right { to { transform: translateX(36px); opacity: 0; } }
@keyframes slide-from-left { from { transform: translateX(-36px); opacity: 0; } }

::view-transition-group(root) {
  animation: 0.28s cubic-bezier(0.22, 1, 0.36, 1) both;
}
html:active-view-transition-type(forward)::view-transition-old(root) { animation-name: slide-to-left; }
html:active-view-transition-type(forward)::view-transition-new(root) { animation-name: slide-from-right; }
html:active-view-transition-type(backward)::view-transition-old(root) { animation-name: slide-to-right; }
html:active-view-transition-type(backward)::view-transition-new(root) { animation-name: slide-from-left; }

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(root) { animation: none !important; }
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}

*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }

body {
  margin: 0;
  background-color: var(--bg);
  background-image: radial-gradient(var(--line) 0.85px, transparent 0.85px);
  background-size: 24px 24px;
  color: var(--ink);
  font-family: var(--body);
  font-size: 16.5px;
  line-height: 1.62;
  font-variant-numeric: tabular-nums;
  padding-block-end: 84px;
}

h1, h2, h3, h4 {
  font-family: var(--display);
  line-height: 1.18;
  margin-block: 0 0.45em;
  text-wrap: balance;
}
p { margin-block: 0 0.85em; text-wrap: pretty; }
a { color: var(--accent); text-underline-offset: 3px; }
a:visited { color: var(--c-act6); }

.visually-hidden {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0;
}
.skip-link:focus {
  position: fixed; inset-block-start: 10px; inset-inline-start: 10px; z-index: 9999;
  width: auto; height: auto; clip: auto; padding: 10px 16px;
  background: var(--accent); color: var(--accent-ink); border-radius: var(--r-sm); font-weight: 700;
}

:focus-visible {
  outline: 2.5px solid var(--accent);
  outline-offset: 2px;
}

/* Sticky Header (<= 54px single row on desktop >= 1080px) */
.site-head {
  position: sticky;
  inset-block-start: 0;
  z-index: 100;
  background: color-mix(in srgb, var(--surface) 92%, transparent);
  backdrop-filter: blur(10px);
  border-block-end: 1.5px solid var(--line);
}
.head-wrap {
  max-inline-size: 1380px;
  margin-inline: auto;
  padding: 6px 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  flex-wrap: nowrap;
}
.brand {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
  color: var(--ink) !important;
  font-family: var(--display);
  font-weight: 800;
  font-size: 18px;
  white-space: nowrap;
  flex-shrink: 0;
}
.brand-mark {
  display: inline-grid;
  grid-template-columns: repeat(7, 3.5px);
  gap: 2px;
  block-size: 20px;
  align-items: stretch;
}
.brand-mark i { display: block; border-radius: 2px; }
.brand-sub {
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  color: var(--ink-3);
  padding-inline-start: 7px;
  border-inline-start: 1px solid var(--line);
}

.site-nav {
  display: flex;
  align-items: center;
  gap: 2px;
  overflow-x: auto;
  scrollbar-width: none;
}
.site-nav::-webkit-scrollbar { display: none; }
.nav-link {
  position: relative;
  min-block-size: 38px;
  padding: 5px 10px;
  border: 1px solid transparent;
  border-radius: var(--r-sm);
  background: transparent;
  color: var(--ink-2);
  font-family: var(--body);
  font-size: 13.5px;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
  display: inline-flex;
  align-items: center;
  gap: 5px;
}
.nav-link:hover { background: var(--surface-2); color: var(--ink); }
.nav-link[aria-current="page"] {
  color: var(--ink);
  background: var(--surface-2);
  border-color: var(--line-2);
}
.nav-link[aria-current="page"]::after {
  content: "";
  position: absolute;
  inset: auto 8px 3px;
  border-block-end: 2.5px solid var(--accent);
}
.nav-count {
  font-family: var(--mono);
  font-size: 12px;
  padding: 1px 5px;
  border-radius: 999px;
  background: var(--surface-3);
  color: var(--ink-2);
}

.head-tools {
  display: flex;
  align-items: center;
  gap: 5px;
  flex-wrap: nowrap;
  flex-shrink: 0;
}

.tool-pill {
  min-block-size: 38px;
  padding: 6px 10px;
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line-2);
  background: var(--surface);
  color: var(--ink);
  font-family: var(--body);
  font-size: 12.5px;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 5px;
  white-space: nowrap;
  text-decoration: none;
  transition: transform 0.12s ease, border-color 0.15s ease;
}
.tool-pill:hover { border-color: var(--accent); }
.tool-pill:active { transform: translateY(1px); }
.tool-pill[aria-pressed="true"] {
  background: color-mix(in srgb, var(--accent) 16%, var(--surface));
  border-color: var(--accent);
}
.kbd-chip {
  font-family: var(--mono);
  font-size: 12px;
  padding: 0 5px;
  border-radius: 4px;
  background: var(--surface-2);
  border: 1px solid var(--line-2);
  color: var(--ink-2);
}

.btn-primary {
  min-block-size: var(--target-size);
  padding: 10px 18px;
  border-radius: var(--r-md);
  border: 2px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink) !important;
  font-family: var(--body);
  font-size: 15px;
  font-weight: 800;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
}
.btn-ghost {
  min-block-size: var(--target-size);
  padding: 10px 16px;
  border-radius: var(--r-md);
  border: 1.5px solid var(--line-2);
  background: var(--surface);
  color: var(--ink) !important;
  font-family: var(--body);
  font-size: 15px;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
}
.btn-ghost:hover { border-color: var(--accent); }

.wrap {
  max-inline-size: 1320px;
  margin-inline: auto;
  padding: 24px 18px 40px;
}

.eyebrow {
  display: block;
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.03em;
  color: var(--accent);
  margin-block-end: 6px;
}

.sec-card {
  background: var(--surface);
  border: 1.5px solid var(--line);
  border-radius: var(--r-lg);
  padding: 24px;
  margin-block-end: 24px;
  box-shadow: 0 10px 28px -12px rgba(0, 0, 0, 0.12);
}

.pill-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 999px;
  background: var(--surface-2);
  border: 1px solid var(--line);
  margin-block-end: 8px;
}

/* Student Orientation Banner & 3-Door Goal Strip */
.orient-banner {
  padding: 13px 16px;
  border-radius: var(--r-md);
  background: var(--surface);
  border: 1px solid var(--line-2);
  color: var(--ink-2);
  font-size: 15.5px;
  line-height: 1.55;
  margin-block-end: 18px;
}
.orient-banner strong { color: var(--ink); }

.goal-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  margin-block-end: 24px;
}
.goal-door {
  text-align: start;
  padding: 18px;
  border-radius: var(--r-md);
  border: 1.5px solid var(--line-2);
  background: var(--surface);
  color: var(--ink);
  cursor: pointer;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  transition: border-color 0.15s ease, transform 0.12s ease;
}
.goal-door:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
}
.goal-door p {
  font-size: 15px;
  color: var(--ink-2);
  margin: 0;
}

.hero-grid {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 28px;
  align-items: center;
  margin-block-end: 22px;
}
.hero-title {
  font-size: clamp(2.1rem, 4.2vw, 3.35rem);
  font-weight: 850;
  margin-block-end: 10px;
}
.hero-accent {
  color: var(--accent);
  font-style: italic;
}
.spectrum-bar {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 4px;
  block-size: 5px;
  max-inline-size: 420px;
  margin-block-end: 14px;
}
.spectrum-bar span { border-radius: 999px; display: block; }
.lede {
  font-size: 17px;
  color: var(--ink-2);
  max-inline-size: 66ch;
}
.edition-ledger {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 12px;
  font-size: 15px;
  color: var(--ink-2);
  padding: 10px 14px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--r-md);
  margin-block-end: 16px;
}
.cta-row { display: flex; flex-wrap: wrap; gap: 10px; }

.plate-svg-wrap svg {
  display: block;
  inline-size: 100%;
  block-size: auto;
  border-radius: var(--r-md);
  border: 1px solid var(--line);
}

/* 5-Floor Building (column-reverse ground-up) */
.floors-building {
  display: flex;
  flex-direction: column-reverse;
  gap: 8px;
  margin-block: 16px;
}
.floor-btn {
  display: grid;
  grid-template-columns: 8px 1fr auto;
  gap: 14px;
  align-items: center;
  text-align: start;
  padding: 14px 16px;
  border-radius: var(--r-md);
  border: 1.5px solid var(--line);
  background: var(--surface-2);
  color: var(--ink);
  cursor: pointer;
  min-block-size: 62px;
  transition: border-color 0.15s ease, background 0.15s ease;
}
.floor-btn .floor-bar {
  align-self: stretch;
  border-radius: 4px;
  background: var(--fc);
}
.floor-btn[aria-pressed="true"] {
  background: color-mix(in srgb, var(--fc) 11%, var(--surface));
  border-color: var(--fc);
  box-shadow: inset 0 -2.5px 0 var(--fc);
}
.floor-detail {
  padding: 20px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1.5px solid var(--line-2);
  font-size: 15.5px;
}

/* Cold-Open Mirror Traps */
.mirror-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
  margin-block-start: 16px;
}
.trap-quiz-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 18px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1.5px solid var(--line);
  gap: 12px;
}
.quiz-choices { display: grid; gap: 8px; }
.quiz-opt {
  text-align: start;
  padding: 10px 12px;
  min-block-size: var(--target-size);
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line-2);
  background: var(--surface);
  color: var(--ink);
  font-family: var(--body);
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
}
.quiz-opt:hover { border-color: var(--accent); }
.quiz-reveal {
  padding: 12px;
  border-radius: var(--r-sm);
  background: var(--surface);
  border: 1px solid var(--line-2);
  font-size: 15px;
}

/* Journey Act Rail, Stop Scrubber & Variant A 880px Guided Spine */
.act-rail {
  display: grid;
  grid-template-columns: repeat(7, minmax(125px, 1fr));
  gap: 6px;
  overflow-x: auto;
  margin-block-end: 12px;
}
.act-pill {
  padding: 8px 10px;
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line);
  background: var(--surface);
  color: var(--ink);
  text-align: start;
  cursor: pointer;
  min-block-size: var(--target-size);
}
.act-pill[aria-pressed="true"] {
  border-color: var(--ac);
  background: color-mix(in srgb, var(--ac) 12%, var(--surface));
  box-shadow: inset 0 -3px 0 var(--ac);
}

.scrubber-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  margin-block-end: 8px;
}
.stop-scrubber {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  margin-block-end: 18px;
}
.stop-dot {
  position: relative;
  min-inline-size: 40px;
  min-block-size: 40px;
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line);
  background: var(--surface);
  color: var(--ink-2);
  font-family: var(--mono);
  font-size: 12.5px;
  font-weight: 700;
  cursor: pointer;
  flex-shrink: 0;
}
.stop-dot.is-crisis { border-color: color-mix(in srgb, var(--c-crisis) 55%, var(--line)); }
.stop-dot.is-done {
  border-color: var(--c-act2);
  background: color-mix(in srgb, var(--c-act2) 14%, var(--surface));
  color: var(--ink);
}
.stop-dot.is-done::after {
  content: "";
  position: absolute;
  inset-block-start: 3px;
  inset-inline-end: 3px;
  inline-size: 6px;
  block-size: 6px;
  border-radius: 999px;
  background: var(--c-act2);
}
.stop-dot[aria-current="step"] {
  background: var(--sc);
  color: #fff;
  border-color: var(--sc);
}

/* Variant A Single-Column Guided Lesson Spine (880px centered) */
.lesson-spine {
  max-inline-size: 880px;
  margin-inline: auto;
  background: var(--surface);
  border: 1.5px solid var(--line);
  border-radius: var(--r-lg);
  padding: clamp(20px, 3.5vw, 38px);
  box-shadow: 0 12px 32px -14px rgba(0, 0, 0, 0.14);
}
.lesson-beat {
  padding-block: 22px;
  border-block-start: 1px solid var(--line);
}
.lesson-beat:first-of-type {
  padding-block-start: 16px;
}
.beat-label {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--ink-3);
  margin-block-end: 10px;
}

.digest-list {
  margin: 0;
  padding-inline-start: 20px;
  font-size: 16.5px;
  line-height: 1.62;
  color: var(--ink);
}
.digest-list li { margin-block-end: 8px; }
.prereq-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-block-start: 12px;
}

/* Archival Historical Context Callout (Pass 4 & Pass 5: full 1px border, zero left-stripe) */
.hist-callout {
  padding: 18px 20px;
  border-radius: var(--r-md);
  background: var(--bg-hist);
  border: 1px solid var(--border-hist);
  color: var(--ink-hist);
}
.hist-year-pill {
  display: inline-block;
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.03em;
  padding: 2px 8px;
  border-radius: 6px;
  border: 1px solid var(--border-hist);
  background: color-mix(in srgb, var(--surface) 55%, var(--bg-hist));
  color: var(--ink-hist);
  margin-block-end: 8px;
}
.hist-callout h3 {
  font-size: 19px;
  margin-block-end: 6px;
  color: var(--ink-hist);
}
.hist-callout p {
  font-size: 15.5px;
  line-height: 1.6;
  margin: 0;
  color: var(--ink-hist);
}

/* Subtopic Sections */
.subtopics-stack {
  display: grid;
  gap: 18px;
}
.subtopic-card {
  padding: 16px 18px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1px solid var(--line);
}
.subtopic-card h4 {
  font-size: 18px;
  margin-block-end: 6px;
}
.subtopic-card p {
  font-size: 16.5px;
  line-height: 1.62;
  margin-block-end: 8px;
}
.subtopic-hist {
  font-size: 15px;
  color: var(--ink-2);
  padding-block-start: 8px;
  border-block-start: 1px dashed var(--line-2);
  margin: 0 !important;
}

/* Dotted-Underline Inline Glossary Trigger & Singleton Top-Layer Popover */
.gloss-term {
  appearance: none;
  display: inline;
  padding: 0 1px;
  margin: 0;
  border: 0;
  border-block-end: 1.5px dotted var(--accent);
  background: transparent;
  color: var(--ink);
  font: inherit;
  line-height: inherit;
  cursor: help;
  border-radius: 2px;
  transition: background-color 0.12s ease;
}
.gloss-term:hover,
.gloss-term[aria-expanded="true"] {
  background: color-mix(in srgb, var(--accent) 15%, transparent);
}

@supports not selector(:popover-open) {
  [popover]:not(.\:popover-open) {
    display: none;
  }
}

.gloss-popover {
  position: fixed;
  inset: auto;
  margin: 0;
  inline-size: min(340px, calc(100vw - 24px));
  max-inline-size: 340px;
  padding: 16px;
  border-radius: var(--r-md);
  border: 2px solid var(--line-2);
  background: var(--surface);
  color: var(--ink);
  box-shadow: 0 18px 44px rgba(0, 0, 0, 0.28);
  z-index: 950;
}
.gloss-popover:is(:popover-open, .\:popover-open),
.gloss-popover.is-fallback-open {
  display: block;
}
.gloss-pop-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-block-end: 8px;
}
.gloss-pop-body {
  font-size: 15px;
  line-height: 1.55;
  color: var(--ink);
  margin-block-end: 8px;
}
.gloss-pop-hist {
  font-size: 15px;
  line-height: 1.5;
  color: var(--ink-2);
  padding-block-start: 8px;
  border-block-start: 1px solid var(--line);
  margin-block-end: 10px;
}
.gloss-close-mob {
  min-inline-size: 36px;
  min-block-size: 36px;
  padding: 4px 8px;
}

/* Complete Symbol-by-Symbol Equation Table */
.eq-formula-display {
  padding: 16px 18px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1.5px solid var(--line-2);
  overflow-x: auto;
  margin-block-end: 12px;
}
.sym-table-wrap {
  container-type: inline-size;
  max-inline-size: 100%;
  overflow-x: auto;
  border: 1px solid var(--line-2);
  border-radius: var(--r-md);
  background: var(--surface);
  margin-block-start: 12px;
}
.sym-table {
  inline-size: 100%;
  border-collapse: collapse;
  font-size: 15px;
}
.sym-table caption {
  text-align: start;
  padding: 10px 14px;
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.03em;
  text-transform: uppercase;
  color: var(--ink-2);
  background: var(--surface-2);
  border-block-end: 1px solid var(--line);
}
.sym-table th,
.sym-table td {
  padding: 10px 12px;
  text-align: start;
  border-block-end: 1px solid var(--line);
  vertical-align: top;
  font-size: 15px;
  line-height: 1.5;
}
.sym-table thead th {
  background: var(--surface-2);
  font-family: var(--mono);
  font-size: 12px;
  color: var(--ink-2);
  white-space: nowrap;
}
.sym-table tbody tr:last-child td { border-block-end: 0; }
.sym-row-interactive { cursor: pointer; transition: background-color 0.12s ease; }
.sym-row-interactive:hover { background: var(--surface-2); }
.sym-row-interactive.is-active {
  background: color-mix(in srgb, var(--accent) 14%, var(--surface));
  box-shadow: inset 3px 0 0 var(--accent);
}
.sym-dim-cell {
  font-family: var(--mono);
  font-size: 12.5px !important;
  white-space: nowrap;
  color: var(--ink-2);
}

@media (max-width: 640px) {
  .sym-table, .sym-table thead, .sym-table tbody, .sym-table tr, .sym-table td { display: block; }
  .sym-table thead { display: none; }
  .sym-table tbody tr { padding: 10px 12px; border-block-end: 1px solid var(--line-2); }
  .sym-table td { padding: 4px 0; border: 0; }
  .sym-table td[data-label]::before {
    content: attr(data-label) ": ";
    font-family: var(--mono);
    font-size: 12px;
    font-weight: 700;
    color: var(--ink-3);
  }
}
@supports (container-type: inline-size) {
  @container (width < 640px) {
    .sym-table, .sym-table thead, .sym-table tbody, .sym-table tr, .sym-table td { display: block; }
    .sym-table thead { display: none; }
    .sym-table tbody tr { padding: 10px 12px; border-block-end: 1px solid var(--line-2); }
    .sym-table td { padding: 4px 0; border: 0; }
    .sym-table td[data-label]::before {
      content: attr(data-label) ": ";
      font-family: var(--mono);
      font-size: 12px;
      font-weight: 700;
      color: var(--ink-3);
    }
  }
}

/* Collapsible 8-Part Field Board */
.board-drawer {
  border-radius: var(--r-md);
  border: 1.5px solid var(--line-2);
  background: var(--surface-2);
  padding: 12px 16px;
  margin-block: 14px;
}
.board-drawer summary {
  cursor: pointer;
  font-weight: 800;
  font-size: 15.5px;
  min-block-size: 36px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  flex-wrap: wrap;
}
.field-board {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
  margin-block-start: 12px;
}
.board-slot {
  padding: 12px;
  border-radius: var(--r-sm);
  background: var(--surface);
  border: 1.5px solid var(--line);
  font-size: 15px;
}
.board-slot.is-upgraded {
  background: color-mix(in srgb, var(--bc) 11%, var(--surface));
  border-color: var(--bc);
}

/* Further Reading & Free PDFs Pills */
.reading-shelf {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.reading-pill {
  min-block-size: 40px;
  padding: 7px 12px;
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line-2);
  background: var(--surface-2);
  color: var(--accent);
  font-size: 15px;
  font-weight: 600;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: border-color 0.15s ease, transform 0.12s ease;
}
.reading-pill:hover {
  border-color: var(--accent);
  transform: translateY(-1px);
}
.reading-pill:visited {
  color: var(--c-act6);
}
.reading-badge {
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 5px;
  background: var(--surface);
  border: 1px solid var(--line);
  color: var(--ink-2);
}

/* Interactive Term-by-Term Equation Dissector */
.eq-stage {
  padding: 20px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1.5px solid var(--line-2);
  margin-block: 14px;
}
.eq-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  padding: 14px;
  border-radius: var(--r-md);
  background: var(--surface);
  border: 1.5px solid var(--line);
  overflow-x: auto;
}
.eq-lhs {
  font-size: 1.15rem;
  padding-inline: 4px;
}
.eq-chunk {
  position: relative;
  padding: 8px 12px;
  min-block-size: var(--target-size);
  border-radius: var(--r-sm);
  border: 1.5px solid color-mix(in srgb, var(--tc) 45%, var(--line));
  background: color-mix(in srgb, var(--tc) 8%, var(--surface));
  color: var(--ink);
  cursor: pointer;
  font-size: 1.08rem;
  transition: transform 0.12s ease, border-color 0.15s ease, background 0.15s ease;
}
.eq-chunk:hover {
  transform: translateY(-2px);
  border-color: var(--tc);
}
.eq-chunk[aria-pressed="true"] {
  background: color-mix(in srgb, var(--tc) 18%, var(--surface));
  border-color: var(--tc);
  box-shadow: inset 0 -3.5px 0 var(--tc);
}
.eq-inspector {
  margin-block-start: 14px;
  padding: 18px;
  border-radius: var(--r-md);
  background: var(--surface);
  border: 2px solid var(--tc, var(--accent));
}
.eq-meta-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin-block-start: 12px;
}
.eq-meta-box {
  padding: 12px;
  border-radius: var(--r-sm);
  background: var(--surface-2);
  border: 1px solid var(--line);
  font-size: 15px;
}

/* Expert / Grad Derivation Blocks */
.grad-drawer {
  margin-block: 14px;
  border-radius: var(--r-md);
  border: 1.5px solid color-mix(in srgb, var(--c-act6) 40%, var(--line));
  background: color-mix(in srgb, var(--c-act6) 6%, var(--surface));
  padding: 14px 18px;
}
.grad-drawer summary {
  cursor: pointer;
  font-weight: 800;
  font-size: 15.5px;
  color: var(--c-act6);
  min-block-size: 36px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  flex-wrap: wrap;
}

/* Simulators / Labs */
.labs-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-block-end: 18px;
}
.sim-grid {
  display: grid;
  grid-template-columns: 340px 1fr;
  gap: 20px;
  align-items: start;
}
.sim-controls {
  padding: 18px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1.5px solid var(--line);
  display: grid;
  gap: 14px;
}
.sim-controls label {
  display: grid;
  gap: 4px;
  font-size: 15px;
  font-weight: 700;
}
.sim-controls input[type="range"] { inline-size: 100%; min-block-size: 32px; }
.sim-stage {
  padding: 18px;
  border-radius: var(--r-md);
  background: var(--surface-2);
  border: 1.5px solid var(--line);
}

/* Responsive Data Tables */
.table-wrapper {
  overflow: auto;
  max-inline-size: 100%;
  container-type: inline-size;
  border: 1.5px solid var(--line);
  border-radius: var(--r-md);
  background: var(--surface);
}
.data-table {
  inline-size: 100%;
  border-collapse: separate;
  border-spacing: 0;
  font-size: 15px;
}
.data-table caption {
  text-align: start;
  padding: 12px 16px;
  font-weight: 800;
  font-size: 15.5px;
  background: var(--surface-2);
  border-block-end: 1px solid var(--line);
}
.data-table thead {
  position: sticky;
  inset-block-start: 0;
  z-index: 2;
}
.data-table th, .data-table td {
  padding: 11px 14px;
  text-align: start;
  border-block-end: 1px solid var(--line);
  vertical-align: top;
}
.data-table thead th {
  background: var(--surface-2);
  font-family: var(--mono);
  font-size: 12px;
  color: var(--ink-2);
}
.data-table tbody th {
  position: sticky;
  inset-inline-start: 0;
  z-index: 1;
  background: var(--surface);
  font-weight: 800;
}

@container (width < 680px) {
  .data-table, .data-table thead, .data-table tbody, .data-table tr, .data-table th, .data-table td {
    display: block;
  }
  .data-table caption { display: block; }
  .data-table thead { display: none; }
  .data-table tr {
    margin: 10px;
    border: 1px solid var(--line-2);
    border-radius: var(--r-sm);
    overflow: hidden;
  }
  .data-table tbody th {
    position: static;
    background: var(--surface-2);
  }
  .data-table td:nth-child(2)::before { content: var(--label-2) ": "; font-weight: 700; color: var(--ink-2); }
  .data-table td:nth-child(3)::before { content: var(--label-3) ": "; font-weight: 700; color: var(--ink-2); }
  .data-table td:nth-child(4)::before { content: var(--label-4) ": "; font-weight: 700; color: var(--ink-2); }
  .data-table td:nth-child(5)::before { content: var(--label-5) ": "; font-weight: 700; color: var(--ink-2); }
  .data-table td:nth-child(6)::before { content: var(--label-6) ": "; font-weight: 700; color: var(--ink-2); }
}

/* Native Modal Dialogs & Command-Palette Search Dialog (modern-web-guidance dialog pattern) */
dialog {
  max-inline-size: min(740px, 94vw);
  inline-size: 100%;
  border: 2px solid var(--line-2);
  border-radius: var(--r-lg);
  background: var(--surface);
  color: var(--ink);
  padding: 22px;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
}
dialog:modal {
  overscroll-behavior: contain;
}
dialog::backdrop {
  background-color: rgba(5, 8, 18, 0.62);
  backdrop-filter: blur(3px);
  overflow: hidden;
  overscroll-behavior: contain;
}

.search-input {
  inline-size: 100%;
  min-block-size: 46px;
  padding: 10px 14px;
  border-radius: var(--r-md);
  border: 2px solid var(--line-2);
  background: var(--surface-2);
  color: var(--ink);
  font-family: var(--body);
  font-size: 16px;
}
.search-input:focus {
  border-color: var(--accent);
  outline: none;
}
.search-tabs {
  display: flex;
  gap: 8px;
  margin-block: 12px;
}
.search-results {
  max-block-size: min(56vh, 460px);
  overflow-y: auto;
  display: grid;
  gap: 6px;
}
.search-group-label {
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  color: var(--ink-3);
  text-transform: uppercase;
  padding: 6px 4px 2px;
}
.search-hit {
  text-align: start;
  inline-size: 100%;
  padding: 10px 12px;
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line);
  background: var(--surface-2);
  color: var(--ink);
  font-family: var(--body);
  font-size: 15px;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 10px;
}
.search-hit:hover,
.search-hit[aria-selected="true"] {
  border-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 12%, var(--surface));
}

/* Accessible Mobile Tree Cards (< 820px default, toggleable to full 980px SVG) */
.tree-cards-wrap { display: none; }
@media (max-width: 820px) {
  .tree-wrap-responsive:not(.force-svg) .tree-svg-card { display: none; }
  .tree-wrap-responsive:not(.force-svg) .tree-cards-wrap { display: grid; gap: 14px; }
}
.tree-act-card {
  padding: 16px;
  border-radius: var(--r-md);
  background: var(--surface);
  border: 1.5px solid var(--line);
}
.tree-node-btn {
  text-align: start;
  padding: 10px 12px;
  min-block-size: var(--target-size);
  border-radius: var(--r-sm);
  border: 1.5px solid var(--line-2);
  background: var(--surface-2);
  color: var(--ink);
  font-family: var(--body);
  font-size: 15px;
  cursor: pointer;
}
.tree-node-btn[aria-pressed="true"] {
  border-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 14%, var(--surface));
}

/* Grids */
.cards-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.cards-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.threads-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
.thread-btn {
  text-align: start; padding: 12px 14px; border-radius: var(--r-md);
  border: 1.5px solid var(--line); background: var(--surface-2); color: var(--ink);
  font-family: var(--body); font-size: 15px; font-weight: 700; cursor: pointer;
}
.thread-btn[aria-pressed="true"] {
  border-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 12%, var(--surface));
  box-shadow: inset 0 -3px 0 var(--accent);
}

/* Mobile Bottom Nav & Responsive Breakpoints */
.mob-bar { display: none; }

@media (max-width: 1080px) {
  .site-nav { display: none; }
  .brand-sub { display: none; }
  .head-wrap { flex-wrap: wrap; }
  .hero-grid, .sim-grid, .cards-3, .mirror-grid, .threads-grid, .goal-strip { grid-template-columns: 1fr; }
  .field-board, .cards-2, .eq-meta-grid { grid-template-columns: 1fr; }
  .mob-bar {
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    position: fixed;
    inset: auto 0 0 0;
    z-index: 120;
    background: var(--surface);
    border-block-start: 1.5px solid var(--line-2);
    padding: 4px 6px calc(4px + env(safe-area-inset-bottom));
  }
  .mob-btn {
    min-block-size: 46px;
    border: 0;
    background: transparent;
    color: var(--ink-2);
    font-family: var(--body);
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    border-radius: var(--r-sm);
  }
  .mob-btn[aria-current="page"] {
    color: var(--accent);
    background: var(--surface-2);
    box-shadow: inset 0 -2.5px 0 var(--accent);
  }
}

.wrap > section,
.lesson-spine,
.subtopics-stack,
.subtopic-card {
  min-inline-size: 0;
  max-inline-size: 100%;
}

@media (max-width: 768px) {
  .head-wrap {
    flex-wrap: nowrap;
    padding: 5px 8px;
    gap: 4px;
  }
  .brand {
    font-size: 14px;
    gap: 4px;
    min-inline-size: 0;
    flex-shrink: 1;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .brand-mark { display: none; }
  .head-tools { gap: 3px; flex-shrink: 0; }
  .head-tools .tool-pill { padding: 4px 6px; min-block-size: 34px; font-size: 11.5px; gap: 3px; }
  .head-tools .kbd-chip { padding: 0 4px; font-size: 11px; }
  .head-tools .tool-label-hide-sm,
  .scrubber-bar .tool-label-hide-sm { display: none; }
  .wrap { padding: 10px 10px 40px; }
  .orient-banner {
    padding: 9px 12px;
    font-size: 15px;
    line-height: 1.45;
    margin-block-end: 10px;
  }
  .journey-top-heading { display: none; }
  .scrubber-bar { margin-block-end: 6px; }
  .act-rail {
    display: flex;
    flex-wrap: nowrap;
    overflow-x: auto;
    scroll-snap-type: inline proximity;
    padding-block-end: 2px;
    margin-block-end: 6px;
  }
  .act-pill {
    flex: 0 0 auto;
    scroll-snap-align: center;
    padding: 5px 9px;
    min-block-size: 38px;
  }
  .stop-scrubber {
    flex-wrap: nowrap;
    overflow-x: auto;
    scroll-snap-type: inline proximity;
    padding-block-end: 2px;
    margin-block-end: 8px;
  }
  .stop-dot {
    scroll-snap-align: center;
    min-inline-size: 36px;
    min-block-size: 36px;
  }
  .lesson-spine { padding: 14px; }
}

@media (max-width: 639px) {
  /* Docked bottom-sheet glossary popover on phones (< 640px) */
  .gloss-popover {
    position: fixed !important;
    inset: auto 10px 64px 10px !important;
    inline-size: auto !important;
    max-inline-size: none !important;
    margin: 0 !important;
  }
}

/* Printable 10-Equation Cheat-Sheet (@media print) */
.print-only { display: none; }

@media print {
  @page { margin: 12mm; }
  body {
    background: #ffffff !important;
    background-image: none !important;
    color: #000000 !important;
    font-size: 10.5pt !important;
    padding: 0 !important;
  }
  .site-head, .mob-bar, dialog, .gloss-popover, .no-print {
    display: none !important;
  }
  body.print-all-equations main.wrap {
    display: none !important;
  }
  body.print-all-equations #printAllEquations,
  #printAllEquations.is-mounted-for-print {
    display: block !important;
  }
  .print-eq-card {
    break-inside: avoid;
    page-break-inside: avoid;
    border: 1px solid #999;
    border-radius: 6px;
    padding: 10px 12px;
    margin-block-end: 10px;
    background: #fff !important;
    color: #000 !important;
  }
  .sym-table th, .sym-table td {
    font-size: 9.5pt !important;
    padding: 4px 6px !important;
    border-color: #bbb !important;
  }
}
"""
