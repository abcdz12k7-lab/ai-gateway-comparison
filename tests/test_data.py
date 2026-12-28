import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_data  # noqa: E402


def test_offline_validation_passes():
    assert validate_data.main([]) == 0


def test_provider_and_capability_slugs_match():
    providers = validate_data.load("providers.json")
    capabilities = validate_data.load("capabilities.json")
    p_slugs = {p["slug"] for p in providers["providers"]}
    c_slugs = {c["slug"] for c in capabilities["capabilities"]}
    assert p_slugs == c_slugs


def test_capability_values_are_never_guessed():
    capabilities = validate_data.load("capabilities.json")
    keys = ("openai_compatible", "anthropic_compatible", "streaming", "tool_calling", "self_hosted_option", "free_tier", "byok")
    for cap in capabilities["capabilities"]:
        for key in keys:
            assert cap[key] in (True, False, None), f"{cap['slug']}.{key} must be true/false/null"
        assert cap["notes"], f"{cap['slug']} must document why values are what they are"


def test_pricing_rows_are_sourced_and_dated():
    providers = {p["slug"] for p in validate_data.load("providers.json")["providers"]}
    with (ROOT / "data" / "pricing.csv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert rows, "pricing.csv must not be empty"
    for row in rows:
        assert row["provider"] in providers, f"unknown provider {row['provider']}"
        assert row["source_url"].startswith("https://"), row
        validate_data.is_date(row["verified_on"])


def test_comparison_pages_are_complete():
    for name in validate_data.REQUIRED_COMPARISONS:
        text = (ROOT / "comparisons" / name).read_text(encoding="utf-8")
        assert "Disclosure" in text, name
        assert "2026-12-28" in text, name
        assert "https://" in text, name


def test_no_placeholder_text_anywhere():
    for path in list((ROOT / "comparisons").glob("*.md")) + [ROOT / "README.md", ROOT / "METHODOLOGY.md"]:
        text = path.read_text(encoding="utf-8")
        assert "TODO" not in text and "TBD" not in text, path.name


def test_prorouter_disclosure_is_present():
    data = validate_data.load("providers.json")
    prorouter = next(p for p in data["providers"] if p["slug"] == "prorouter")
    assert prorouter["maintained_by_project"] is True
    assert "Aixphonic" in data["disclosure"]
