#!/usr/bin/env node
/**
 * Playwright Desktop (1440x900) & Mobile (375x812) E2E Verification Suite for Systema Camporum v2.
 * Runs with external network completely blocked to verify 100% local vendored KaTeX + offline resilience.
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');

const requireFromTank = createRequire(
  process.env.PLAYWRIGHT_PACKAGE_JSON || path.resolve(ROOT, '..', 'world-tank-atlas', 'package.json'),
);
const { chromium } = requireFromTank('playwright');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2',
  '.json': 'application/json; charset=utf-8',
};

function startStaticServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const cleanPath = decodeURIComponent((req.url || '/').split('?')[0]);
      const rel = cleanPath === '/' ? '/index.html' : cleanPath;
      const filePath = path.join(ROOT, rel);
      if (!filePath.startsWith(ROOT) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
        res.writeHead(404);
        res.end('Not found');
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, baseUrl: `http://127.0.0.1:${addr.port}` });
    });
  });
}

async function main() {
  const { server, baseUrl } = await startStaticServer();
  const browser = await chromium.launch({ headless: true });
  const consoleErrors = [];
  const pageErrors = [];

  try {
    const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const externalBadRequests = [];
    // Simulate offline / corporate firewall: fulfill optional Google Fonts CSS empty, reject any external script/KaTeX!
    await context.route('**/*', (route) => {
      const url = route.request().url();
      if (url.startsWith(baseUrl) || url.startsWith('data:')) {
        route.continue();
      } else if (url.startsWith('https://fonts.googleapis.com/') || url.startsWith('https://fonts.gstatic.com/')) {
        route.fulfill({ status: 200, contentType: 'text/css', body: '' });
      } else {
        externalBadRequests.push(url);
        route.abort();
      }
    });

    const page = await context.newPage();
    page.on('console', (msg) => {
      if (msg.type() === 'error') consoleErrors.push(msg.text());
    });
    page.on('pageerror', (err) => {
      pageErrors.push(err.message);
    });

    await page.goto(baseUrl, { waitUntil: 'domcontentloaded' });

    // 1. Sticky Header Single-Row Budget & 3-Door Onboarding
    const headBox = await page.locator('.site-head').boundingBox();
    assert.ok(headBox && headBox.height <= 58, `Expected single-row sticky header <= 58px, got ${headBox?.height}`);
    assert.equal(await page.locator('.goal-door').count(), 3, 'Expected 3 Goal Doors on Overview');
    assert.ok((await page.locator('#floorDetail .katex').count()) >= 1, 'Expected synchronous local KaTeX on Overview Floor 1');

    // Click Door 1 -> Journey Stop 01
    await page.locator('.goal-door').first().click();
    await page.waitForSelector('#view-journey:not([hidden]) .lesson-spine');

    // 2. Variant A 6-Beat Spine, First-Occurrence Glossary Rule & Math-Span Safety
    const beatCount = await page.locator('#stopCardMount .lesson-beat').count();
    assert.equal(beatCount, 6, `Expected 6 student beats on Stop 01, got ${beatCount}`);

    const glossAudit = await page.evaluate(() => {
      const mount = document.getElementById('stopCardMount');
      const btns = [...mount.querySelectorAll('.gloss-term')];
      const gids = btns.map((b) => b.dataset.gid);
      const uniqueGids = new Set(gids);
      const insideKatex = mount.querySelectorAll('.katex .gloss-term').length;
      const insideSummary = mount.querySelectorAll('summary .gloss-term').length;
      const insideQuiz = document.querySelectorAll('.quiz-opt .gloss-term').length;
      return { total: btns.length, unique: uniqueGids.size, insideKatex, insideSummary, insideQuiz };
    });
    assert.ok(glossAudit.total >= 4, `Expected >= 4 auto-linked glossary terms on Stop 01, got ${glossAudit.total}`);
    assert.equal(glossAudit.total, glossAudit.unique, 'Each glossary ID must be underlined at most once per stop card');
    assert.equal(glossAudit.insideKatex, 0, 'Glossary buttons must NEVER be injected inside KaTeX math');
    assert.equal(glossAudit.insideSummary, 0, 'Glossary buttons must NEVER be injected inside <summary>');
    assert.equal(glossAudit.insideQuiz, 0, 'Glossary buttons must NEVER be injected inside .quiz-opt buttons');

    // 3. Singleton Popover Open, Viewport Clamping, KaTeX Math & Esc Focus Restore
    const firstGloss = page.locator('#stopCardMount .gloss-term').first();
    await firstGloss.click();
    const popBox = await page.locator('#glossPopover').boundingBox();
    assert.ok(popBox && popBox.width > 180, 'Expected #glossPopover to open visibly');
    assert.ok(popBox.x >= 12 && popBox.x + popBox.width <= 1440 - 12, `Popover out of horizontal bounds: ${JSON.stringify(popBox)}`);
    assert.ok((await page.locator('#glossPopover .katex').count()) >= 1, 'Expected KaTeX rendered inside #glossPopover');

    await page.keyboard.press('Escape');
    const focusRestored = await page.evaluate(() => document.activeElement?.classList.contains('gloss-term'));
    assert.equal(focusRestored, true, 'Pressing Escape must restore focus to the triggering .gloss-term button');

    // 4. Mark Stop Complete Persistence, Collapsible 8-Part Field Board & Grad Proof Badge
    await page.locator('#stopCardMount button:has-text("Mark Complete")').first().click();
    assert.match(await page.locator('#progressCountBadge').textContent(), /Completed:\s*1\s*\/\s*24/);
    await page.reload({ waitUntil: 'domcontentloaded' });
    await page.waitForSelector('#view-journey:not([hidden]) .lesson-spine');
    assert.match(await page.locator('#progressCountBadge').textContent(), /Completed:\s*1\s*\/\s*24/);

    const boardDrawer = page.locator('#stopCardMount details.board-drawer');
    assert.equal(await boardDrawer.evaluate((el) => el.open), false, '8-Part Field Board should start collapsed');
    await boardDrawer.locator('summary').click();
    assert.equal(await boardDrawer.locator('.board-slot').count(), 8, 'Expanding board drawer should show all 8 slots');
    assert.match(await page.locator('#stopCardMount details.grad-drawer summary').textContent(), /West Coast proof/);

    // 5. Equation Dissector Two-Way Chunk <-> Symbol Row Highlighting & Metric Switch
    await page.locator('button.nav-link[data-nav-view="equations"]').click();
    await page.waitForSelector('#view-equations:not([hidden]) .sym-table');

    await page.locator('#eqDissectorMount .sym-row-interactive[data-cidx="2"]').first().click();
    assert.equal(
      await page.locator('#eqDissectorMount .eq-chunk[data-chunk-btn="2"]').getAttribute('aria-pressed'),
      'true',
      'Clicking Symbol Table row for chunk 2 must highlight formula chunk 2'
    );

    await page.locator('#eqDissectorMount .eq-chunk[data-chunk-btn="4"]').click();
    const activeRowCidx = await page.locator('#eqDissectorMount .sym-row-interactive.is-active').first().getAttribute('data-cidx');
    assert.equal(activeRowCidx, '4', 'Clicking formula chunk 4 must highlight matching Symbol Table row');

    // Flip Metric Switch (+ - - -) -> (- + + +)
    await page.locator('#metricBtn').click();
    assert.equal(await page.locator('#metricBtn').getAttribute('aria-pressed'), 'true');

    // 6.Printable 10-Equation Cheat-Sheet Mount
    const printCount = await page.evaluate(() => {
      window.mountPrintAllEquations();
      const cards = document.querySelectorAll('#printAllEquations .print-eq-card').length;
      const tables = document.querySelectorAll('#printAllEquations .sym-table').length;
      const katexNodes = document.querySelectorAll('#printAllEquations .katex').length;
      return { cards, tables, katexNodes };
    });
    assert.equal(printCount.cards, 10, 'Print container must mount all 10 Master Equations');
    assert.equal(printCount.tables, 10, 'Print container must mount all 10 complete Symbol Tables');
    assert.ok(printCount.katexNodes >= 50, 'Print container must render KaTeX formulas and symbols');

    // 7. Command-Palette `/` Search, Warm 0-Result Chips & A-Z Glossary Tab
    await page.keyboard.press('/');
    await page.waitForSelector('#searchDialog[open]');
    await page.locator('#searchInput').fill('zzz_no_such_qft_term');
    assert.equal(await page.locator('#searchResults .tool-pill').count(), 4, '0-result search must display 4 suggestion chips');

    await page.locator('#searchResults .tool-pill:has-text("Schwinger")').click();
    assert.ok((await page.locator('#searchResults .search-hit').count()) >= 1, 'Clicking suggestion chip must populate hits');

    await page.locator('#stab-az').click();
    assert.ok((await page.locator('#searchResults .eq-meta-box').count()) >= 65, 'A-Z tab must list all >= 65 glossary/physicist entries');

    await page.locator('#stab-search').click();
    await page.locator('#searchInput').press('Enter');
    assert.equal(await page.locator('#searchDialog').evaluate((d) => d.open), false, 'Enter on search hit must close dialog and navigate');

    // 8. Tree Keyboard SVG + #nodeDialog KaTeX & Labs Orientation
    await page.locator('button.nav-link[data-nav-view="tree"]').click();
    await page.waitForSelector('#view-tree:not([hidden]) #treeSvgMount svg');
    const secondNode = page.locator('#treeSvgMount g[role="button"]').nth(1);
    await secondNode.focus();
    await page.keyboard.press('Enter');
    await page.locator('#treeInspectorMount button:has-text("Open Modal Dossier")').click();
    await page.waitForSelector('#nodeDialog[open]');
    assert.ok((await page.locator('#nodeDialogBody .katex').count()) >= 1, '#nodeDialog must render KaTeX on open');
    await page.locator('#nodeDialog button:has-text("Close")').click();

    await page.locator('button.nav-link[data-nav-view="labs"]').click();
    await page.waitForSelector('#view-labs:not([hidden]) #labOrientMount');
    assert.match(await page.locator('#labOrientMount').textContent(), /What you are looking at:/);

    // 9. Mobile 375x812 Viewport Audit (1-Row Scrubber, Above-the-Fold Title, Docked Bottom-Sheet Popover, Accessible Tree Cards)
    await page.setViewportSize({ width: 375, height: 812 });
    await page.locator('.mob-btn[data-nav-view="journey"]').click();
    await page.waitForSelector('#view-journey:not([hidden]) .lesson-spine');

    const mobileAudit = await page.evaluate(() => {
      const overflow = document.documentElement.scrollWidth - window.innerWidth;
      const h2Rect = document.querySelector('#stopCardMount h2').getBoundingClientRect();
      return { overflow, h2Top: h2Rect.top };
    });
    assert.ok(mobileAudit.overflow <= 1, `Expected zero mobile horizontal overflow, got +${mobileAudit.overflow}px`);
    assert.ok(mobileAudit.h2Top < 540, `Expected Stop title visible above mobile fold, got top=${mobileAudit.h2Top}px`);

    await page.locator('#stopCardMount .gloss-term').first().click();
    const mobPopBox = await page.locator('#glossPopover').boundingBox();
    assert.ok(mobPopBox && mobPopBox.width >= 320 && mobPopBox.y + mobPopBox.height <= 812, `Expected docked mobile bottom sheet, got ${JSON.stringify(mobPopBox)}`);
    await page.locator('#glossPopover .gloss-close-mob').click();

    await page.locator('.mob-btn[data-nav-view="tree"]').click();
    await page.waitForSelector('#view-tree:not([hidden])');
    const treeCardsVisible = await page.locator('#treeCardsMount').isVisible();
    const treeSvgHidden = !(await page.locator('.tree-svg-card').isVisible());
    assert.equal(treeCardsVisible, true, 'On <820px mobile, Act-grouped accessible Tree cards must be visible by default');
    assert.equal(treeSvgHidden, true, 'On <820px mobile, 980px SVG card must be hidden until toggled');
    await page.locator('#treeToggleSvgBtn').click();
    assert.equal(await page.locator('.tree-svg-card').isVisible(), true, 'Tapping View Full 980px Cladogram must reveal SVG');

    assert.equal(externalBadRequests.length, 0, `Unexpected external CDN/script requests: ${externalBadRequests.join('; ')}`);
    assert.equal(consoleErrors.length, 0, `Unexpected console errors: ${consoleErrors.join('; ')}`);
    assert.equal(pageErrors.length, 0, `Unexpected page errors: ${pageErrors.join('; ')}`);

    console.log('ALL 9 DESKTOP (1440x900) + MOBILE (375x812) PLAYWRIGHT E2E FLOWS PASSED WITH 0 ERRORS!');
    await context.close();
  } finally {
    await browser.close();
    server.close();
  }
}

main().catch((err) => {
  console.error('E2E SUITE FAILED:', err);
  process.exit(1);
});
