# Changelog

All notable changes to this repository are documented here. Dates are verification dates for data.

## [Unreleased]

## [1.0.0] - 2026-12-28

### Added

- Initial release: 12 provider records, 12 capability records, and 20 pricing
  rows, all sourced from official pages and verified 2026-12-28.
- Five comparison pages: ProRouter vs OpenRouter, LiteLLM, Portkey, Vercel,
  Cloudflare AI Gateway.
- `METHODOLOGY.md` (official-sources-only evidence rules, `null` = not
  verified, no rankings).
- `scripts/validate_data.py` (offline schema and referential checks, `--online`
  link checking) and `tests/test_data.py`.
- GitHub Actions CI for offline validation on push/PR and weekly online link
  checks.
- Community files, MIT license, and disclosure that the repository is
  maintained by ProRouter / Aixphonic.
