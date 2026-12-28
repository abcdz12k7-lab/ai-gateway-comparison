# ProRouter vs LiteLLM

> **Disclosure:** Maintained by ProRouter / Aixphonic. Not sponsored, not ranked; LiteLLM facts come from its official docs, repository, and license file. **Verified: 2026-12-28.**

## At a glance

| Dimension | ProRouter | LiteLLM |
| --- | --- | --- |
| Category | Unified multi-model AI API gateway (hosted service) | Open-source LLM proxy/gateway you run yourself |
| Deployment | Hosted only | Self-hosted (open-source core); vendor-hosted option referenced on the official site |
| Billing currency | INR (Razorpay UPI, RuPay, cards, NetBanking) and USD | Open-source core is free (MIT); enterprise features under a separate commercial license |
| Free access | 1,000,000 shared free tokens/day across designated free models, no card required | Self-hosting the MIT core is free; you bring your own provider keys |
| Entry price | Prepaid wallet from ₹1 | Self-hosting cost (your infrastructure) plus your provider API costs |
| API compatibility | OpenAI-compatible `/v1` and Anthropic-compatible `/v1/messages` | OpenAI-compatible proxy (per official docs) |
| Self-hostable | No | Yes (this is its main design point) |
| Enterprise plans | Not published | Enterprise features in `litellm/enterprise/` under a commercial license |

## Where each fits

**ProRouter fits** teams that want a managed gateway with no infrastructure to run, transparent INR billing from ₹1, and a daily free allowance on designated models. Data passes through ProRouter's hosted service.

**LiteLLM fits** teams that must self-host, need data to stay inside their own infrastructure, or want to standardize many providers behind one proxy with budgets and virtual keys. It requires operating the proxy yourself and carrying your own provider API keys.

## Pricing notes (verified 2026-12-28)

- ProRouter: free tier 1,000,000 shared tokens/day on two designated models; prepaid wallet from ₹1.
- LiteLLM: core repository is MIT-licensed (free to self-host); `litellm/enterprise/` is under a separate commercial license — read the LICENSE file before deploying.

## Sources

- ProRouter: [docs](https://www.prorouter.in/docs), [free AI router](https://www.prorouter.in/free-ai-router), [pricing](https://www.prorouter.in/pricing)
- LiteLLM: [docs](https://docs.litellm.ai/), [repository](https://github.com/BerriAI/litellm), [license](https://raw.githubusercontent.com/BerriAI/litellm/main/LICENSE)

## Keeping this page accurate

See [METHODOLOGY.md](../METHODOLOGY.md). Corrections with an official source and verification date are welcome as issues or pull requests.