# AI Gateway Comparison

Evidence-based comparisons of hosted AI gateways, LLM routers, API pricing, and developer features — built from official sources with verification dates.

> **Disclosure:** This repository is maintained by **ProRouter / Aixphonic**, the company behind [ProRouter](https://www.prorouter.in/). ProRouter is one of the compared products. Pages are not sponsored, entries are not ranked, and every competitor claim comes from that competitor's own official documentation. Unverified details are recorded as "not verified" — never guessed.

**Verified: 2026-12-28.**

## Comparisons

| Comparison | Focus |
| --- | --- |
| [ProRouter vs OpenRouter](comparisons/prorouter-vs-openrouter.md) | Marketplace vs India-native gateway; credit fees vs ₹1 prepaid wallet |
| [ProRouter vs LiteLLM](comparisons/prorouter-vs-litellm.md) | Hosted convenience vs self-hosted open-source control |
| [ProRouter vs Portkey](comparisons/prorouter-vs-portkey.md) | Simple gateway vs enterprise observability/governance platform |
| [ProRouter vs Vercel](comparisons/prorouter-vs-vercel.md) | Platform-integrated gateway vs standalone INR-billed gateway |
| [ProRouter vs Cloudflare](comparisons/prorouter-vs-cloudflare.md) | Unified API key vs edge control plane in front of your provider keys |

Each page covers category, deployment, billing, free access, entry price, API compatibility, self-hostability, where each product fits, pricing notes, and links to the sources used.

## Data files

- [`data/providers.json`](data/providers.json) — provider metadata, links, sources, verification dates
- [`data/capabilities.json`](data/capabilities.json) — per-provider capability values (`true` = verified, `false` = officially unavailable, `null` = not verified)
- [`data/pricing.csv`](data/pricing.csv) — pricing facts with currency, billing unit, notes, source, and `verified_on`

## Validation

Python 3.9+, standard library only:

```bash
python scripts/validate_data.py           # schema, referential integrity, comparison pages
python scripts/validate_data.py --online  # additionally check every linked URL
python -m pytest                          # data integrity tests (tests/)
```

## Methodology

Read [METHODOLOGY.md](METHODOLOGY.md) for the evidence rules: official sources only, verification dates, `null` means not verified, no rankings, no fabricated numbers.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections need an official source URL and a verification date.

## Limitations

- Dated snapshot, not a live price feed.
- Performance is not measured here — see the `ai-gateway-benchmarks` project for reproducible benchmarks (when published).

## Security

See [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Aixphonic.

## Maintainer

ProRouter / Aixphonic — https://www.prorouter.in/ · https://www.aixphonic.com/ · https://www.prorouter.in/contact
