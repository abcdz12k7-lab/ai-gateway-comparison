# Methodology

This repository compares AI gateways using only verifiable, official information. It is maintained by ProRouter / Aixphonic, which operates ProRouter — one of the compared products. The rules below exist so readers can trust the pages.

## Evidence rules

1. **Official sources only.** Every claim links to the vendor's own website, documentation, pricing page, or official repository. No third-party reviews, aggregators, or social posts are used as evidence.
2. **Verification dates.** Every record in `data/` and every comparison page carries the date the source was checked (`verified_on`, `2026-12-28` for this release). If a page says "verified 2026-12-28", the linked source said so on that date.
3. **Null means not verified.** In `data/capabilities.json`, `null` means "we did not confirm this from an official source" — never treat it as `false`. `false` means the vendor officially states the capability is unavailable.
4. **No rankings.** Entries and tables are alphabetical. There is no scoring system, no "winner", and no ordering by quality, popularity, or preference.
5. **No fabricated numbers.** Pricing rows record the currency, billing unit, and limits exactly as published. Where a vendor does not publish pricing, the row says `custom` and links the source.
6. **Disclosed conflicts.** ProRouter's own entries are labeled `maintained_by_project`, which renders as a visible note in tables.

## What we compare

- Category and deployment model (hosted / self-hosted)
- Billing currency and entry price
- Free access conditions (what is free, what the limits are)
- API compatibility (OpenAI-compatible, Anthropic-compatible)
- Self-hostability and open-source licensing
- Enterprise offering

Capability comparisons live in `data/capabilities.json`; pricing facts live in `data/pricing.csv`; provider metadata lives in `data/providers.json`. Comparison pages in `comparisons/` are written from those files plus the linked sources.

## Known limits of this analysis

- Pricing and rate limits change frequently; this is a dated snapshot, not a live feed.
- Some vendor pages are JavaScript-rendered or region-specific; where a detail could not be read from an official page during verification, it is recorded as `null` rather than guessed.
- This repository does not measure performance. For reproducible measurements see the separate `ai-gateway-benchmarks` project (when published).

## Corrections

Found something wrong or outdated? Open an issue or pull request with:

1. The official source URL.
2. The date you verified it.
3. The exact claim that should change.

Corrections that meet the evidence rules are merged promptly. Maintainers review all changes for neutrality before publishing.
