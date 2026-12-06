---
citekey: visa2025introduces
title: Visa Introduces Trusted Agent Protocol: An Ecosystem-Led Framework for AI Commerce
authors: Visa Inc.
year: 2025
doi: null
source_basis: full-text
pages_read: whole release (headline, subhead, body, three-element list, interoperability section, About Visa, footnote)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RC/visa2025introduces/page.html
sha256: 62fb3cbce7f842e7a13fb802fdff76ba3866b094afe6b982ccf751c93249d93c
verified: true
structure_sections: diffusion; correction; E7
type: firm press release (Business Wire)
venue: Visa Investor Relations news release, 14 October 2025, San Francisco (Business Wire)
source_url: https://web.archive.org/web/20261124120041id_/https://investor.visa.com/news/news-details/2025/Visa-Introduces-Trusted-Agent-Protocol-An-Ecosystem-Led-Framework-for-AI-Commerce/default.aspx
record_check: investor.visa.com returned a 403 Cloudflare challenge to a plain request (not circumvented); read from the public Internet Archive capture of 24 Nov 2026 (a permitted route); page shows headline and date "October 14, 2025"; scout fetched the live page; no DOI
facet: RC
supersedes: none
written: 2026-12-04
---

## Summary

Read in full, from an Internet Archive capture. Visa's launch release for the Trusted Agent Protocol (TAP), built with Cloudflare and available on the Visa Developer Center and GitHub. It frames the problem as the merchant's: bot detection that blocks legitimate agents, agent-driven checkout, and "visibility into the consumer behind the agent". TAP uses agent-specific cryptographic signatures carrying agent intent, consumer recognition data, and optional payment information. It names early partners giving feedback (including Microsoft) and promises alignment with IETF, OpenID Foundation and EMVCo and with other agent protocols. Nothing in the release gives the consumer a receipt, a record, or a dispute route.

## Key facts it relies on

- TAP "enables secure communication between AI agents and merchants during every step of a transaction." [quote] (para. 1)
- Merchant challenges listed include "Preserving visibility into the consumer behind the agent and payment data" [quote] (para. 2 list)
- The protocol enables "approved agents to securely pass critical information to merchants" [quote] (para. 3)
- Elements: "Agent Intent", "Consumer Recognition – Data elements that indicate whether a consumer has an existing account or has previously interacted with the merchant." [quote], "Payment Information" (section "Supporting Merchants in the Age of AI-Driven Shopping")
- Early partners giving feedback "including Adyen, Ant International, Checkout.com, Coinbase, CyberSource, Elavon, Fiserv, Microsoft, Nuvei, Shopify, Stripe and Worldpay." [quote] (para. 3)
- "While these initial specifications apply to the Visa network in this phase, enabling agents to safely and securely act on a consumer’s behalf requires an open, ecosystem-wide approach." [quote] (section "Built for the Future of Commerce Interoperability")

## Critical notes

Interested source; corroborate. A firm's launch release. The traffic figure ("over 4,700%") is Adobe's, cited by Visa; not corroborated here and not relied on. Adoption beyond the named feedback partners is not shown in this release; visa2026expands gives later program counts (also Visa's own). The technical content is carded from the repository README (visa2025trusted).

Bearing: supports DRAFT_v6 L862-866 that Visa's protocol "protects the merchant against the agent": every problem the release names is the merchant's. Supports E7 (the signed signal flows agent-to-merchant). diffusion: named partners only. correction (verification moved onto a signed artifact), pointed at the merchant.
Draft lines: 862-866.
