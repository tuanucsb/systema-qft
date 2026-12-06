# -*- coding: utf-8 -*-
"""Client-side JavaScript engine for Systema Camporum v2 (Deferred after Local KaTeX: Glossary Auto-Linker & Top-Layer Popover, Command-Palette Search, Role-Scoped Symbol Tables, Accessible Tree, 5 Labs & Print Cheat-Sheet)."""

APP_JS = r"""
/*
 * ASCII Pipeline — Prose-Only Glossary Tokenizer & Singleton Popover State Machine:
 *
 *   proseStr ──> split /(\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])/g
 *                  ├── Math span \(...\) ──> esc(tok) ONLY (zero DOM injection inside KaTeX!)
 *                  └── Text span ──────────> Unicode lookaround MASTER_GLOSS_RE (longest-first)
 *                                              └── 1st hit in cardSeenSet -> <button class="gloss-term">
 *
 *   .gloss-term ──(click OR 150ms fine-pointer hover)──> openGlossPopover()
 *      │                                                    │
 *      │  120ms hover-bridge timer allows pointer to        ├── >=640px: fixed left/top clamped 12px in viewport
 *      └──enter #glossPopover without closing (WCAG 1.4.13) └── <640px:  CSS bottom sheet (inset: auto 10px 64px 10px)
 */
(() => {
  const DATA = JSON.parse(document.getElementById('sc-data').textContent);
  const VIEW_ORDER = ['overview', 'journey', 'equations', 'tree', 'labs', 'how'];

  const state = {
    view: 'overview',
    floorIdx: 0,
    threadIdx: 0,
    stopIdx: 0,
    journeyMode: 'card',
    eqIdx: 0,
    chunkIdx: 0,
    treeNodeId: 'nd-lightcone',
    treeForceSvg: false,
    labId: 'units',
    metric: 'west', // 'west' (+---) or 'east' (-+++)
    expertOpen: false,
    trapsTested: {},
    searchTab: 'search',
    searchQuery: '',
    searchActiveIdx: 0,
  };

  const completedStops = new Set();

  try {
    const savedMetric = localStorage.getItem('sc-metric');
    if (savedMetric === 'west' || savedMetric === 'east') state.metric = savedMetric;
    const savedStop = parseInt(localStorage.getItem('sc-stop') || '0', 10);
    if (!Number.isNaN(savedStop) && savedStop >= 0 && savedStop < DATA.stops.length) {
      state.stopIdx = savedStop;
    }
    const savedDone = JSON.parse(localStorage.getItem('sc-completed') || '[]');
    if (Array.isArray(savedDone)) {
      savedDone.forEach((id) => {
        if (typeof id === 'string') completedStops.add(id);
      });
    }
  } catch (e) {}

  function saveCompletedStops() {
    try {
      localStorage.setItem('sc-completed', JSON.stringify([...completedStops]));
    } catch (e) {}
  }

  function esc(s) {
    return String(s ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  /* Memoized KaTeX Renderer (E4-1: Map cache + synchronous local KaTeX) */
  const texCache = new Map();
  function texHTML(tex, display = false) {
    const raw = String(tex ?? '');
    const key = (display ? 'D:' : 'I:') + raw;
    if (texCache.has(key)) return texCache.get(key);
    let out = `<code style="font-family:var(--mono);font-size:0.95em;">${esc(raw)}</code>`;
    if (window.katex && typeof window.katex.renderToString === 'function') {
      try {
        out = window.katex.renderToString(raw, { displayMode: display, throwOnError: false, strict: false });
      } catch (e) {}
    }
    texCache.set(key, out);
    return out;
  }

  function renderInlineMathIn(root) {
    if (!root || !window.renderMathInElement) return;
    try {
      window.renderMathInElement(root, {
        delimiters: [
          { left: '\\(', right: '\\)', display: false },
          { left: '\\[', right: '\\]', display: true },
        ],
        throwOnError: false,
      });
    } catch (e) {}
  }

  function announce(msg) {
    const el = document.getElementById('srAnnouncer');
    if (el) el.textContent = msg;
  }

  function getPlateSVG(plateId) {
    const store = document.getElementById('plate-store-' + plateId);
    return store ? store.innerHTML : '';
  }

  /* ======================================================================
     GLOSSARY AUTO-LINKER (PROSE-ONLY, MATH-SAFE, UNICODE BOUNDARIES)
     ====================================================================== */
  const GLOSS_BY_ID = new Map();
  const PHRASE_TO_GID = new Map();
  const allGlossPhrases = [];

  (DATA.glossary || []).forEach((gt) => {
    GLOSS_BY_ID.set(gt.id, gt);
    const candidates = [gt.term, ...(gt.aliases || [])];
    candidates.forEach((ph) => {
      const clean = String(ph || '').trim();
      if (!clean) return;
      const lower = clean.toLowerCase();
      if (!PHRASE_TO_GID.has(lower)) {
        PHRASE_TO_GID.set(lower, gt.id);
        allGlossPhrases.push(clean);
      }
    });
  });

  allGlossPhrases.sort((a, b) => b.length - a.length);
  const escapedAlts = allGlossPhrases.map((p) => p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  const MASTER_GLOSS_RE = escapedAlts.length
    ? new RegExp(`(?<![\\p{L}\\p{N}_])(${escapedAlts.join('|')})(?![\\p{L}\\p{N}_])`, 'giu')
    : null;
  const MATH_SPLIT_RE = /(\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])/g;

  function linkGlossarySafe(proseStr, cardSeenSet) {
    const raw = String(proseStr ?? '');
    if (!MASTER_GLOSS_RE || !raw) return esc(raw);
    const seen = cardSeenSet || new Set();
    const parts = raw.split(MATH_SPLIT_RE);
    return parts.map((tok) => {
      if (!tok) return '';
      if (tok.startsWith('\\(') || tok.startsWith('\\[')) {
        return esc(tok);
      }
      let out = '';
      let lastIdx = 0;
      MASTER_GLOSS_RE.lastIndex = 0;
      let m;
      while ((m = MASTER_GLOSS_RE.exec(tok)) !== null) {
        const matchStr = m[0];
        const idx = m.index;
        if (idx > lastIdx) out += esc(tok.slice(lastIdx, idx));
        const gid = PHRASE_TO_GID.get(matchStr.toLowerCase());
        if (gid && !seen.has(gid)) {
          seen.add(gid);
          out += `<button type="button" class="gloss-term" data-gid="${esc(gid)}" aria-expanded="false">${esc(matchStr)}</button>`;
        } else {
          out += esc(matchStr);
        }
        lastIdx = idx + matchStr.length;
      }
      if (lastIdx < tok.length) out += esc(tok.slice(lastIdx));
      return out;
    }).join('');
  }

  /* ======================================================================
     SINGLETON TOP-LAYER GLOSSARY POPOVER CONTROLLER
     ====================================================================== */
  const popEl = document.getElementById('glossPopover');
  const supportsPopover = Boolean(popEl && typeof popEl.showPopover === 'function');
  const fineHoverMQ = window.matchMedia('(hover: hover) and (pointer: fine)');
  let activeGlossBtn = null;
  let glossOpenTimer = null;
  let glossHideTimer = null;

  function isGlossOpen() {
    if (!popEl) return false;
    if (supportsPopover) {
      try { return popEl.matches(':popover-open'); } catch (e) {}
    }
    return popEl.classList.contains('is-fallback-open');
  }

  function positionGlossPopover(triggerBtn) {
    if (!popEl || !triggerBtn) return;
    if (window.innerWidth < 640) {
      popEl.style.left = '';
      popEl.style.top = '';
      return;
    }
    const tRect = triggerBtn.getBoundingClientRect();
    const pRect = popEl.getBoundingClientRect();
    const pw = pRect.width || 320;
    const ph = pRect.height || 210;
    const left = Math.min(Math.max(12, tRect.left), Math.max(12, window.innerWidth - pw - 12));
    let top = tRect.bottom + 8;
    if (top + ph > window.innerHeight - 12) {
      top = Math.max(12, tRect.top - ph - 8);
    }
    popEl.style.left = `${Math.round(left)}px`;
    popEl.style.top = `${Math.round(top)}px`;
  }

  function openGlossPopover(btnEl, gid) {
    if (!popEl || !btnEl) return;
    const gt = GLOSS_BY_ID.get(gid);
    if (!gt) return;
    clearTimeout(glossHideTimer);
    if (activeGlossBtn && activeGlossBtn !== btnEl) {
      activeGlossBtn.setAttribute('aria-expanded', 'false');
    }
    activeGlossBtn = btnEl;
    activeGlossBtn.setAttribute('aria-expanded', 'true');

    popEl.innerHTML = `
      <div class="gloss-pop-head">
        <div>
          <span class="pill-tag" style="margin-block-end:4px;">${esc(gt.cat)}</span>
          <strong style="display:block;font-size:17px;line-height:1.25;">${esc(gt.term)}</strong>
        </div>
        <button type="button" class="tool-pill gloss-close-mob" onclick="closeGlossPopover(true)" aria-label="Close definition">✕</button>
      </div>
      <div style="padding:8px 10px;border-radius:8px;background:var(--surface-2);border:1px solid var(--line);overflow-x:auto;margin-block-end:8px;">
        ${texHTML(gt.tex, false)}
      </div>
      <p class="gloss-pop-body">${esc(gt.plain)}</p>
      <p class="gloss-pop-hist"><strong>History:</strong> ${esc(gt.history)}</p>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
        <button type="button" class="tool-pill" onclick="closeGlossPopover(false);switchView('journey', '${esc(gt.stop)}', true)">Open ${esc(gt.stop.toUpperCase())} →</button>
        <span style="font-family:var(--mono);font-size:12px;color:var(--ink-3);">Esc to close</span>
      </div>
    `;
    renderInlineMathIn(popEl);

    if (supportsPopover) {
      if (!isGlossOpen()) {
        try { popEl.showPopover(); } catch (e) {}
      }
    } else {
      popEl.classList.add('is-fallback-open');
    }
    positionGlossPopover(btnEl);
  }

  window.closeGlossPopover = function (restoreFocus = false) {
    clearTimeout(glossOpenTimer);
    clearTimeout(glossHideTimer);
    const prevBtn = activeGlossBtn;
    if (popEl) {
      if (supportsPopover && isGlossOpen()) {
        try { popEl.hidePopover(); } catch (e) {}
      }
      popEl.classList.remove('is-fallback-open');
    }
    if (prevBtn) {
      prevBtn.setAttribute('aria-expanded', 'false');
      if (restoreFocus) prevBtn.focus();
    }
    activeGlossBtn = null;
  };

  if (popEl) {
    document.addEventListener('toggle', (ev) => {
      if (ev.target === popEl && ev.newState === 'closed' && activeGlossBtn) {
        activeGlossBtn.setAttribute('aria-expanded', 'false');
      }
    }, true);

    popEl.addEventListener('pointerenter', () => {
      clearTimeout(glossHideTimer);
    });
    popEl.addEventListener('pointerleave', () => {
      if (!fineHoverMQ.matches) return;
      if (popEl.contains(document.activeElement)) return;
      clearTimeout(glossHideTimer);
      glossHideTimer = setTimeout(() => window.closeGlossPopover(false), 120);
    });
  }

  document.addEventListener('click', (ev) => {
    const btn = ev.target.closest && ev.target.closest('.gloss-term');
    if (btn) {
      ev.preventDefault();
      if (activeGlossBtn === btn && isGlossOpen()) {
        window.closeGlossPopover(false);
      } else {
        openGlossPopover(btn, btn.dataset.gid);
      }
      return;
    }
    if (!supportsPopover && isGlossOpen() && popEl && !popEl.contains(ev.target)) {
      window.closeGlossPopover(false);
    }
  });

  document.addEventListener('pointerover', (ev) => {
    if (!fineHoverMQ.matches) return;
    const btn = ev.target.closest && ev.target.closest('.gloss-term');
    if (!btn) return;
    clearTimeout(glossHideTimer);
    clearTimeout(glossOpenTimer);
    glossOpenTimer = setTimeout(() => openGlossPopover(btn, btn.dataset.gid), 150);
  });

  document.addEventListener('pointerout', (ev) => {
    if (!fineHoverMQ.matches) return;
    const btn = ev.target.closest && ev.target.closest('.gloss-term');
    if (!btn) return;
    clearTimeout(glossOpenTimer);
    clearTimeout(glossHideTimer);
    glossHideTimer = setTimeout(() => {
      if (popEl && popEl.matches(':hover')) return;
      window.closeGlossPopover(false);
    }, 120);
  });

  /* ======================================================================
     SHARED SYMBOL-BY-SYMBOL EQUATION TABLE RENDERER & READING PILLS
     ====================================================================== */
  function renderSymbolTable(rows, captionText, interactiveChunks = false) {
    if (!rows || !rows.length) return '';
    const trs = rows.map((row) => {
      const base = DATA.symbols[row.sym_id];
      if (!base) {
        return `<tr><td colspan="5"><code>[missing symbol: ${esc(row.sym_id)}]</code></td></tr>`;
      }
      const symTex = state.metric === 'west'
        ? (row.west ?? base.west)
        : (row.east ?? base.east);
      const name = row.name ?? base.name;
      const plain = row.plain ?? base.plain;
      const dim = row.dim ?? base.dim;
      const indices = row.indices ?? base.indices;
      const cidx = row.chunk_idx;
      const canClick = interactiveChunks && cidx !== null && cidx !== undefined;
      const activeCls = canClick && cidx === state.chunkIdx ? ' is-active' : '';
      const rowAttrs = canClick
        ? `class="sym-row-interactive${activeCls}" data-cidx="${cidx}" tabindex="0" role="button" aria-label="Highlight term ${cidx + 1}: ${esc(name)}" onclick="selectChunk(${cidx})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();selectChunk(${cidx});}"`
        : '';
      return `
        <tr ${rowAttrs}>
          <td data-label="Symbol">${texHTML(symTex, false)}</td>
          <td data-label="Name"><strong>${esc(name)}</strong></td>
          <td data-label="Plain Meaning">${esc(plain)}</td>
          <td data-label="Units" class="sym-dim-cell">${esc(dim)}</td>
          <td data-label="Hidden Indices">${esc(indices)}</td>
        </tr>
      `;
    }).join('');

    return `
      <div class="sym-table-wrap">
        <table class="sym-table">
          <caption>${esc(captionText)}</caption>
          <thead>
            <tr>
              <th scope="col">Symbol</th>
              <th scope="col">Name</th>
              <th scope="col">Plain Meaning</th>
              <th scope="col">Units [E]^d</th>
              <th scope="col">Hidden Indices</th>
            </tr>
          </thead>
          <tbody>${trs}</tbody>
        </table>
      </div>
    `;
  }

  function renderReadingShelf(readings) {
    if (!readings || !readings.length) return '';
    return `
      <div class="reading-shelf">
        ${readings.map((r) => `
          <a class="reading-pill" href="${esc(r.url)}" target="_blank" rel="noopener noreferrer" title="${esc(r.why)}">
            <span class="reading-badge">${esc(r.badge)}</span>
            <span>${esc(r.title)} ↗</span>
          </a>
        `).join('')}
      </div>
    `;
  }

  /* ======================================================================
     COLOR SCHEME, METRIC SWITCH & DIRTY-SET LAZY VIEW RENDERING (E4-1)
     ====================================================================== */
  const dirtyViews = new Set(['overview', 'journey', 'equations', 'tree', 'labs']);
  let printMountedMetric = null;

  const sysDarkMQ = window.matchMedia('(prefers-color-scheme: dark)');
  function currentRenderedDark() {
    const meta = document.querySelector('meta[name="color-scheme"]');
    if (meta.content === 'dark') return true;
    if (meta.content === 'light') return false;
    return sysDarkMQ.matches;
  }
  function syncThemeButton() {
    const isDark = currentRenderedDark();
    const lbl = document.getElementById('themeBtnLabel');
    if (lbl) lbl.textContent = isDark ? 'Light' : 'Dark';
    const btn = document.getElementById('themeBtn');
    if (btn) btn.setAttribute('aria-label', isDark ? 'Switch to light color scheme' : 'Switch to dark color scheme');
  }
  window.toggleColorScheme = function () {
    const meta = document.querySelector('meta[name="color-scheme"]');
    const target = currentRenderedDark() ? 'light' : 'dark';
    const sys = sysDarkMQ.matches ? 'dark' : 'light';
    if (target === sys) {
      try { localStorage.removeItem('sc-color-scheme'); } catch (e) {}
      meta.content = 'light dark';
    } else {
      try { localStorage.setItem('sc-color-scheme', target); } catch (e) {}
      meta.content = target;
    }
    syncThemeButton();
  };
  sysDarkMQ.addEventListener('change', syncThemeButton);
  window.addEventListener('storage', (ev) => {
    if (ev.key === 'sc-color-scheme') {
      document.querySelector('meta[name="color-scheme"]').content = ev.newValue ?? 'light dark';
      syncThemeButton();
    }
  });

  function syncMetricButtonOnly() {
    const btn = document.getElementById('metricBtn');
    if (btn) {
      btn.innerHTML = state.metric === 'west'
        ? '<span style="font-family:var(--mono);color:var(--c-act5);">(+ − − −)</span> <span class="tool-label-hide-sm">Equations</span>'
        : '<span style="font-family:var(--mono);color:var(--c-act2);">(− + + +)</span> <span class="tool-label-hide-sm">Equations</span>';
      btn.setAttribute('aria-pressed', state.metric === 'east' ? 'true' : 'false');
    }
  }

  function ensureViewRendered(viewName) {
    if (!dirtyViews.has(viewName)) return;
    dirtyViews.delete(viewName);
    if (viewName === 'overview') {
      renderFloorDetail();
      renderThreadOut();
    } else if (viewName === 'journey') {
      renderStopCard();
    } else if (viewName === 'equations') {
      renderEquationDissector();
    } else if (viewName === 'tree') {
      renderTreeGraph();
    } else if (viewName === 'labs') {
      renderLabs();
    }
  }

  window.toggleMetric = function () {
    state.metric = state.metric === 'west' ? 'east' : 'west';
    try { localStorage.setItem('sc-metric', state.metric); } catch (e) {}
    syncMetricButtonOnly();
    printMountedMetric = null;
    ['overview', 'journey', 'equations', 'tree'].forEach((v) => dirtyViews.add(v));
    ensureViewRendered(state.view);
    announce(state.metric === 'west'
      ? 'Switched equations and symbol tables to West Coast (+ - - -) metric'
      : 'Switched equations and symbol tables to East Coast (- + + +) metric');
  };

  window.toggleExpertMode = function () {
    state.expertOpen = !state.expertOpen;
    const btn = document.getElementById('expertBtn');
    if (btn) {
      btn.setAttribute('aria-pressed', state.expertOpen ? 'true' : 'false');
      const lbl = document.getElementById('expertBtnLabel');
      if (lbl) lbl.innerHTML = `<span class="tool-label-hide-sm">Grad </span>Proofs${state.expertOpen ? ': On' : ''}`;
    }
    document.querySelectorAll('details.grad-drawer').forEach((d) => { d.open = state.expertOpen; });
  };

  window.switchView = function (targetView, subTarget = null, pushHash = false) {
    if (!VIEW_ORDER.includes(targetView)) targetView = 'overview';
    window.closeGlossPopover(false);
    const oldIdx = VIEW_ORDER.indexOf(state.view);
    const newIdx = VIEW_ORDER.indexOf(targetView);
    const direction = newIdx >= oldIdx ? 'forward' : 'backward';

    const applyUpdate = () => {
      state.view = targetView;
      VIEW_ORDER.forEach((v) => {
        const sec = document.getElementById('view-' + v);
        if (sec) sec.hidden = (v !== targetView);
      });
      document.querySelectorAll('[data-nav-view]').forEach((b) => {
        if (b.dataset.navView === targetView) b.setAttribute('aria-current', 'page');
        else b.removeAttribute('aria-current');
      });

      if (targetView === 'journey' && subTarget) {
        const sIdx = DATA.stops.findIndex((s) => s.id === subTarget);
        if (sIdx >= 0) {
          state.stopIdx = sIdx;
          try { localStorage.setItem('sc-stop', String(sIdx)); } catch (e) {}
        }
        if (state.journeyMode !== 'card') window.setJourneyMode('card');
        dirtyViews.add('journey');
      } else if (targetView === 'equations' && subTarget) {
        const eIdx = DATA.equations.findIndex((e) => e.id === subTarget);
        if (eIdx >= 0) { state.eqIdx = eIdx; state.chunkIdx = 0; }
        dirtyViews.add('equations');
      } else if (targetView === 'tree' && subTarget) {
        if (DATA.tree.some((n) => n.id === subTarget)) state.treeNodeId = subTarget;
        dirtyViews.add('tree');
      } else if (targetView === 'labs' && subTarget) {
        state.labId = subTarget === 'anomaly' ? 'higgs' : subTarget;
        dirtyViews.add('labs');
      }

      ensureViewRendered(targetView);

      if (pushHash) {
        const h = subTarget ? `#${targetView}/${subTarget}` : `#${targetView}`;
        history.pushState(null, '', h);
      }
      window.scrollTo({ top: 0, behavior: 'instant' });
    };

    if (!document.startViewTransition || oldIdx === newIdx) {
      applyUpdate();
    } else {
      document.startViewTransition({ update: applyUpdate, types: [direction] });
    }
  };

  /* ======================================================================
     1. OVERVIEW: 5 FLOORS, 3 COLD-OPEN TRAPS & 6 THREADS
     ====================================================================== */
  window.selectFloor = function (idx) {
    state.floorIdx = idx;
    document.querySelectorAll('.floor-btn').forEach((b) => {
      b.setAttribute('aria-pressed', Number(b.dataset.floor) === idx ? 'true' : 'false');
    });
    renderFloorDetail();
  };

  function renderFloorDetail() {
    const box = document.getElementById('floorDetail');
    if (!box) return;
    const fl = DATA.floors[state.floorIdx];
    const eq = state.metric === 'west' ? fl.eq_west : fl.eq_east;
    const nextIdx = (state.floorIdx + 1) % DATA.floors.length;
    const seen = new Set();
    box.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-block-end:8px;">
        <span class="pill-tag" style="margin:0;color:${fl.color};">Floor ${fl.num} of 5 · ${esc(fl.badge)}</span>
        <span style="font-family:var(--mono);font-size:12px;color:var(--ink-3);">Metric: ${state.metric === 'west' ? '(+ − − −)' : '(− + + +)'}</span>
      </div>
      <h3 style="font-size:21px;margin-block-end:8px;">${esc(fl.name)}</h3>
      <p style="font-size:15.5px;margin-block-end:10px;"><strong style="color:var(--c-crisis);">What broke below:</strong> ${linkGlossarySafe(fl.crisis, seen)}</p>
      <p style="font-size:15.5px;margin-block-end:12px;"><strong style="color:${fl.color};">How this floor solves it:</strong> ${linkGlossarySafe(fl.breakthrough, seen)}</p>
      <div style="padding:12px 14px;border-radius:10px;background:var(--surface);border:1px solid var(--line);overflow-x:auto;margin-block-end:12px;">
        ${texHTML(eq, true)}
      </div>
      <p style="font-size:15px;color:var(--ink-2);margin-block-end:14px;"><strong>Best Textbook Synthesis:</strong> ${esc(fl.books)}</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <button type="button" class="btn-primary" onclick="switchView('journey', '${fl.first_stop}', true)">Open ${fl.first_stop.toUpperCase()} in Journey →</button>
        <button type="button" class="btn-ghost" onclick="selectFloor(${nextIdx})">${state.floorIdx < 4 ? 'Climb to Floor ' + (fl.num + 1) + ' ↑' : 'Back to Ground Floor 1 ↺'}</button>
      </div>
    `;
  }

  window.answerMirrorTrap = function (idx, choice) {
    const tr = DATA.traps[idx];
    state.trapsTested[idx] = choice;
    const rev = document.getElementById('trap-rev-' + idx);
    if (!rev) return;
    const wise = choice === 'wise';
    rev.hidden = false;
    rev.style.borderColor = wise ? 'var(--c-act2)' : 'var(--c-crisis)';
    rev.innerHTML = `
      <strong style="display:block;color:${wise ? 'var(--c-act2)' : 'var(--c-crisis)'};margin-block-end:4px;">
        ${esc(wise ? tr.passed : tr.caught)}
      </strong>
      <p style="margin-block-end:8px;color:var(--ink-2);">${linkGlossarySafe(tr.explain, new Set())}</p>
      <button type="button" class="tool-pill" onclick="switchView('${tr.target_view}', '${tr.target_sub}', true)">${esc(tr.cta)}</button>
    `;
    const count = Object.keys(state.trapsTested).length;
    const badge = document.getElementById('mirrorScoreBadge');
    if (badge) badge.textContent = `QFT Intuition Checked: ${count} / 3`;
  };

  function renderThreadOut() {
    const out = document.getElementById('threadOut');
    if (!out) return;
    const th = DATA.threads[state.threadIdx];
    const chips = th.stops.map((sid) => {
      const st = DATA.stops.find((x) => x.id === sid);
      return `<button type="button" class="tool-pill" onclick="switchView('journey', '${sid}', true)">Stop ${String(st.num).padStart(2, '0')}: ${esc(st.title.split(':')[0])} →</button>`;
    }).join('');
    out.innerHTML = `
      <div class="floor-detail" style="margin-block-start:12px;">
        <span class="eyebrow">${esc(th.tag)}</span>
        <h3 style="font-size:20px;margin-block-end:8px;">${esc(th.q)}</h3>
        <p style="font-size:15.5px;color:var(--ink-2);margin-block-end:12px;">${linkGlossarySafe(th.answer, new Set())}</p>
        <div style="display:flex;flex-wrap:wrap;gap:8px;">${chips}</div>
      </div>
    `;
  }

  window.selectThread = function (idx) {
    state.threadIdx = idx;
    document.querySelectorAll('.thread-btn').forEach((b) => {
      b.setAttribute('aria-pressed', Number(b.dataset.thread) === idx ? 'true' : 'false');
    });
    renderThreadOut();
  };

  /* ======================================================================
     2. JOURNEY: 24 GUIDED STOPS (VARIANT A 6-BEAT SPINE + PROGRESS)
     ====================================================================== */
  function syncProgressUI() {
    const badge = document.getElementById('progressCountBadge');
    if (badge) badge.textContent = `Completed: ${completedStops.size} / ${DATA.stops.length}`;
    document.querySelectorAll('.stop-dot').forEach((dot) => {
      const s = DATA.stops[Number(dot.dataset.sidx)];
      if (s && completedStops.has(s.id)) dot.classList.add('is-done');
      else dot.classList.remove('is-done');
    });
    const rb = document.getElementById('resumeStopBtn');
    if (rb && (state.stopIdx > 0 || completedStops.size > 0)) {
      const st = DATA.stops[state.stopIdx];
      rb.hidden = false;
      rb.textContent = `Resume Stop ${String(st.num).padStart(2, '0')} (${completedStops.size}/24 Done) →`;
    }
  }

  window.toggleStopComplete = function (stopId) {
    if (completedStops.has(stopId)) completedStops.delete(stopId);
    else completedStops.add(stopId);
    saveCompletedStops();
    syncProgressUI();
    renderStopCard(false);
    announce(completedStops.has(stopId)
      ? `Marked ${stopId.toUpperCase()} completed (${completedStops.size} of 24)`
      : `Unmarked ${stopId.toUpperCase()}`);
  };

  window.setJourneyMode = function (mode) {
    state.journeyMode = mode;
    document.getElementById('jmode-card').setAttribute('aria-pressed', mode === 'card' ? 'true' : 'false');
    document.getElementById('jmode-stairs').setAttribute('aria-pressed', mode === 'stairs' ? 'true' : 'false');
    document.getElementById('journeyCardWrap').hidden = (mode !== 'card');
    document.getElementById('journeyStairsWrap').hidden = (mode !== 'stairs');
  };

  window.goToStop = function (idx) {
    if (idx < 0) idx = 0;
    if (idx >= DATA.stops.length) idx = DATA.stops.length - 1;
    window.closeGlossPopover(false);
    state.stopIdx = idx;
    try { localStorage.setItem('sc-stop', String(idx)); } catch (e) {}
    if (state.journeyMode !== 'card') window.setJourneyMode('card');
    renderStopCard(true);
    syncProgressUI();
    announce(`Stop ${DATA.stops[idx].num} of 24: ${DATA.stops[idx].title}`);
  };

  window.jumpActFirstStop = function (actId) {
    const idx = DATA.stops.findIndex((s) => s.act === actId);
    if (idx >= 0) window.goToStop(idx);
  };

  function renderStopCard(scrollScrubber = true) {
    const container = document.getElementById('stopCardMount');
    if (!container) return;
    const st = DATA.stops[state.stopIdx];
    const act = DATA.acts.find((a) => a.id === st.act);
    const plate = DATA.plates.find((p) => p.id === st.plate_id);
    const eqTex = state.metric === 'west' ? st.eq_west : st.eq_east;
    const isDone = completedStops.has(st.id);
    const cardSeen = new Set();

    document.querySelectorAll('.act-pill').forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.act === st.act ? 'true' : 'false');
    });
    document.querySelectorAll('.stop-dot').forEach((d) => {
      if (Number(d.dataset.sidx) === state.stopIdx) {
        d.setAttribute('aria-current', 'step');
        if (scrollScrubber) {
          const scrub = document.getElementById('stopScrubber');
          if (scrub && scrub.scrollWidth > scrub.clientWidth) {
            scrub.scrollTo({
              left: Math.max(0, d.offsetLeft - scrub.clientWidth / 2 + d.offsetWidth / 2),
              behavior: 'smooth',
            });
          }
        }
      } else {
        d.removeAttribute('aria-current');
      }
    });

    const crisisBanner = st.crisis_flag
      ? `<div style="padding:10px 14px;border-radius:8px;background:color-mix(in srgb, var(--c-crisis) 11%, var(--surface));border:1px solid var(--c-crisis);margin-block-end:14px;font-size:15px;">
           <strong style="color:var(--c-crisis);">THEORETICAL CRISIS &amp; BREAKTHROUGH:</strong> Classical or single-particle intuition breaks down here, forcing a structural upgrade to Quantum Field Theory.
         </div>`
      : '';

    const prereqHTML = (st.prereqs && st.prereqs.length)
      ? st.prereqs.map((pr) => `<button type="button" class="tool-pill" onclick="switchView('journey', '${esc(pr.stop)}', true)">← ${esc(pr.label)}</button>`).join('')
      : `<span class="pill-tag" style="margin:0;">Foundational Starting Point (Special Relativity + Undergrad QM)</span>`;

    const digestBullets = (st.digest || [])
      .map((line) => `<li>${linkGlossarySafe(line, cardSeen)}</li>`)
      .join('');

    const subtopicsHTML = (st.subtopics || []).map((sub) => `
      <section class="subtopic-card">
        <span class="eyebrow" style="color:${act.color};margin-block-end:3px;">Subtopic ${esc(sub.num)}</span>
        <h4>${esc(sub.title)}</h4>
        <p>${linkGlossarySafe(sub.body, cardSeen)}</p>
        <p class="subtopic-hist"><strong>Historical note:</strong> ${linkGlossarySafe(sub.hist_note, cardSeen)}</p>
      </section>
    `).join('');

    const symbolTableHTML = renderSymbolTable(
      st.symbol_rows,
      `Every Symbol in Stop ${String(st.num).padStart(2, '0')} (${state.metric === 'west' ? 'West Coast + − − −' : 'East Coast − + + +'})`,
      false
    );

    const upgradedNames = DATA.lanes
      .filter((ln) => st.upgraded.includes(ln.key))
      .map((ln) => ln.name.replace(/^\d+\.\s*/, ''))
      .join(', ');

    const boardHTML = DATA.lanes.map((ln) => {
      const isUp = st.upgraded.includes(ln.key);
      return `
        <div class="board-slot${isUp ? ' is-upgraded' : ''}" style="--bc:${ln.color}">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-block-end:4px;">
            <span style="font-family:var(--mono);font-size:12px;font-weight:700;color:${ln.color};">${esc(ln.name)}</span>
            ${isUp ? '<span class="pill-tag" style="margin:0;padding:1px 6px;">UPGRADED</span>' : ''}
          </div>
          <div style="font-size:15px;color:var(--ink);">${esc(st.board[ln.key])}</div>
        </div>
      `;
    }).join('');

    const derivList = st.grad_derivation
      .map((line) => `<li style="margin-block-end:8px;">${esc(line)}</li>`)
      .join('');

    container.innerHTML = `
      <article class="lesson-spine" style="border-block-start:4px solid ${act.color};">
        <!-- Header Bar -->
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-block-end:10px;">
          <span class="eyebrow" style="color:${act.color};margin:0;">Act ${act.roman} · ${esc(act.name)} · Stop ${String(st.num).padStart(2, '0')} of 24</span>
          <div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">
            <button type="button" class="tool-pill" aria-pressed="${isDone ? 'true' : 'false'}" onclick="toggleStopComplete('${st.id}')">
              ${isDone ? '✓ Completed' : 'Mark Complete'}
            </button>
            <button type="button" class="tool-pill" ${state.stopIdx === 0 ? 'disabled' : ''} onclick="goToStop(${state.stopIdx - 1})">← Prev</button>
            <button type="button" class="tool-pill" ${state.stopIdx === 23 ? 'disabled' : ''} onclick="goToStop(${state.stopIdx + 1})">Next →</button>
          </div>
        </div>

        <h2 style="font-size:clamp(1.6rem,2.8vw,2.2rem);margin-block-end:12px;">${st.num}. ${esc(st.title)}</h2>
        ${crisisBanner}

        <!-- BEAT 1: 30-Second Student Digest & Prerequisites -->
        <div class="lesson-beat">
          <div class="beat-label">
            <span>1 · 30-Second Student Digest</span>
            <span>Dotted words open instant definitions</span>
          </div>
          <ul class="digest-list">${digestBullets}</ul>
          <div class="prereq-row">
            <span style="font-family:var(--mono);font-size:12px;color:var(--ink-3);font-weight:700;">PREREQUISITES:</span>
            ${prereqHTML}
          </div>
        </div>

        <!-- BEAT 2: Archival Historical Context Banner -->
        <div class="lesson-beat">
          <div class="beat-label"><span>2 · Historical Context &amp; Human Puzzle</span></div>
          <div class="hist-callout">
            <span class="hist-year-pill">${esc(st.history.era)}</span>
            <h3>${esc(st.history.headline)}</h3>
            <p>${linkGlossarySafe(st.history.story, cardSeen)}</p>
          </div>
        </div>

        <!-- BEAT 3: Numbered Subtopics with Inline Tooltips -->
        <div class="lesson-beat">
          <div class="beat-label"><span>3 · Step-by-Step Subtopics</span></div>
          <div class="subtopics-stack">${subtopicsHTML}</div>
        </div>

        <!-- BEAT 4: Master Equation + Complete Symbol-by-Symbol Table -->
        <div class="lesson-beat">
          <div class="beat-label">
            <span>4 · Master Equation · ${esc(st.eq_title)}</span>
            <span>Active Metric: ${state.metric === 'west' ? '(+ − − −) West Coast' : '(− + + +) East Coast'}</span>
          </div>
          <div class="eq-formula-display">
            ${texHTML(eqTex, true)}
          </div>
          <p style="font-size:16px;margin-block-end:12px;"><strong>In plain words:</strong> ${linkGlossarySafe(st.eq_plain_read, cardSeen)}</p>
          ${symbolTableHTML}
        </div>

        <!-- BEAT 5: Visual Plate, Collapsible 8-Part Field Board, Grad Proof & Checkpoint -->
        <div class="lesson-beat">
          <div class="beat-label">
            <span>5 · Visual Diagram, 8-Part Board, Grad Derivation &amp; Checkpoint</span>
            <button type="button" class="tool-pill" onclick="switchView('labs', '${st.lab_id}', true)">Open Matching Physics Lab →</button>
          </div>

          <figure style="margin:0 0 16px 0;">
            <div class="plate-svg-wrap">${getPlateSVG(st.plate_id)}</div>
            <figcaption style="font-size:15px;color:var(--ink-2);margin-block-start:8px;">
              <strong>${esc(plate ? plate.title : '')}:</strong> ${esc(plate ? plate.say : '')}
            </figcaption>
          </figure>

          <details class="board-drawer">
            <summary>
              <span>Upgraded at Stop ${String(st.num).padStart(2, '0')}: <strong style="color:${act.color};">${esc(upgradedNames)}</strong></span>
              <span style="font-family:var(--mono);font-size:12px;color:var(--ink-3);">Expand full 8-Part Field Board ▾</span>
            </summary>
            <div class="field-board">${boardHTML}</div>
          </details>

          <details class="grad-drawer" ${state.expertOpen ? 'open' : ''}>
            <summary>
              <span>Step-by-Step Graduate Mathematical Derivation (4 Steps)</span>
              <span class="pill-tag" style="margin:0;">(+ − − −) West Coast proof</span>
            </summary>
            <ol class="grad-math-scope" style="margin-block:12px 0;padding-inline-start:20px;font-size:15.5px;color:var(--ink);">
              ${derivList}
            </ol>
          </details>

          <div style="margin-block-start:16px;padding:18px;border-radius:12px;background:var(--surface-2);border:1.5px solid var(--line-2);">
            <span class="eyebrow" style="color:var(--c-act3);">Graduate Checkpoint Problem · Active Mastery</span>
            <p style="font-weight:700;font-size:16px;margin-block-end:10px;">${esc(st.exercise.prompt)}</p>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <button type="button" class="tool-pill" onclick="const h=document.getElementById('ex-hint-${st.num}');h.hidden=!h.hidden;">Show Hint</button>
              <button type="button" class="tool-pill" onclick="const el=document.getElementById('ex-sol-${st.num}');el.hidden=!el.hidden;renderInlineMathIn(el);">Reveal Worked Solution</button>
            </div>
            <div id="ex-hint-${st.num}" hidden style="margin-block-start:10px;padding:10px 12px;border-radius:8px;background:var(--surface);border:1px solid var(--line);font-size:15px;">
              <strong>Hint:</strong> ${esc(st.exercise.hint)}
            </div>
            <div id="ex-sol-${st.num}" class="grad-math-scope" hidden style="margin-block-start:10px;padding:12px 14px;border-radius:8px;background:var(--surface);border:1.5px solid var(--c-act2);font-size:15.5px;">
              <span class="pill-tag" style="color:var(--c-act2);">Worked Solution · (+ − − −)</span>
              <div>${esc(st.exercise.solution)}</div>
            </div>
          </div>
        </div>

        <!-- BEAT 6: Direct Further Reading & Free PDFs -->
        <div class="lesson-beat" style="padding-block-end:8px;">
          <div class="beat-label">
            <span>6 · Further Reading &amp; Free Chapter PDFs</span>
            <span>Hover any link to see why to read it</span>
          </div>
          ${renderReadingShelf(st.readings)}
        </div>

        <!-- Bottom Prev / Complete / Next Footer -->
        <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-block-start:20px;padding-block-start:18px;border-block-start:1px solid var(--line);">
          <button type="button" class="btn-ghost" ${state.stopIdx === 0 ? 'disabled' : ''} onclick="goToStop(${state.stopIdx - 1})">← Previous Stop</button>
          <button type="button" class="tool-pill" aria-pressed="${isDone ? 'true' : 'false'}" onclick="toggleStopComplete('${st.id}')">
            ${isDone ? '✓ Stop Completed' : 'Mark Stop Complete'}
          </button>
          <button type="button" class="btn-primary" ${state.stopIdx === 23 ? 'disabled' : ''} onclick="goToStop(${state.stopIdx + 1})">Next Stop →</button>
        </div>
      </article>
    `;
    renderInlineMathIn(container);
  }

  /* ======================================================================
     3. EQUATION DISSECTOR (TWO-WAY CHUNK <-> SYMBOL ROW + PRINT)
     ====================================================================== */
  window.selectEquation = function (idx) {
    state.eqIdx = idx;
    state.chunkIdx = 0;
    document.querySelectorAll('.eq-pick-btn').forEach((b) => {
      b.setAttribute('aria-pressed', Number(b.dataset.eqidx) === idx ? 'true' : 'false');
    });
    renderEquationDissector();
    announce(`Master Equation ${DATA.equations[idx].num}: ${DATA.equations[idx].title}`);
  };

  window.selectChunk = function (cidx) {
    state.chunkIdx = cidx;
    renderEquationDissector();
  };

  function renderEquationDissector() {
    const mount = document.getElementById('eqDissectorMount');
    if (!mount) return;
    const eq = DATA.equations[state.eqIdx];
    const lhs = state.metric === 'west' ? eq.lhs_west : eq.lhs_east;
    const ch = eq.chunks[state.chunkIdx] || eq.chunks[0];
    const seen = new Set();

    const chunksHTML = eq.chunks.map((ck, i) => {
      const cTex = state.metric === 'west' ? ck.west : ck.east;
      const pressed = i === state.chunkIdx ? 'true' : 'false';
      return `<button type="button" class="eq-chunk" data-chunk-btn="${i}" style="--tc:${ck.color}" aria-pressed="${pressed}" onclick="selectChunk(${i})">${texHTML(cTex, false)}</button>`;
    }).join('');

    const symbolTableHTML = renderSymbolTable(
      eq.symbol_rows,
      `Every Symbol in Equation #${eq.num} — Click any row or formula chunk to cross-highlight`,
      true
    );

    mount.innerHTML = `
      <div class="sec-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-block-end:6px;">
          <span class="eyebrow" style="margin:0;">Master Equation #${eq.num} · ${esc(eq.books)}</span>
          <button type="button" class="tool-pill" onclick="switchView('journey', '${eq.stop_id}', true)">Open Full Lesson (${eq.stop_id.toUpperCase()}) →</button>
        </div>
        <h2 style="font-size:24px;margin-block-end:6px;">${esc(eq.title)}</h2>
        <p style="font-size:16px;color:var(--ink-2);margin-block-end:14px;"><strong>In one breath:</strong> ${linkGlossarySafe(eq.one_breath, seen)}</p>

        <div style="font-family:var(--mono);font-size:12px;color:var(--ink-3);margin-block-end:6px;">
          Click any colored formula chunk—or click a row in the Symbol Table below—to cross-highlight its anatomy:
        </div>
        <div class="eq-bar" role="group" aria-label="Clickable equation terms">
          <span class="eq-lhs">${texHTML(lhs, false)}</span>
          ${chunksHTML}
        </div>

        <div class="eq-inspector" style="--tc:${ch.color}">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-block-end:8px;">
            <span class="pill-tag" style="margin:0;color:${ch.color};">Term ${state.chunkIdx + 1} of ${eq.chunks.length} · ${esc(ch.name)}</span>
            <span class="pill-tag" style="margin:0;">Natural Units: ${esc(ch.dim)}</span>
          </div>
          <div style="padding:10px 14px;border-radius:8px;background:var(--surface-2);margin-block-end:12px;overflow-x:auto;">
            ${texHTML(state.metric === 'west' ? ch.west : ch.east, false)}
          </div>
          <p style="font-size:16px;margin-block-end:10px;"><strong>Physical Job in Plain Words:</strong> ${linkGlossarySafe(ch.plain, seen)}</p>
          <div class="eq-meta-grid">
            <div class="eq-meta-box">
              <strong style="display:block;margin-block-end:4px;color:var(--c-act4);">Hidden Indices &amp; Matrix Structure</strong>
              <span>${esc(ch.indices)}</span>
            </div>
            <div class="eq-meta-box">
              <strong style="display:block;margin-block-end:4px;color:var(--c-act2);">West (+−−−) vs. East (−+++) Metric Sign</strong>
              <span>${esc(ch.metric_note)}</span>
            </div>
          </div>
          <div style="margin-block-start:12px;padding:11px 14px;border-radius:8px;background:color-mix(in srgb, var(--c-crisis) 9%, var(--surface-2));border:1px solid color-mix(in srgb, var(--c-crisis) 38%, var(--line));font-size:15px;">
            <strong style="color:var(--c-crisis);">Grad Qualifying-Exam Pitfall:</strong> ${esc(ch.pitfall)}
          </div>
        </div>

        <div style="margin-block-start:20px;">
          ${symbolTableHTML}
        </div>

        <div style="margin-block-start:18px;padding-block-start:16px;border-block-start:1px solid var(--line);">
          <div class="beat-label"><span>Further Reading &amp; Free PDFs for Equation #${eq.num}</span></div>
          ${renderReadingShelf(eq.readings)}
        </div>
      </div>
    `;
  }

  /* Printable 10-Equation Cheat-Sheet Mount (beforeprint + button click) */
  function mountPrintAllEquations() {
    const printBox = document.getElementById('printAllEquations');
    if (!printBox) return;
    if (printMountedMetric === state.metric && printBox.children.length > 0) {
      printBox.classList.add('is-mounted-for-print');
      return;
    }
    const metricLabel = state.metric === 'west'
      ? 'West Coast (+ − − −) · Tong / Schwartz / Peskin'
      : 'East Coast (− + + +) · Srednicki / Weinberg';

    const cards = DATA.equations.map((eq) => {
      const lhs = state.metric === 'west' ? eq.lhs_west : eq.lhs_east;
      const rhs = eq.chunks.map((c) => (state.metric === 'west' ? c.west : c.east)).join(' ');
      return `
        <article class="print-eq-card">
          <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-block-end:4px;">
            <strong style="font-size:12pt;">#${eq.num} · ${esc(eq.title)}</strong>
            <span style="font-family:var(--mono);font-size:8.5pt;">${esc(eq.stop_id.toUpperCase())} · ${esc(eq.books)}</span>
          </div>
          <div style="padding:6px 8px;border:1px solid #ccc;border-radius:4px;margin-block:6px;overflow-x:auto;">
            ${texHTML(lhs + ' ' + rhs, true)}
          </div>
          <p style="font-size:9.5pt;margin-block:0 6px;">${esc(eq.one_breath)}</p>
          ${renderSymbolTable(eq.symbol_rows, `Symbols in Equation #${eq.num}`, false)}
        </article>
      `;
    }).join('');

    printBox.innerHTML = `
      <header style="margin-block-end:12px;border-block-end:2px solid #000;padding-block-end:6px;">
        <h1 style="font-size:16pt;margin:0;">Systema Camporum · 10 Master Equations &amp; Symbol Reference Sheet</h1>
        <p style="font-family:var(--mono);font-size:9pt;margin:2px 0 0;">Active Metric Convention: ${esc(metricLabel)} · https://tuanucsb.github.io/systema-qft/</p>
      </header>
      ${cards}
    `;
    printBox.classList.add('is-mounted-for-print');
    printMountedMetric = state.metric;
  }

  window.mountPrintAllEquations = mountPrintAllEquations;
  window.printAllEquations = function () {
    mountPrintAllEquations();
    document.body.classList.add('print-all-equations');
    window.print();
  };
  window.addEventListener('beforeprint', () => {
    if (state.view === 'equations' || document.body.classList.contains('print-all-equations')) {
      mountPrintAllEquations();
      document.body.classList.add('print-all-equations');
    }
  });
  window.addEventListener('afterprint', () => {
    document.body.classList.remove('print-all-equations');
  });

  /* ======================================================================
     4. DEPENDENCY TREE (DESKTOP KEYBOARD SVG + <820px ACT CARDS)
     ====================================================================== */
  const powersMap = {};
  DATA.tree.forEach((n) => { powersMap[n.id] = []; });
  DATA.tree.forEach((n) => {
    n.rests_on.forEach((pid) => {
      if (powersMap[pid]) powersMap[pid].push(n.id);
    });
  });

  window.toggleTreeSvgMobile = function () {
    state.treeForceSvg = !state.treeForceSvg;
    const wrap = document.getElementById('treeResponsiveWrap');
    const btn = document.getElementById('treeToggleSvgBtn');
    if (wrap) wrap.classList.toggle('force-svg', state.treeForceSvg);
    if (btn) {
      btn.setAttribute('aria-pressed', state.treeForceSvg ? 'true' : 'false');
      btn.textContent = state.treeForceSvg ? 'Switch to Accessible Act Cards' : 'View Full 980px Cladogram';
    }
  };

  window.selectTreeNode = function (nid, openModal = false) {
    state.treeNodeId = nid;
    renderTreeGraph();
    if (openModal) window.openNodeModal(nid);
  };

  window.openNodeModal = function (nid) {
    const nd = DATA.tree.find((x) => x.id === nid);
    if (!nd) return;
    const dlg = document.getElementById('nodeDialog');
    const act = DATA.acts[nd.act - 1];
    const lane = DATA.lanes[nd.lane];
    const parents = nd.rests_on.map((id) => DATA.tree.find((x) => x.id === id)).filter(Boolean);
    const children = (powersMap[nd.id] || []).map((id) => DATA.tree.find((x) => x.id === id)).filter(Boolean);

    document.getElementById('nodeDialogTitle').textContent = nd.title;
    const bodyEl = document.getElementById('nodeDialogBody');
    bodyEl.innerHTML = `
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-block-end:10px;">
        <span class="pill-tag" style="margin:0;color:${act.color};">Act ${act.roman}</span>
        <span class="pill-tag" style="margin:0;color:${lane.color};">${esc(lane.name)}</span>
      </div>
      <p style="font-size:15.5px;color:var(--ink-2);">${esc(nd.plain)}</p>
      <div style="padding:12px;border-radius:8px;background:var(--surface-2);border:1px solid var(--line);margin-block:12px;overflow-x:auto;">
        ${texHTML(nd.eq, true)}
      </div>
      <div class="cards-2" style="margin-block-end:14px;">
        <div class="eq-meta-box">
          <strong>← Rests On (Prerequisites):</strong>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-block-start:6px;">
            ${parents.length ? parents.map((p) => `<button type="button" class="tool-pill" onclick="selectTreeNode('${p.id}', true)">${esc(p.short)}</button>`).join('') : '<span style="color:var(--ink-3);">Foundational axiom</span>'}
          </div>
        </div>
        <div class="eq-meta-box">
          <strong>→ Powers (Unlocks Next):</strong>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-block-start:6px;">
            ${children.length ? children.map((c) => `<button type="button" class="tool-pill" onclick="selectTreeNode('${c.id}', true)">${esc(c.short)}</button>`).join('') : '<span style="color:var(--ink-3);">Standard Model culmination</span>'}
          </div>
        </div>
      </div>
      <button type="button" class="btn-primary" onclick="document.getElementById('nodeDialog').close();switchView('journey', '${nd.stop}', true)">Study Full Lesson (${nd.stop.toUpperCase()}) →</button>
    `;
    renderInlineMathIn(bodyEl);
    if (!dlg.open) dlg.showModal();
  };

  function renderTreeGraph() {
    const svgEl = document.getElementById('treeSvgMount');
    const cardsEl = document.getElementById('treeCardsMount');
    const inspEl = document.getElementById('treeInspectorMount');
    if (!svgEl || !inspEl) return;

    const sel = DATA.tree.find((n) => n.id === state.treeNodeId) || DATA.tree[0];
    const relSet = new Set([sel.id, ...sel.rests_on, ...(powersMap[sel.id] || [])]);

    const colX = (act) => 155 + (act - 1) * 132;
    const rowY = (lane) => 66 + lane * 52;
    const pos = {};
    DATA.tree.forEach((n) => { pos[n.id] = { x: colX(n.act), y: rowY(n.lane) }; });

    let parts = `<rect width="980" height="480" rx="12" fill="var(--surface)"/>`;
    DATA.lanes.forEach((ln, idx) => {
      const y = rowY(idx);
      parts += `<line x1="138" y1="${y}" x2="958" y2="${y}" stroke="var(--line)" stroke-dasharray="3 4"/>`;
      parts += `<text x="14" y="${y + 4}" font-size="11" font-weight="700" fill="${ln.color}">${esc(ln.name)}</text>`;
    });
    DATA.acts.forEach((ac, idx) => {
      const x = colX(idx + 1);
      parts += `<text x="${x}" y="28" text-anchor="middle" class="mono" font-size="11.5" font-weight="800" fill="${ac.color}">Act ${ac.roman}</text>`;
    });
    DATA.tree.forEach((n) => {
      const p2 = pos[n.id];
      n.rests_on.forEach((pid) => {
        const p1 = pos[pid];
        const active = (n.id === sel.id || pid === sel.id);
        const col = active ? 'var(--accent)' : 'var(--line-2)';
        const w = active ? 2.6 : 1.2;
        const op = active ? 1 : 0.35;
        const mx = (p1.x + p2.x) / 2;
        parts += `<path d="M ${p1.x} ${p1.y} C ${mx} ${p1.y}, ${mx} ${p2.y}, ${p2.x} ${p2.y}" fill="none" stroke="${col}" stroke-width="${w}" opacity="${op}"/>`;
      });
    });
    DATA.tree.forEach((n) => {
      const p = pos[n.id];
      const act = DATA.acts[n.act - 1];
      const isSel = n.id === sel.id;
      const inRel = relSet.has(n.id);
      const op = inRel ? 1 : 0.42;
      const r = isSel ? 9.5 : 6.8;
      parts += `
        <g tabindex="0" role="button" aria-label="Act ${act.roman}: ${esc(n.title)}" style="cursor:pointer" opacity="${op}"
           onclick="selectTreeNode('${n.id}', false)"
           ondblclick="openNodeModal('${n.id}')"
           onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();selectTreeNode('${n.id}', event.shiftKey);}">
          <circle cx="${p.x}" cy="${p.y}" r="${r}" fill="${isSel ? act.color : 'var(--surface-2)'}" stroke="${act.color}" stroke-width="${isSel ? 3 : 2.2}"/>
          <rect x="${p.x - 56}" y="${p.y + 11}" width="112" height="18" rx="4" fill="var(--surface)" opacity="0.88"/>
          <text x="${p.x}" y="${p.y + 23}" text-anchor="middle" font-size="10.5" font-weight="${isSel ? '800' : '600'}" fill="var(--ink)">${esc(n.short)}</text>
        </g>
      `;
    });

    svgEl.innerHTML = `<svg viewBox="0 0 980 480" role="group" aria-label="Interactive QFT dependency tree across 7 acts and 8 field lanes">${parts}</svg>`;

    if (cardsEl) {
      cardsEl.innerHTML = DATA.acts.map((ac, idx) => {
        const actNum = idx + 1;
        const nodes = DATA.tree.filter((n) => n.act === actNum);
        return `
          <div class="tree-act-card" style="border-block-start:3px solid ${ac.color};">
            <span class="eyebrow" style="color:${ac.color};">Act ${ac.roman} · ${esc(ac.name)}</span>
            <div style="display:grid;gap:8px;">
              ${nodes.map((n) => `
                <button type="button" class="tree-node-btn" aria-pressed="${n.id === sel.id ? 'true' : 'false'}" onclick="selectTreeNode('${n.id}', false)">
                  <strong style="display:block;">${esc(n.short)}</strong>
                  <span style="font-size:14px;color:var(--ink-2);">${esc(n.plain)}</span>
                </button>
              `).join('')}
            </div>
          </div>
        `;
      }).join('');
    }

    const parents = sel.rests_on.map((id) => DATA.tree.find((x) => x.id === id)).filter(Boolean);
    const children = (powersMap[sel.id] || []).map((id) => DATA.tree.find((x) => x.id === id)).filter(Boolean);
    const act = DATA.acts[sel.act - 1];
    inspEl.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-block-end:6px;">
        <span class="pill-tag" style="margin:0;color:${act.color};">Act ${act.roman} · ${esc(DATA.lanes[sel.lane].name)}</span>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button type="button" class="tool-pill" onclick="openNodeModal('${sel.id}')">Open Modal Dossier</button>
          <button type="button" class="btn-primary" onclick="switchView('journey', '${sel.stop}', true)">Go to ${sel.stop.toUpperCase()} →</button>
        </div>
      </div>
      <h3 style="font-size:21px;margin-block-end:6px;">${esc(sel.title)}</h3>
      <p style="font-size:15.5px;color:var(--ink-2);margin-block-end:10px;">${linkGlossarySafe(sel.plain, new Set())}</p>
      <div style="padding:10px 12px;border-radius:8px;background:var(--surface);border:1px solid var(--line);margin-block-end:12px;overflow-x:auto;">
        ${texHTML(sel.eq, true)}
      </div>
      <div class="cards-2">
        <div>
          <strong style="font-size:15px;display:block;margin-block-end:6px;">← Rests On (${parents.length}):</strong>
          <div style="display:flex;flex-wrap:wrap;gap:6px;">
            ${parents.length ? parents.map((p) => `<button type="button" class="tool-pill" onclick="selectTreeNode('${p.id}')">${esc(p.short)}</button>`).join('') : '<span style="font-size:15px;color:var(--ink-3);">Root spacetime principle</span>'}
          </div>
        </div>
        <div>
          <strong style="font-size:15px;display:block;margin-block-end:6px;">→ Powers Next (${children.length}):</strong>
          <div style="display:flex;flex-wrap:wrap;gap:6px;">
            ${children.length ? children.map((c) => `<button type="button" class="tool-pill" onclick="selectTreeNode('${c.id}')">${esc(c.short)}</button>`).join('') : '<span style="font-size:15px;color:var(--ink-3);">Culminating SM prediction</span>'}
          </div>
        </div>
      </div>
    `;
  }

  /* ======================================================================
     5. INTERACTIVE QFT PHYSICS SIMULATORS (5 LIVE LABS + ORIENTATION)
     ====================================================================== */
  const labState = {
    nScalar: 4, nFermion: 0, nFieldStrength: 0, nDeriv: 0,
    poleType: 'feynman', eps: 0.28, wickAngle: 0,
    feynProc: 0, feynPiece: 0,
    rgLogMu: 2.0, rgNf: 6,
    higgsMu2: -7800, anomalyNc: 3,
  };

  window.selectLab = function (id) {
    state.labId = id === 'anomaly' ? 'higgs' : id;
    renderLabs();
  };

  window.setEFTPreset = function (ns, nf, nfs, nd) {
    labState.nScalar = ns; labState.nFermion = nf; labState.nFieldStrength = nfs; labState.nDeriv = nd;
    renderLabs();
  };

  window.updateLabVal = function (key, val) {
    labState[key] = Number.isNaN(Number(val)) ? val : Number(val);
    renderLabs();
  };

  function renderLabs() {
    document.querySelectorAll('.lab-tab-btn').forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.lab === state.labId ? 'true' : 'false');
    });
    const orientEl = document.getElementById('labOrientMount');
    if (orientEl && DATA.labGuides) {
      orientEl.innerHTML = linkGlossarySafe(DATA.labGuides[state.labId] || DATA.labGuides.units, new Set());
    }
    const mount = document.getElementById('labMount');
    if (!mount) return;

    if (state.labId === 'units') {
      const d = labState.nScalar * 1 + labState.nFermion * 1.5 + labState.nFieldStrength * 2 + labState.nDeriv * 1;
      const gDim = 4 - d;
      let clsName = 'Marginal / Strictly Renormalizable (d = 4)';
      let clsCol = 'var(--c-act2)';
      let clsNote = 'Dimensionless coupling [g] = E⁰! Runs logarithmically with energy μ; survives across all scales.';
      if (d < 4) {
        clsName = d === 0 ? 'Vacuum Energy Constant (d = 0)' : 'Super-Renormalizable / Relevant (d < 4)';
        clsCol = 'var(--c-act5)';
        clsNote = `Positive mass-dimension coupling [g] = E^{+${gDim}}: dominates in the IR (long distances) and becomes negligible in the UV!`;
      } else if (d > 4) {
        clsName = `Non-Renormalizable / Irrelevant EFT Operator (d = ${d})`;
        clsCol = 'var(--c-crisis)';
        clsNote = `Negative mass-dimension coupling [c/Λ^{${d - 4}}] = E^{${gDim}}: suppressed at low energy by (E / Λ)^{${d - 4}}, signaling new heavy physics around scale Λ!`;
      }
      const pieces = [];
      if (labState.nDeriv > 0) pieces.push(`D^{${labState.nDeriv}}`);
      if (labState.nScalar > 0) pieces.push(`\\phi^{${labState.nScalar}}`);
      if (labState.nFermion > 0) pieces.push(`(\\bar{\\psi}\\psi)^{${labState.nFermion / 2}}`);
      if (labState.nFieldStrength > 0) pieces.push(`F_{\\mu\\nu}^{${labState.nFieldStrength}}`);
      const opTex = pieces.length ? `\\mathcal{O} \\sim ` + pieces.join('\\,') : `\\mathcal{O} = \\mathbf{1}`;

      mount.innerHTML = `
        <div class="sim-grid">
          <div class="sim-controls">
            <h3 style="font-size:18px;margin:0;">Build Any Local 4D Operator</h3>
            <div style="display:flex;flex-wrap:wrap;gap:6px;">
              <button type="button" class="tool-pill" onclick="setEFTPreset(4,0,0,0)">φ⁴ (d=4)</button>
              <button type="button" class="tool-pill" onclick="setEFTPreset(1,2,0,0)">Yukawa Hψ̄ψ (d=4)</button>
              <button type="button" class="tool-pill" onclick="setEFTPreset(0,2,1,0)">Pauli g−2 (d=5)</button>
              <button type="button" class="tool-pill" onclick="setEFTPreset(2,2,0,0)">Weinberg m_ν (d=5)</button>
              <button type="button" class="tool-pill" onclick="setEFTPreset(0,4,0,0)">Fermi G_F (d=6)</button>
            </div>
            <label>Scalars φ or H ([φ] = E¹): <strong>${labState.nScalar}</strong>
              <input type="range" min="0" max="6" step="1" value="${labState.nScalar}" oninput="updateLabVal('nScalar', this.value)">
            </label>
            <label>Fermion Pairs ψ̄ψ (2 × E^{3/2} = E³): <strong>${labState.nFermion} fermions</strong>
              <input type="range" min="0" max="6" step="2" value="${labState.nFermion}" oninput="updateLabVal('nFermion', this.value)">
            </label>
            <label>Field Strengths F_{μν} ([F] = E²): <strong>${labState.nFieldStrength}</strong>
              <input type="range" min="0" max="4" step="1" value="${labState.nFieldStrength}" oninput="updateLabVal('nFieldStrength', this.value)">
            </label>
            <label>Covariant Derivatives D_μ ([D] = E¹): <strong>${labState.nDeriv}</strong>
              <input type="range" min="0" max="4" step="1" value="${labState.nDeriv}" oninput="updateLabVal('nDeriv', this.value)">
            </label>
          </div>
          <div class="sim-stage">
            <span class="pill-tag" style="color:${clsCol};">${esc(clsName)}</span>
            <div style="padding:14px;border-radius:10px;background:var(--surface);border:1.5px solid var(--line);margin-block-end:12px;overflow-x:auto;">
              ${texHTML(opTex + ` \\qquad [\\mathcal{O}] = E^{${d}}, \\qquad [g] = E^{${gDim}}`, true)}
            </div>
            <p style="font-size:15.5px;color:var(--ink-2);">${esc(clsNote)}</p>
            <div class="cards-3" style="margin-block-start:12px;">
              <div class="eq-meta-box"><strong>Operator Dim d:</strong> <span style="font-family:var(--mono);font-size:18px;color:${clsCol};">${d}</span></div>
              <div class="eq-meta-box"><strong>Coupling Dim 4−d:</strong> <span style="font-family:var(--mono);font-size:18px;">${gDim >= 0 ? '+' + gDim : gDim}</span></div>
              <div class="eq-meta-box"><strong>Amplitude Scaling:</strong> <span style="font-family:var(--mono);">${d === 4 ? '(E/Λ)⁰ = const' : `(E / Λ)^{${d - 4}}`}</span></div>
            </div>
          </div>
        </div>
      `;
    } else if (state.labId === 'poles') {
      const epsPx = labState.eps * 95;
      let leftPoleY = 190 - epsPx;
      let rightPoleY = 190 + epsPx;
      let modeDesc = 'Feynman (+iε): −ω_p sits in Upper Half-Plane (antiparticles t < 0); +ω_p sits in Lower Half-Plane (particles t > 0). Allows 90° counterclockwise Wick rotation!';
      if (labState.poleType === 'retarded') {
        leftPoleY = 190 + epsPx; rightPoleY = 190 + epsPx;
        modeDesc = 'Retarded (p⁰ + iε)² − ω²: BOTH poles sit in the Lower Half-Plane! Closing in Upper Half-Plane for t < 0 gives ZERO—strictly causal classical Green’s function!';
      } else if (labState.poleType === 'advanced') {
        leftPoleY = 190 - epsPx; rightPoleY = 190 - epsPx;
        modeDesc = 'Advanced (p⁰ − iε)² − ω²: BOTH poles sit in the Upper Half-Plane! Non-zero only for t < 0.';
      }
      const rad = (labState.wickAngle * Math.PI) / 180;
      const wx = Math.cos(rad) * 230;
      const wy = Math.sin(rad) * 145;

      mount.innerHTML = `
        <div class="sim-grid">
          <div class="sim-controls">
            <h3 style="font-size:18px;margin:0;">Complex p⁰ Contour &amp; Wick Lab</h3>
            <div style="display:grid;gap:6px;">
              <button type="button" class="tool-pill" aria-pressed="${labState.poleType === 'feynman'}" onclick="updateLabVal('poleType', 'feynman')">Feynman Propagator (+iε)</button>
              <button type="button" class="tool-pill" aria-pressed="${labState.poleType === 'retarded'}" onclick="updateLabVal('poleType', 'retarded')">Retarded Causal G_R</button>
              <button type="button" class="tool-pill" aria-pressed="${labState.poleType === 'advanced'}" onclick="updateLabVal('poleType', 'advanced')">Advanced G_A</button>
            </div>
            <label>Pole Displacement ε (exaggerated): <strong>${labState.eps.toFixed(2)}</strong>
              <input type="range" min="0.06" max="0.65" step="0.02" value="${labState.eps}" oninput="updateLabVal('eps', this.value)">
            </label>
            <label>Wick Rotation Angle θ (0° → 90° Euclidean): <strong>${labState.wickAngle}°</strong>
              <input type="range" min="0" max="90" step="5" value="${labState.wickAngle}" oninput="updateLabVal('wickAngle', this.value)">
            </label>
          </div>
          <div class="sim-stage">
            <p style="font-size:15.5px;color:var(--ink-2);margin-block-end:10px;">${esc(modeDesc)}</p>
            <div class="plate-svg-wrap">
              <svg viewBox="0 0 680 380" role="img" aria-label="Interactive complex p0 plane poles">
                <rect width="680" height="380" rx="12" fill="var(--surface)"/>
                <line x1="60" y1="190" x2="620" y2="190" stroke="var(--line-2)" stroke-width="1.8"/>
                <line x1="340" y1="36" x2="340" y2="344" stroke="var(--line-2)" stroke-width="1.8"/>
                <text x="565" y="180" class="mono" font-size="12" fill="var(--ink-2)">Re(p⁰)</text>
                <text x="350" y="54" class="mono" font-size="12" fill="var(--ink-2)">Im(p⁰)</text>
                <line x1="${340 - wx}" y1="${190 + wy}" x2="${340 + wx}" y2="${190 - wy}" stroke="var(--c-act6)" stroke-width="3.4"/>
                <text x="${348 + wx * 0.7}" y="${182 - wy * 0.7}" class="mono" font-size="12" font-weight="700" fill="var(--c-act6)">Contour (${labState.wickAngle}°)</text>
                <circle cx="200" cy="${leftPoleY}" r="8" fill="var(--c-crisis)"/>
                <text x="125" y="${leftPoleY - 12}" class="mono" font-size="12" font-weight="700" fill="var(--c-crisis)">−ω_p Pole</text>
                <circle cx="480" cy="${rightPoleY}" r="8" fill="var(--c-act2)"/>
                <text x="435" y="${rightPoleY + 22}" class="mono" font-size="12" font-weight="700" fill="var(--c-act2)">+ω_p Pole</text>
              </svg>
            </div>
          </div>
        </div>
      `;
    } else if (state.labId === 'feynman') {
      const procs = [
        {
          name: 'QED: e⁻e⁺ → μ⁻μ⁺ (s-channel)',
          amp: String.raw`i\mathcal{M} = \bar{v}(p_2)(-ie\gamma^\mu)u(p_1)\,\frac{-i\eta_{\mu\nu}}{s + i\epsilon}\,\bar{u}(k_1)(-ie\gamma^\nu)v(k_2)`,
          pieces: [
            ['Incoming e⁻(p₁) & e⁺(p₂)', String.raw`\bar{v}^{s'}(p_2)\;\cdots\;u^s(p_1)`, 'External spinors: follow fermion arrow backward from positron head v̄(p₂) to electron tail u(p₁).'],
            ['Left QED Vertex', String.raw`-ie\gamma^\mu`, 'Universal spin-1 Dirac vertex coupling electron current to photon polarization μ.'],
            ['Virtual s-Channel Photon', String.raw`\frac{-i\eta_{\mu\nu}}{s + i\epsilon}`, 'Off-shell photon propagator carrying timelike invariant mass squared s = (p₁ + p₂)² = 4E_cm².'],
            ['Outgoing μ⁻(k₁) & μ⁺(k₂)', String.raw`\bar{u}^r(k_1)(-ie\gamma^\nu)v^{r'}(k_2)`, 'Final lepton current: squaring and summing spins gives 2e⁴(t² + u²)/s² = e⁴(1 + cos²θ).'],
          ],
        },
        {
          name: 'QED: e⁻e⁻ → e⁻e⁻ Møller (t − u Pauli Sign!)',
          amp: String.raw`i\mathcal{M} = (-ie)^2\left[\bar{u}(k_1)\gamma^\mu u(p_1)\frac{-i\eta_{\mu\nu}}{t}\bar{u}(k_2)\gamma^\nu u(p_2) \;-\; (k_1 \leftrightarrow k_2,\, t \leftrightarrow u)\right]`,
          pieces: [
            ['t-Channel Photon Exchange', String.raw`\frac{-i\eta_{\mu\nu}}{t},\;\; t = (p_1 - k_1)^2 < 0`, 'Forward Rutherford-like scattering mediated by spacelike momentum transfer.'],
            ['Relative Fermion Minus Sign', String.raw`-\; (k_1 \leftrightarrow k_2)`, 'Swapping identical outgoing electrons exchanges two anticommuting operators: b†(k₂)b†(k₁) = −b†(k₁)b†(k₂)!'],
            ['Pauli Interference Check', String.raw`\theta_{\text{cm}} = 90^\circ \implies t = u`, 'Same-helicity electrons destructively interfere thanks to the relative minus sign!'],
          ],
        },
        {
          name: 'Scalar φ⁴: 1-Loop Bubble (Symmetry Factor 1/2)',
          amp: String.raw`i\mathcal{M}_{1\text{-loop}}(s) = \frac{1}{2}\,(-i\lambda)^2 \int \frac{d^dk}{(2\pi)^d}\,\frac{i}{k^2-m^2+i\epsilon}\,\frac{i}{(k+p)^2-m^2+i\epsilon}`,
          pieces: [
            ['Symmetry Factor 1/S = 1/2', String.raw`\frac{1}{2}`, 'Swapping the two identical internal scalar propagators leaves the graph unchanged!'],
            ['Two Quartic Vertices', String.raw`(-i\lambda)^2 = -\lambda^2`, 'Each 4-leg scalar vertex contributes −iλ after canceling 1/4!.'],
            ['UV Log Integral', String.raw`\frac{i}{16\pi^2}\left(\frac{2}{\epsilon} + \int_0^1 dx\ln\frac{\tilde{\mu}^2}{m^2-x(1-x)s}\right)`, 'Canceled by −iδ_λ counterterm, leaving finite ln(s/μ²) running!'],
          ],
        },
      ];
      const pr = procs[labState.feynProc] || procs[0];
      const pc = pr.pieces[labState.feynPiece] || pr.pieces[0];

      mount.innerHTML = `
        <div class="sim-grid">
          <div class="sim-controls">
            <h3 style="font-size:18px;margin:0;">Select Scattering Process</h3>
            ${procs.map((p, idx) => `<button type="button" class="tool-pill" aria-pressed="${labState.feynProc === idx}" onclick="labState_pickProc(${idx})">${esc(p.name)}</button>`).join('')}
            <hr style="border:0;border-block-start:1px solid var(--line);inline-size:100%;">
            <strong style="font-size:15px;">Inspect Diagram Building Block:</strong>
            ${pr.pieces.map((item, idx) => `<button type="button" class="tool-pill" aria-pressed="${labState.feynPiece === idx}" onclick="updateLabVal('feynPiece', ${idx})">${idx + 1}. ${esc(item[0])}</button>`).join('')}
          </div>
          <div class="sim-stage">
            <h3 style="font-size:20px;margin-block-end:8px;">${esc(pr.name)}</h3>
            <div style="padding:14px;border-radius:10px;background:var(--surface);border:1.5px solid var(--line);overflow-x:auto;margin-block-end:14px;">
              ${texHTML(pr.amp, true)}
            </div>
            <div class="eq-inspector" style="--tc:var(--c-act3);margin-block-start:0;">
              <span class="pill-tag" style="color:var(--c-act3);">Selected Factor · ${esc(pc[0])}</span>
              <div style="padding:10px;background:var(--surface-2);border-radius:8px;margin-block:8px;overflow-x:auto;">
                ${texHTML(pc[1], false)}
              </div>
              <p style="margin:0;color:var(--ink-2);font-size:15.5px;">${esc(pc[2])}</p>
            </div>
          </div>
        </div>
      `;
    } else if (state.labId === 'rg') {
      const logMz = Math.log10(91.1876);
      const b1_exact = labState.rgNf === 6 ? 4.1 : (4.0 * (labState.rgNf / 6) + 0.1);
      const b2 = -(22 / 3 - (2 / 3) * labState.rgNf - 1 / 6);
      const b3 = -(11 - (2 / 3) * labState.rgNf);

      const invA = (invMz, b, logMu) => {
        const dln = (logMu - logMz) * Math.LN10;
        return Math.max(1, invMz - (b / (2 * Math.PI)) * dln);
      };

      const pts1 = [], pts2 = [], pts3 = [];
      for (let lm = 0; lm <= 17; lm += 0.5) {
        const x = 65 + (lm / 17) * 575;
        const y = (v) => 320 - Math.min(68, Math.max(0, v)) * 4.0;
        pts1.push(`${x.toFixed(1)},${y(invA(59.0, b1_exact, lm)).toFixed(1)}`);
        pts2.push(`${x.toFixed(1)},${y(invA(29.6, b2, lm)).toFixed(1)}`);
        pts3.push(`${x.toFixed(1)},${y(invA(8.47, b3, lm)).toFixed(1)}`);
      }
      const curX = 65 + (labState.rgLogMu / 17) * 575;
      const curA1 = invA(59.0, b1_exact, labState.rgLogMu);
      const curA2 = invA(29.6, b2, labState.rgLogMu);
      const curA3 = invA(8.47, b3, labState.rgLogMu);
      const asymFree = (11 - (2 / 3) * labState.rgNf) > 0;

      mount.innerHTML = `
        <div class="sim-grid">
          <div class="sim-controls">
            <h3 style="font-size:18px;margin:0;">1-Loop SM Running Couplings</h3>
            <label>Energy Scale log₁₀(μ / GeV): <strong>10^{${labState.rgLogMu.toFixed(1)}} GeV</strong>
              <input type="range" min="0" max="17" step="0.2" value="${labState.rgLogMu}" oninput="updateLabVal('rgLogMu', this.value)">
            </label>
            <label>Number of Quark Flavors n_f: <strong>${labState.rgNf}</strong> (SM = 6; flips at 17!)
              <input type="range" min="0" max="18" step="1" value="${labState.rgNf}" oninput="updateLabVal('rgNf', this.value)">
            </label>
            <div class="eq-meta-box">
              <strong style="color:${asymFree ? 'var(--c-act2)' : 'var(--c-crisis)'};">
                ${asymFree ? `QCD Asymptotically Free! (β₀ = ${(11 - 2 * labState.rgNf / 3).toFixed(2)} > 0)` : `ASYMPTOTIC FREEDOM LOST! (n_f = ${labState.rgNf} ≥ 17 screens gluons!)`}
              </strong>
            </div>
          </div>
          <div class="sim-stage">
            <div class="cards-3" style="margin-block-end:10px;">
              <div class="eq-meta-box"><strong style="color:var(--c-act1);">α₁⁻¹(μ) U(1)_Y:</strong> ${curA1.toFixed(2)}</div>
              <div class="eq-meta-box"><strong style="color:var(--c-act5);">α₂⁻¹(μ) SU(2)_L:</strong> ${curA2.toFixed(2)}</div>
              <div class="eq-meta-box"><strong style="color:var(--c-act7);">α₃⁻¹(μ) SU(3)_c:</strong> ${curA3.toFixed(2)} (α_s ≈ ${(1 / curA3).toFixed(3)})</div>
            </div>
            <div class="plate-svg-wrap">
              <svg viewBox="0 0 680 365" role="img" aria-label="1-loop RG running of inverse gauge couplings">
                <rect width="680" height="365" rx="12" fill="var(--surface)"/>
                <line x1="65" y1="320" x2="645" y2="320" stroke="var(--ink-2)" stroke-width="1.8"/>
                <line x1="65" y1="40" x2="65" y2="320" stroke="var(--ink-2)" stroke-width="1.8"/>
                <text x="355" y="352" text-anchor="middle" class="mono" font-size="12" fill="var(--ink-2)">log₁₀(μ / GeV)  [0 = 1 GeV · 2 = M_Z · 15 ≈ M_GUT]</text>
                <text x="20" y="60" class="mono" font-size="11.5" fill="var(--ink-2)">αᵢ⁻¹</text>
                <polyline fill="none" stroke="var(--c-act1)" stroke-width="3" points="${pts1.join(' ')}"/>
                <polyline fill="none" stroke="var(--c-act5)" stroke-width="3" points="${pts2.join(' ')}"/>
                <polyline fill="none" stroke="var(--c-act7)" stroke-width="3.2" points="${pts3.join(' ')}"/>
                <line x1="${curX}" y1="44" x2="${curX}" y2="320" stroke="var(--accent)" stroke-width="2" stroke-dasharray="5 4"/>
              </svg>
            </div>
          </div>
        </div>
      `;
    } else {
      const lam = 0.129;
      const broken = labState.higgsMu2 < 0;
      const v = broken ? Math.sqrt(-labState.higgsMu2 / lam) : 0;
      const mh = broken ? Math.sqrt(2 * lam) * v : Math.sqrt(labState.higgsMu2);
      const mw = 0.326 * v;
      const mz = 0.370 * v;

      const Nc = labState.anomalyNc;
      const a_su3 = 2 * (1 / 6) - (2 / 3) - (-1 / 3);
      const a_su2 = Nc * (1 / 6) + (-1 / 2);
      const a_u1 = 2 * Nc * Math.pow(1 / 6, 3) - Nc * Math.pow(2 / 3, 3) - Nc * Math.pow(-1 / 3, 3) + 2 * Math.pow(-1 / 2, 3) - Math.pow(-1, 3);
      const allZero = Math.abs(a_su2) < 1e-9 && Math.abs(a_u1) < 1e-9;

      const potPts = [];
      for (let x = -1.6; x <= 1.6; x += 0.08) {
        const px = 210 + x * 95;
        const val = (labState.higgsMu2 / 8000) * (x * x) + 0.65 * Math.pow(x, 4);
        const py = 215 - val * 85;
        potPts.push(`${px.toFixed(1)},${Math.max(45, Math.min(310, py)).toFixed(1)}`);
      }

      mount.innerHTML = `
        <div class="sim-grid">
          <div class="sim-controls">
            <h3 style="font-size:18px;margin:0;">Higgs SSB &amp; Anomaly Auditor</h3>
            <label>Quadratic Parameter μ²_eff (GeV²): <strong>${labState.higgsMu2} GeV²</strong>
              <input type="range" min="-10000" max="6000" step="200" value="${labState.higgsMu2}" oninput="updateLabVal('higgsMu2', this.value)">
            </label>
            <hr style="border:0;border-block-start:1px solid var(--line);inline-size:100%;">
            <label>Number of Quark Colors N_c: <strong>${Nc}</strong> (Test Anomaly Cancellation!)
              <input type="range" min="1" max="5" step="1" value="${Nc}" oninput="updateLabVal('anomalyNc', this.value)">
            </label>
            <div class="eq-meta-box" style="border-color:${allZero ? 'var(--c-act2)' : 'var(--c-crisis)'}">
              <strong style="color:${allZero ? 'var(--c-act2)' : 'var(--c-crisis)'}">
                ${allZero ? 'ANOMALY-FREE! Every gauge triangle = 0 (N_c = 3)' : `FATAL GAUGE ANOMALY for N_c = ${Nc}! Unitarity breaks at 1-loop!`}
              </strong>
              <div style="font-family:var(--mono);font-size:12px;margin-block-start:6px;">
                [SU(2)_L]²U(1)_Y = ${a_su2.toFixed(3)}<br>
                [U(1)_Y]³ = ${a_u1.toFixed(3)}<br>
                [SU(3)_c]²U(1)_Y = ${a_su3.toFixed(3)}
              </div>
            </div>
          </div>
          <div class="sim-stage">
            <div class="cards-3" style="margin-block-end:10px;">
              <div class="eq-meta-box"><strong>Vacuum VEV v:</strong> <span class="mono">${v.toFixed(1)} GeV</span></div>
              <div class="eq-meta-box"><strong>W± / Z⁰ Mass:</strong> <span class="mono">${mw.toFixed(1)} / ${mz.toFixed(1)} GeV</span></div>
              <div class="eq-meta-box"><strong>Scalar Mass m_h:</strong> <span class="mono">${mh.toFixed(1)} GeV</span></div>
            </div>
            <div class="plate-svg-wrap">
              <svg viewBox="0 0 420 290" role="img" aria-label="Live Higgs potential V(H)">
                <rect width="420" height="290" rx="12" fill="var(--surface)"/>
                <line x1="210" y1="30" x2="210" y2="260" stroke="var(--line-2)"/>
                <line x1="40" y1="215" x2="380" y2="215" stroke="var(--line-2)"/>
                <polyline fill="none" stroke="${broken ? 'var(--c-act7)' : 'var(--c-act5)'}" stroke-width="3.5" points="${potPts.join(' ')}"/>
                <text x="210" y="278" text-anchor="middle" class="mono" font-size="11.5" fill="var(--ink-2)">${broken ? 'Spontaneously Broken Mexican-Hat Phase (v > 0)' : 'Symmetric Phase (v = 0: W±, Z⁰ & fermions MASSLESS!)'}</text>
              </svg>
            </div>
          </div>
        </div>
      `;
    }
  }

  window.labState_pickProc = function (idx) {
    labState.feynProc = idx;
    labState.feynPiece = 0;
    renderLabs();
  };

  /* ======================================================================
     6. COMMAND-PALETTE `/` SEARCH & A-Z GLOSSARY DIALOG (E4-1 + OV-2)
     ====================================================================== */
  const SEARCH_INDEX = [];
  DATA.stops.forEach((st) => {
    const subText = (st.subtopics || []).map((sb) => `${sb.num} ${sb.title} ${sb.body}`).join(' ');
    SEARCH_INDEX.push({
      group: 'Stops & Subtopics',
      badge: `Stop ${String(st.num).padStart(2, '0')}`,
      title: st.title,
      sub: st.digest ? st.digest[0] : st.eq_plain_read,
      view: 'journey',
      target: st.id,
      haystack: `${st.id} stop ${st.num} ${st.title} ${(st.digest || []).join(' ')} ${st.history ? st.history.headline + ' ' + st.history.story : ''} ${subText}`.toLowerCase(),
    });
  });
  DATA.equations.forEach((eq) => {
    SEARCH_INDEX.push({
      group: 'Master Equations',
      badge: `Eq #${eq.num}`,
      title: eq.title,
      sub: eq.one_breath,
      view: 'equations',
      target: eq.id,
      haystack: `${eq.id} equation ${eq.num} ${eq.title} ${eq.one_breath} ${eq.books}`.toLowerCase(),
    });
  });
  (DATA.glossary || []).forEach((gt) => {
    SEARCH_INDEX.push({
      group: gt.cat === 'Physicist' ? 'Historical Physicists' : 'QFT Concepts & Symbols',
      badge: gt.cat,
      title: gt.term,
      sub: gt.plain,
      view: 'journey',
      target: gt.stop,
      haystack: `${gt.term} ${(gt.aliases || []).join(' ')} ${gt.tex} ${gt.plain} ${gt.history}`.toLowerCase(),
    });
  });

  const SUGGESTION_CHIPS = ['off-shell', 'Ward identity', 'Schwinger', 'asymptotic freedom'];
  let currentSearchHits = [];

  window.openSearchDialog = function (tab = 'search') {
    window.closeGlossPopover(false);
    const dlg = document.getElementById('searchDialog');
    if (!dlg) return;
    state.searchTab = tab;
    syncSearchTabs();
    renderSearchDialogResults();
    if (!dlg.open) dlg.showModal();
    const inp = document.getElementById('searchInput');
    if (inp && tab === 'search') {
      inp.focus();
      inp.select();
    }
  };

  window.setSearchTab = function (tab) {
    state.searchTab = tab;
    syncSearchTabs();
    renderSearchDialogResults();
  };

  function syncSearchTabs() {
    const sBtn = document.getElementById('stab-search');
    const azBtn = document.getElementById('stab-az');
    if (sBtn) {
      sBtn.setAttribute('aria-selected', state.searchTab === 'search' ? 'true' : 'false');
      sBtn.setAttribute('aria-pressed', state.searchTab === 'search' ? 'true' : 'false');
    }
    if (azBtn) {
      azBtn.setAttribute('aria-selected', state.searchTab === 'az' ? 'true' : 'false');
      azBtn.setAttribute('aria-pressed', state.searchTab === 'az' ? 'true' : 'false');
    }
  }

  window.applySearchChip = function (chipText) {
    const inp = document.getElementById('searchInput');
    state.searchTab = 'search';
    state.searchQuery = chipText;
    state.searchActiveIdx = 0;
    if (inp) {
      inp.value = chipText;
      inp.focus();
    }
    syncSearchTabs();
    renderSearchDialogResults();
  };

  window.activateSearchHit = function (idx) {
    const hit = currentSearchHits[idx];
    if (!hit) return;
    const dlg = document.getElementById('searchDialog');
    if (dlg && dlg.open) dlg.close();
    window.switchView(hit.view, hit.target, true);
    announce(`Jumped to ${hit.title}`);
  };

  function renderSearchDialogResults() {
    const box = document.getElementById('searchResults');
    if (!box) return;

    if (state.searchTab === 'az') {
      const sorted = [...(DATA.glossary || [])].sort((a, b) => a.term.localeCompare(b.term));
      box.innerHTML = sorted.map((gt) => `
        <div class="eq-meta-box" style="display:grid;gap:6px;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <div>
              <strong style="font-size:16.5px;">${esc(gt.term)}</strong>
              <span class="pill-tag" style="margin:0 0 0 6px;">${esc(gt.cat)}</span>
            </div>
            <button type="button" class="tool-pill" onclick="document.getElementById('searchDialog').close();switchView('journey', '${esc(gt.stop)}', true)">${esc(gt.stop.toUpperCase())} →</button>
          </div>
          <div style="overflow-x:auto;">${texHTML(gt.tex, false)}</div>
          <p style="margin:0;font-size:15px;color:var(--ink);">${esc(gt.plain)}</p>
          <p style="margin:0;font-size:14.5px;color:var(--ink-2);"><strong>History:</strong> ${esc(gt.history)}</p>
        </div>
      `).join('');
      return;
    }

    const q = state.searchQuery.trim().toLowerCase();
    const tokens = q ? q.split(/\s+/).filter(Boolean) : [];
    const matched = tokens.length
      ? SEARCH_INDEX.filter((item) => tokens.every((tk) => item.haystack.includes(tk)))
      : SEARCH_INDEX.slice(0, 12);

    currentSearchHits = matched.slice(0, 28);
    if (state.searchActiveIdx >= currentSearchHits.length) state.searchActiveIdx = 0;

    if (!currentSearchHits.length) {
      box.innerHTML = `
        <div class="eq-meta-box" style="padding:18px;">
          <strong style="display:block;font-size:16px;margin-block-end:6px;">No matches for “${esc(state.searchQuery)}”</strong>
          <p style="font-size:15px;color:var(--ink-2);margin-block-end:10px;">Try one of these core QFT concepts or browse the A–Z Glossary tab above:</p>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            ${SUGGESTION_CHIPS.map((ch) => `<button type="button" class="tool-pill" onclick="applySearchChip('${esc(ch)}')">${esc(ch)}</button>`).join('')}
          </div>
        </div>
      `;
      return;
    }

    const groups = ['Stops & Subtopics', 'Master Equations', 'QFT Concepts & Symbols', 'Historical Physicists'];
    let htmlOut = '';
    let globalIdx = 0;
    const indexedByGroup = new Map();
    groups.forEach((g) => indexedByGroup.set(g, []));
    currentSearchHits.forEach((item) => {
      if (!indexedByGroup.has(item.group)) indexedByGroup.set(item.group, []);
      indexedByGroup.get(item.group).push(item);
    });

    const flatOrdered = [];
    groups.forEach((g) => {
      const arr = indexedByGroup.get(g) || [];
      if (!arr.length) return;
      htmlOut += `<div class="search-group-label">${esc(g)} (${arr.length})</div>`;
      arr.forEach((item) => {
        const myIdx = globalIdx++;
        flatOrdered.push(item);
        const sel = myIdx === state.searchActiveIdx ? 'true' : 'false';
        htmlOut += `
          <button type="button" class="search-hit" data-hit-idx="${myIdx}" aria-selected="${sel}" onclick="activateSearchHit(${myIdx})">
            <div>
              <strong style="display:block;font-size:15.5px;">${esc(item.title)}</strong>
              <span style="font-size:14.5px;color:var(--ink-2);">${esc(item.sub.slice(0, 125))}${item.sub.length > 125 ? '…' : ''}</span>
            </div>
            <span class="pill-tag" style="margin:0;flex-shrink:0;">${esc(item.badge)}</span>
          </button>
        `;
      });
    });
    currentSearchHits = flatOrdered;
    box.innerHTML = htmlOut;
  }

  const searchInputEl = document.getElementById('searchInput');
  if (searchInputEl) {
    searchInputEl.addEventListener('input', (ev) => {
      state.searchQuery = ev.target.value;
      state.searchActiveIdx = 0;
      if (state.searchTab !== 'search') {
        state.searchTab = 'search';
        syncSearchTabs();
      }
      renderSearchDialogResults();
    });
    searchInputEl.addEventListener('keydown', (ev) => {
      if (state.searchTab !== 'search' || !currentSearchHits.length) return;
      if (ev.key === 'ArrowDown') {
        ev.preventDefault();
        state.searchActiveIdx = (state.searchActiveIdx + 1) % currentSearchHits.length;
        renderSearchDialogResults();
      } else if (ev.key === 'ArrowUp') {
        ev.preventDefault();
        state.searchActiveIdx = (state.searchActiveIdx - 1 + currentSearchHits.length) % currentSearchHits.length;
        renderSearchDialogResults();
      } else if (ev.key === 'Enter') {
        ev.preventDefault();
        window.activateSearchHit(state.searchActiveIdx);
      }
    });
  }

  /* ======================================================================
     DIALOG LIGHT-DISMISS FALLBACK & GLOBAL KEYBOARD SHORTCUTS
     ====================================================================== */
  if (typeof HTMLDialogElement !== 'undefined' && !('closedBy' in HTMLDialogElement.prototype)) {
    const outside = (e, dialog) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    document.querySelectorAll('dialog[closedby="any"]').forEach((dialog) => {
      let pressedOutside = false;
      dialog.addEventListener('pointerdown', (e) => { pressedOutside = outside(e, dialog); });
      dialog.addEventListener('pointerup', (e) => { if (pressedOutside && outside(e, dialog)) dialog.close(); });
    });
  }

  window.addEventListener('keydown', (ev) => {
    if (ev.key === 'Escape' && isGlossOpen()) {
      ev.preventDefault();
      window.closeGlossPopover(true);
      return;
    }
    const tag = ev.target && ev.target.tagName;
    const inEditable = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (ev.target && ev.target.isContentEditable);
    if (inEditable) return;

    if (ev.key === '/' && !ev.metaKey && !ev.ctrlKey && !ev.altKey) {
      ev.preventDefault();
      window.openSearchDialog('search');
      return;
    }
    const anyModalOpen = document.querySelector('dialog[open]');
    if (anyModalOpen) return;

    if (state.view === 'journey' && state.journeyMode === 'card') {
      if (ev.key === 'ArrowRight') window.goToStop(state.stopIdx + 1);
      if (ev.key === 'ArrowLeft') window.goToStop(state.stopIdx - 1);
    }
  });

  /* ======================================================================
     HASH ROUTER & BOOT (SYNCHRONOUS FIRST PAINT — LOCAL KATEX DEFERRED)
     ====================================================================== */
  function applyHash() {
    const raw = (location.hash || '').replace(/^#/, '');
    syncMetricButtonOnly();
    syncProgressUI();
    if (!raw) {
      ensureViewRendered('overview');
      return;
    }
    const [v, sub] = raw.split('/');
    if (VIEW_ORDER.includes(v)) {
      window.switchView(v, sub || null, false);
    } else {
      ensureViewRendered('overview');
    }
  }
  window.addEventListener('hashchange', applyHash);

  syncThemeButton();
  applyHash();
})();
"""
