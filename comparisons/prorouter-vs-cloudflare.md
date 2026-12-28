# ProRouter vs Cloudflare AI Gateway

> **Disclosure:** Maintained by ProRouter / Aixphonic. Not sponsored, not ranked; Cloudflare facts come from Cloudflare's official product page and documentation. **Verified: 2026-12-28.**

## At a glance

| Dimension | ProRouter | Cloudflare AI Gateway |
| --- | --- | --- |
| Category | Unified multi-model AI API gateway (hosted service) | AI control plane in front of your existing provider APIs |
| Deployment | Hosted only | Hosted (Cloudflare edge) |
| Billing currency | INR (Razorpay UPI, RuPay, cards, NetBanking) and USD | Available on all Cloudflare plans, including the free plan; your provider costs are separate |
| Free access | 1,000,000 shared free tokens/day on designated models, no card required | AI Gateway itself is available on all plans (per official docs); model usage is billed by your providers |
| Entry price | Prepaid wallet from ₹1 | No gateway platform fee listed; plan limits apply |
| API compatibility | OpenAI-compatible `/v1` and Anthropic-compatible `/v1/messages` | Works with your existing provider endpoints (specific compatibility not verified here) |
| Self-hostable | No | No (edge service) |
| Enterprise plans | Not published | Cloudflare plans and add-ons — see official pricing |

## Where each fits

**ProRouter fits** teams that want one API key and one endpoint for many models, transparent INR billing, and a free daily allowance — without managing provider keys themselves.

**Cloudflare AI Gateway fits** teams that already use specific provider APIs and want caching, rate limiting, logging, retries, model fallback, and dynamic routing at the edge in front of them. You still hold your own provider accounts and pay providers directly.

## Pricing notes (verified 2026-12-28)

- ProRouter: free tier 1,000,000 shared tokens/day on two designated models; prepaid wallet from ₹1.
- Cloudflare AI Gateway: official docs state it is available on all plans; your model usage is billed by your AI providers, not by Cloudflare's gateway.

## Sources

- ProRouter: [docs](https://www.prorouter.in/docs), [free AI router](https://www.prorouter.in/free-ai-router), [pricing](https://www.prorouter.in/pricing)
- Cloudflare: [product page](https://www.cloudflare.com/developer-platform/products/ai-gateway/), [documentation](https://developers.cloudflare.com/ai-gateway/)

## Keeping this page accurate

See [METHODOLOGY.md](../METHODOLOGY.md). Corrections with an official source and verification date are welcome as issues or pull requests.