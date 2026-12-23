#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Automated Build, Schema, Foreign-Key, XML SVG & Strict KaTeX Test Suite for Systema Camporum v2."""
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build_systema_qft  # noqa: E402
from src.data_equations import MASTER_EQUATIONS  # noqa: E402
from src.data_glossary import GLOSSARY_TERMS, SYMBOLS_REGISTRY  # noqa: E402
from src.data_journey import JOURNEY_STOPS  # noqa: E402
from src.data_overview import FIVE_FLOORS, LAB_GUIDES, THREE_DOORS, VIEW_GUIDES  # noqa: E402
from src.data_tree_and_how import TREE_NODES  # noqa: E402

INLINE_MATH_RE = re.compile(r"\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]")


def find_node_bin() -> str:
    found = shutil.which("node")
    if found:
        return found
    nvm_nodes = sorted((Path.home() / ".nvm" / "versions" / "node").glob("*/bin/node"))
    if nvm_nodes:
        return str(nvm_nodes[-1])
    raise RuntimeError("node binary not found for strict KaTeX validation")


class TestSystemaCamporumV2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build_systema_qft.main()

    def test_build_artifacts_and_vendored_katex_exist(self):
        self.assertTrue((ROOT / "index.html").is_file())
        self.assertTrue((ROOT / "assets" / "app.js").is_file())
        self.assertTrue((ROOT / "assets" / "katex" / "katex.min.js").is_file())
        self.assertTrue((ROOT / "assets" / "katex" / "katex.min.css").is_file())
        self.assertTrue((ROOT / "assets" / "katex" / "contrib" / "auto-render.min.js").is_file())
        woff2_files = list((ROOT / "assets" / "katex" / "fonts").glob("*.woff2"))
        self.assertGreaterEqual(len(woff2_files), 15)

        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("cdn.jsdelivr.net/npm/katex", html)
        self.assertIn('href="assets/katex/katex.min.css"', html)
        self.assertIn('src="assets/katex/katex.min.js"', html)
        self.assertIn('src="assets/app.js"', html)

    def test_svg_deduplication_and_xml_validity(self):
        svg_files = sorted((ROOT / "plates").glob("*.svg"))
        self.assertEqual(len(svg_files), 12)
        for svg_path in svg_files:
            ET.fromstring(svg_path.read_text(encoding="utf-8"))

        html = (ROOT / "index.html").read_text(encoding="utf-8")
        m = re.search(r'<script id="sc-data" type="application/json">([\s\S]*?)</script>', html)
        self.assertIsNotNone(m)
        payload = json.loads(m.group(1))
        self.assertEqual(len(payload["plates"]), 12)
        for p in payload["plates"]:
            self.assertNotIn("svg", p, "Duplicate raw SVG string must not be serialized in #sc-data JSON")

    def test_schema_and_foreign_key_integrity(self):
        self.assertEqual(len(JOURNEY_STOPS), 24)
        self.assertEqual(len(MASTER_EQUATIONS), 10)
        self.assertEqual(len(TREE_NODES), 28)
        self.assertGreaterEqual(len(GLOSSARY_TERMS), 65)
        self.assertEqual(len(THREE_DOORS), 3)
        self.assertEqual(set(VIEW_GUIDES.keys()), {"overview", "journey", "equations", "tree", "labs", "how"})
        self.assertEqual(set(LAB_GUIDES.keys()), {"units", "poles", "feynman", "rg", "higgs"})

        # Verify legacy duplicated fields were cleanly replaced
        for st in JOURNEY_STOPS:
            self.assertNotIn("plain_hook", st)
            self.assertNotIn("book_merge", st)
            self.assertNotIn("eq_terms", st)

        # Negative test: injecting a bogus sym_id must raise ValueError in validate_build_data
        orig_rows = copy.deepcopy(JOURNEY_STOPS[0]["symbol_rows"])
        try:
            JOURNEY_STOPS[0]["symbol_rows"].append({"sym_id": "sym-nonexistent-typo"})
            with self.assertRaises(ValueError):
                build_systema_qft.validate_build_data()
        finally:
            JOURNEY_STOPS[0]["symbol_rows"] = orig_rows

    def test_offline_url_syntax_and_reading_counts(self):
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verify_links.py"), "--offline"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stderr)

    def test_strict_katex_all_expressions(self):
        expressions = []

        for sid, sym in SYMBOLS_REGISTRY.items():
            expressions.append({"ctx": f"symbol:{sid}:west", "tex": sym["west"], "display": False})
            expressions.append({"ctx": f"symbol:{sid}:east", "tex": sym["east"], "display": False})

        for gt in GLOSSARY_TERMS:
            expressions.append({"ctx": f"glossary:{gt['id']}", "tex": gt["tex"], "display": False})

        for fl in FIVE_FLOORS:
            expressions.append({"ctx": f"floor:{fl['num']}:west", "tex": fl["eq_west"], "display": True})
            expressions.append({"ctx": f"floor:{fl['num']}:east", "tex": fl["eq_east"], "display": True})

        for nd in TREE_NODES:
            expressions.append({"ctx": f"tree:{nd['id']}", "tex": nd["eq"], "display": True})

        for st in JOURNEY_STOPS:
            expressions.append({"ctx": f"{st['id']}:eq_west", "tex": st["eq_west"], "display": True})
            expressions.append({"ctx": f"{st['id']}:eq_east", "tex": st["eq_east"], "display": True})
            for r_i, row in enumerate(st["symbol_rows"]):
                if "west" in row:
                    expressions.append({"ctx": f"{st['id']}:row{r_i}:west", "tex": row["west"], "display": False})
                if "east" in row:
                    expressions.append({"ctx": f"{st['id']}:row{r_i}:east", "tex": row["east"], "display": False})
            prose_blobs = (
                [sub["body"] for sub in st["subtopics"]]
                + st["grad_derivation"]
                + [st["exercise"]["solution"]]
            )
            for b_i, blob in enumerate(prose_blobs):
                for m in INLINE_MATH_RE.finditer(blob):
                    tex = m.group(1) if m.group(1) is not None else m.group(2)
                    disp = m.group(2) is not None
                    expressions.append({"ctx": f"{st['id']}:inline{b_i}", "tex": tex, "display": disp})

        for eq in MASTER_EQUATIONS:
            expressions.append({"ctx": f"{eq['id']}:lhs_west", "tex": eq["lhs_west"], "display": False})
            expressions.append({"ctx": f"{eq['id']}:lhs_east", "tex": eq["lhs_east"], "display": False})
            for c_i, ch in enumerate(eq["chunks"]):
                expressions.append({"ctx": f"{eq['id']}:chunk{c_i}:west", "tex": ch["west"], "display": False})
                expressions.append({"ctx": f"{eq['id']}:chunk{c_i}:east", "tex": ch["east"], "display": False})
            for r_i, row in enumerate(eq["symbol_rows"]):
                if "west" in row:
                    expressions.append({"ctx": f"{eq['id']}:row{r_i}:west", "tex": row["west"], "display": False})
                if "east" in row:
                    expressions.append({"ctx": f"{eq['id']}:row{r_i}:east", "tex": row["east"], "display": False})

        node_bin = find_node_bin()
        script = r"""
const fs = require('fs');
const katex = require('./assets/katex/katex.min.js');
const items = JSON.parse(fs.readFileSync(0, 'utf8'));
const failures = [];
for (const item of items) {
  try {
    katex.renderToString(item.tex, { displayMode: item.display, throwOnError: true, strict: false });
  } catch (err) {
    failures.push(`${item.ctx}: ${err.message} | TEX=${item.tex}`);
  }
}
if (failures.length) {
  console.error(failures.join('\n'));
  process.exit(1);
}
console.log(`Validated ${items.length} KaTeX expressions with throwOnError:true (0 errors).`);
"""
        proc = subprocess.run(
            [node_bin, "-e", script],
            input=json.dumps(expressions),
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            env={**os.environ},
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        print(proc.stdout.strip())


if __name__ == "__main__":
    unittest.main(verbosity=2)
