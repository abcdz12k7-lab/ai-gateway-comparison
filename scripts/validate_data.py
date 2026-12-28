#!/usr/bin/env python3
"""Validate ai-gateway-comparison data files (stdlib only)."""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
COMPARISONS = ROOT / "comparisons"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https://[^\s<>\"')]+$")
BOOLS = {True, False, None}
PRICING_HEADER = ["provider", "plan", "price", "currency", "billing_unit", "notes", "source_url", "verified_on"]
REQUIRED_COMPARISONS = [
    "prorouter-vs-openrouter.md",
    "prorouter-vs-litellm.md",
    "prorouter-vs-portkey.md",
    "prorouter-vs-vercel.md",
    "prorouter-vs-cloudflare.md",
]


def load(name: str):
    with (DATA / name).open(encoding="utf-8") as fh:
        return json.load(fh)


def is_url(value) -> bool:
    return isinstance(value, str) and bool(URL_RE.match(value))


def is_date(value) -> bool:
    return isinstance(value, str) and bool(DATE_RE.match(value))


def collect_urls(providers: dict, capabilities: dict) -> set[str]:
    urls: set[str] = set()
    for p in providers["providers"]:
        for key in ("website", "docs", "pricing_url"):
            if p.get(key):
                urls.add(p[key])
        urls.update(p["sources"])
    for name in ("pricing.csv",):
        with (DATA / name).open(encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                urls.add(row["source_url"])
    for f in COMPARISONS.glob("*.md"):
        urls.update(re.findall(r"https://[^\s<>\"')\]]+", f.read_text(encoding="utf-8")))
    return {u for u in urls if not u.endswith("...")}

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true")
    parser.add_argument("--timeout", type=float, default=20.0)
    args = parser.parse_args(argv)
    errors = []
    providers = load("providers.json")
    capabilities = load("capabilities.json")
    if providers.get("schema_version") != 1 or capabilities.get("schema_version") != 1:
        errors.append("schema_version must be 1 in both JSON files")
    slugs = {}
    for p in providers.get("providers", []):
        w = "provider '%s'" % p.get("slug")
        if not re.match(r"^[a-z0-9-]+$", str(p.get("slug", ""))):
            errors.append(w + ": invalid slug")
        if p["slug"] in slugs:
            errors.append(w + ": duplicate slug")
        slugs[p["slug"]] = p
        for key in ("name", "company", "website"):
            if not isinstance(p.get(key), str) or not p[key]:
                errors.append("%s: %s must be a non-empty string" % (w, key))
        for key in ("website", "docs", "pricing_url"):
            if p.get(key) is not None and not is_url(p[key]):
                errors.append("%s: %s must be an https URL or null" % (w, key))
        if not p.get("sources") or not all(is_url(s) for s in p["sources"]):
            errors.append(w + ": sources must be a non-empty list of https URLs")
        if not is_date(p.get("verified_on")):
            errors.append(w + ": verified_on must be YYYY-MM-DD")
        if not isinstance(p.get("maintained_by_project"), bool):
            errors.append(w + ": maintained_by_project must be a boolean")
    caps = {c["slug"]: c for c in capabilities.get("capabilities", [])}
    if set(caps) != set(slugs):
        errors.append("capabilities slugs must match providers exactly (missing: %s; extra: %s)" % (sorted(set(slugs) - set(caps)), sorted(set(caps) - set(slugs))))
    for slug, c in caps.items():
        for key in ("openai_compatible", "anthropic_compatible", "streaming", "tool_calling", "self_hosted_option", "free_tier", "byok"):
            if c.get(key) not in BOOLS:
                errors.append("capabilities '%s': %s must be true/false/null" % (slug, key))
        if not c.get("notes") or not is_date(c.get("verified_on")):
            errors.append("capabilities '%s': notes and verified_on are required" % slug)
    with (DATA / "pricing.csv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
        if rows and list(rows[0].keys()) != PRICING_HEADER:
            errors.append("pricing.csv header must be %s" % PRICING_HEADER)
    for i, row in enumerate(rows, 2):
        if row["provider"] not in slugs:
            errors.append("pricing.csv row %d: unknown provider '%s'" % (i, row["provider"]))
        if not is_url(row["source_url"]) or not is_date(row["verified_on"]):
            errors.append("pricing.csv row %d: invalid source_url or verified_on" % i)
        if not row["price"] or not row["currency"]:
            errors.append("pricing.csv row %d: price and currency are required" % i)
    for name in REQUIRED_COMPARISONS:
        path = COMPARISONS / name
        if not path.exists():
            errors.append("missing comparison: comparisons/%s" % name)
            continue
        text = path.read_text(encoding="utf-8")
        if "verified" not in text.lower() or "http" not in text:
            errors.append("comparisons/%s: must include verification dates and source links" % name)
        if re.search(r"\bTODO\b|\bTBD\b|lorem ipsum", text, re.I):
            errors.append("comparisons/%s: contains placeholder text" % name)
    if errors:
        print("Validation failed:")
        for e in errors:
            print("  - " + e)
        return 1
    print("Data OK: %d providers, %d capability records, %d pricing rows, %d comparison pages." % (len(slugs), len(caps), len(rows), len(list(COMPARISONS.glob('*.md')))))

    if args.online:
        urls = sorted(collect_urls(providers, capabilities))
        import concurrent.futures
        def check(url):
            req = urllib.request.Request(url, method="GET", headers={"User-Agent": "ai-gateway-comparison-link-check/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=args.timeout) as r:
                    return url, "ok %d" % r.status
            except urllib.error.HTTPError as e:
                return url, "error HTTP %d" % e.code
            except Exception as e:
                return url, "error %s" % e
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(check, urls))
        failed = [(u, s) for u, s in results if not s.startswith("ok")]
        print("Checked %d unique URLs; %d failed." % (len(results), len(failed)))
        for u, s in failed:
            print("  - %s: %s" % (s, u))
        if failed:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())