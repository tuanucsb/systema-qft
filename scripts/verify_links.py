#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build-time external URL validator for Systema Camporum v2.

Checks every external URL across all 24 Journey stops, 10 Master Equations,
Empirical Ledger rows, and 6-Book Compendium entries:
1. Enforces valid https:// URL structure and >= 3 curated reading links on every stop and equation.
2. When --live is passed (or by default), probes each unique URL via curl with a browser User-Agent:
   - 2xx / 3xx -> PASS
   - 403 / 429 on publisher domains (doi.org, cambridge.org,aps.org, nature.com, science.org) -> WARN (bot-protected)
   - 404 / 410 / 5xx / 000 -> FAIL (exits non-zero)
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.data_journey import JOURNEY_STOPS  # noqa: E402
from src.data_equations import MASTER_EQUATIONS  # noqa: E402
from src.data_tree_and_how import EMPIRICAL_LEDGER, BOOKS_COMPENDIUM  # noqa: E402

BOT_PROTECTED_HOSTS = (
    "doi.org",
    "journals.aps.org",
    "cambridge.org",
    "www.cambridge.org",
    "nature.com",
    "www.nature.com",
    "science.org",
    "www.science.org",
)


def collect_urls():
    urls = set()
    errors = []

    for st in JOURNEY_STOPS:
        readings = st.get("readings", [])
        if len(readings) < 3:
            errors.append(f'{st["id"]} has only {len(readings)} readings (expected >= 3)')
        for r in readings:
            urls.add(r["url"])
            if "#page=" in r["url"] and "ms-qft-DRAFT.pdf" in r["url"]:
                errors.append(f'{st["id"]} uses fragile #page= fragment on Srednicki PDF: {r["url"]}')

    for eq in MASTER_EQUATIONS:
        readings = eq.get("readings", [])
        if len(readings) < 3:
            errors.append(f'{eq["id"]} has only {len(readings)} readings (expected >= 3)')
        for r in readings:
            urls.add(r["url"])

    for row in EMPIRICAL_LEDGER:
        urls.add(row["url"])

    for bk in BOOKS_COMPENDIUM:
        urls.add(bk["url"])
        if "url2" in bk:
            urls.add(bk["url2"])

    for u in sorted(urls):
        parsed = urlparse(u)
        if parsed.scheme != "https" or not parsed.netloc:
            errors.append(f"Invalid non-HTTPS URL: {u}")

    return sorted(urls), errors


def probe_url(url: str):
    ua = "SystemaCamporum/2.0 (https://tuanucsb.github.io/systema-qft/)"
    cmd = [
        "curl", "-sIL", "-o", "/dev/null", "-w", "%{http_code}",
        "--max-time", "12", "-A", ua, url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    code = (res.stdout or "000").strip()
    if not code.startswith(("2", "3")):
        cmd_get = [
            "curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}",
            "--max-time", "15", "-A", ua, url,
        ]
        res2 = subprocess.run(cmd_get, capture_output=True, text=True)
        code2 = (res2.stdout or "000").strip()
        if code2 != "000":
            code = code2
    return url, code


def main():
    offline_only = "--offline" in sys.argv
    urls, schema_errors = collect_urls()
    if schema_errors:
        for err in schema_errors:
            print(f"SCHEMA FAIL: {err}", file=sys.stderr)
        sys.exit(1)

    print(f"Validated URL syntax & reading counts across 24 stops + 10 equations ({len(urls)} unique HTTPS URLs).")
    if offline_only:
        return

    dead = []
    warned = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(probe_url, u) for u in urls]
        for f in as_completed(futs):
            u, code = f.result()
            host = urlparse(u).netloc.lower()
            if code.startswith(("2", "3")):
                print(f"  [OK {code}] {u}")
            elif code in ("403", "429") and any(h in host for h in BOT_PROTECTED_HOSTS):
                warned.append((u, code))
                print(f"  [WARN {code} bot-guard] {u}")
            else:
                dead.append((u, code))
                print(f"  [FAIL {code}] {u}", file=sys.stderr)

    print(f"\nSummary: {len(urls) - len(dead) - len(warned)} OK, {len(warned)} publisher-bot-guarded, {len(dead)} failed.")
    if dead:
        sys.exit(1)


if __name__ == "__main__":
    main()
