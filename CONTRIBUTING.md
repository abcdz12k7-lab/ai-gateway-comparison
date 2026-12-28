# Contributing

Thanks for helping keep these comparisons accurate and neutral.

## Ground rules

1. **Official sources only.** Link the vendor's own site, docs, pricing page, or repository.
2. **Verification date required.** Include the date you checked the source (`YYYY-MM-DD`).
3. **No rankings or marketing.** Do not add scores, "winner" labels, superlatives, or promotional copy for any product, including ProRouter.
4. **Null means unknown.** In `data/capabilities.json` use `null` for anything you did not verify; use `false` only when a vendor officially states the capability is unavailable.
5. **No secrets.** Never commit API keys or tokens.

## Making a change

```bash
# 1. Edit data/*.json or data/pricing.csv, and the matching comparisons/*.md page
# 2. Validate offline
python scripts/validate_data.py
# 3. Run the data tests
python -m pytest
# 4. Check links you touched (optional but appreciated)
python scripts/validate_data.py --online
```

All five comparison pages must exist and must contain verification dates, source links, and no placeholder text (`TODO`, `TBD`).

## Adding a comparison

Create `comparisons/<ours>-vs-<theirs>.md` following the existing structure (disclosure, at-a-glance table, where each fits, pricing notes, sources), add the provider to `data/providers.json` and `data/capabilities.json`, add any verified pricing rows, then add the file name to `REQUIRED_COMPARISONS` in `scripts/validate_data.py` and to the README table.

## Reporting a correction

Open the "Correction or suggestion" issue template with the official source URL and verification date, or send a pull request.

## Conduct and security

- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- [SECURITY.md](SECURITY.md)
