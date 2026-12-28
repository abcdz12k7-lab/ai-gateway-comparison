# ProRouter vs OpenRouter

> **Disclosure:** This page is maintained by ProRouter / Aixphonic, which operates ProRouter. It is not sponsored, entries are not ranked, and competitor claims come from OpenRouter's own official sources. **Verified: 2026-12-28.** Prices and limits change — check the linked sources before deciding.

## At a glance

| Dimension | ProRouter | OpenRouter |
| --- | --- | --- |
| Category | Unified multi-model AI API gateway | Multi-model gateway and marketplace |
| Deployment | Hosted | Hosted |
| Billing currency | INR (Razorpay UPI, RuPay, cards, NetBanking) and USD | USD credit purchases; contract pricing for Enterprise |
| Free access | 1,000,000 shared free tokens/day across designated free models (deepseek-v4.1-flash, qwen3.8-27b), resets 00:00 IST, no card required | Free plan: access to 25+ free models and 4 free providers; rate limits apply |
| Entry price | Prepaid wallet from ₹1; launch offer ₹1 for 30 days on deepseek-v4.1-flash-1214-free (fair use: 60 RPM, 8 concurrent streams) | Platform fee on credit purchases: 5.5% (Standard), 8% (Business); BYOK included up to $25,000/month list-price inference on Standard/Business |
| API compatibility | OpenAI-compatible (`/v1/chat/completions`, `/v1/responses`, `/v1/models`) and Anthropic-compatible (`/v1/messages`) | OpenAI-compatible API (per official docs) |
| Self-hostable | No (hosted service) | No (hosted service) |
| Enterprise plans | Not published | Business and Enterprise plans with contract pricing |

## Where each fits

**ProRouter fits** teams in India (or anyone wanting INR/UPI billing from ₹1), developers who want a daily free allowance on a small set of designated models, and Claude Code users who want the Anthropic-compatible bridge. It is hosted-only with a smaller, curated set of routes.

**OpenRouter fits** teams that want a large global marketplace of models and providers, provider routing across many upstreams, and BYOK economics on paid plans. Its billing is credit-based in USD, which is less convenient for India-based teams.

## Pricing notes (verified 2026-12-28)

- ProRouter: free tier of 1,000,000 shared tokens/day on two designated models; prepaid wallet from ₹1; launch offer of ₹1 for 30 days on deepseek-v4.1-flash-1214-free.
- OpenRouter: platform fee applies to credit purchases (5.5% Standard, 8% Business), never per request; free plan includes 25+ free models and 4 free providers.

## Sources

- ProRouter: [docs](https://www.prorouter.in/docs), [free AI router](https://www.prorouter.in/free-ai-router), [llms.txt](https://www.prorouter.in/llms.txt), [pricing](https://www.prorouter.in/pricing)
- OpenRouter: [docs](https://openrouter.ai/docs), [pricing](https://openrouter.ai/pricing)

## Keeping this page accurate

See [METHODOLOGY.md](../METHODOLOGY.md). Corrections with an official source and verification date are welcome as issues or pull requests.