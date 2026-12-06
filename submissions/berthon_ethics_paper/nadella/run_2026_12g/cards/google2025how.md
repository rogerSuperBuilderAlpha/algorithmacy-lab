---
citekey: google2025how
title: How we’re securing the AI frontier
authors: Kotsovinos, Evan; Flynn, Four
year: 2025
doi: null
source_basis: full-text
pages_read: whole post: introduction (2 paragraphs), "Autonomous defense: CodeMender", "Doubling down on research: AI Vulnerability Reward Program (AI VRP)", "Securing AI agents", "Going forward"; the page's AI-generated summaries were seen and are not used
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GV/google2025how/page.html
sha256: a7610a4298484211ba4e28844564f4eb79729661311b5ed069b764538ab08638
verified: corrected
structure_sections: F3; E7; correction
type: firm blog
venue: Google blog (The Keyword), Safety & Security, 6 Oct 2025
source_url: https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools/
record_check: publisher's own page, fetched 2026-12-03 (200); article:published_time 2025-10-06; bylines Evan Kotsovinos (Vice President - Privacy, Safety & Security) and Four Flynn (VP of Security for Google DeepMind); the saved HTML's JSON-LD gives datePublished 2025-10-06T13:00:00+00:00 and dateModified 2026-01-07T18:57:32+00:00, so the scout's "modified 2026-01-07" holds; no DOI
facet: GV
supersedes: none
written: 2026-12-03
---

## Summary

Read in full. A short announcement by two Google security vice presidents of three things: CodeMender, an agent that finds and patches code vulnerabilities and routes each patch to automated critique agents before final human sign-off; a dedicated AI Vulnerability Reward Program; and Secure AI Framework 2.0, which extends SAIF to autonomous agents with an agent risk map, security capabilities rolled out across Google's agents, and a donation of the risk-map data to the Coalition for Secure AI. SAIF 2.0's three core principles are stated in one sentence: agents must have well-defined human controllers, their powers must be carefully limited, and their actions and planning must be observable. The post also says content-based safety concerns should be reported through the in-product feedback mechanism. The post is a pointer: the SAIF 2.0 guidance itself is not on this page. The post does not say who the "human controller" is (the white paper carded as google2025secure_agents makes it the user who controls the agent); a person an agent acts upon is not mentioned.

## Key facts it relies on

- Scope: SAIF 2.0 "extends our proven AI security framework with new guidance on agent security risks and controls to mitigate them." [quote] (section "Securing AI agents")
- The three principles: "agents must have well-defined human controllers, their powers must be carefully limited, and their actions and planning must be observable." [quote] (section "Securing AI agents", second element)
- Patching agent: patches go to "critique" agents "before it’s proposed for final human sign-off." [quote] (section "Autonomous defense: CodeMender")
- Reporting route: "content-based safety concerns should be reported via the in-product feedback mechanism as it captures the necessary detailed metadata" [quote] (section "Doubling down on research", second item)
- Paid-out figure: the firm's VRPs "have already paid out over $430,000 for AI-related issues" [quote] (same section). Firm's figure.

## Critical notes

Interested source; corroborate. A firm announcing its own security products. The $430,000 figure is the firm's: no corroboration found. The three principles match those in Google's white paper carded as google2025secure_agents (Díaz, Kern and Olive 2025), which is the same firm, not independent corroboration. This post is not the SAIF 2.0 document; a card on SAIF 2.0's own text would need that guidance (not located on this page).

GEMINI check: Gemini quotes SAIF 2.0 as emphasising "well-defined controllers, limited powers, and observable actions". The words in quotation marks are not in the post; the post reads "well-defined human controllers, their powers must be carefully limited, and their actions and planning must be observable" (section "Securing AI agents"). As a quotation it fails (Gemini's paraphrase put in quotation marks, dropping "human"); in substance it holds. Gemini's "tied to enterprise IAM and Cloud Audit Logging" is not found in this post.

Bearing: supports F3 and E7: the post names a "human controller" without saying who it is, and does not say to whom actions are observable (google2025secure_agents makes the controller the user who controls the agent); the person on whom an agent acts has no named role. Correction, for the controller: limiting an agent's powers and making its planning observable moves part of the check onto the artifact (section "Securing AI agents"). The in-product feedback route sits inside the product, so it reaches its users; the post names no route for people affected by them.

Gives the person on the receiving end: tool no (not addressed); competence no; control no for the person acted on (a "human controller" is required, but the post does not name it; nothing makes it the person acted on); record partial (agent actions and planning "must be observable", but the post does not say to whom); recourse partial (an in-product feedback mechanism for content safety concerns, available to product users only).

Corrected by V-1: record_check said the scout's "modified 2026-01-07" was not in the fetched metadata; the saved page.html (hashed) carries "dateModified": "2026-01-07T18:57:32.310255+00:00" in its JSON-LD, and the live page fetched by V-1 on 3 Dec 2026 is the same. Kotsovinos's title corrected to the page's "Vice President - Privacy, Safety & Security". Neither change touches a claim.

Corrected by the read (R-1), 3 Dec 2026: the Summary, bearing and receiving-end line said the "human controller" is "the operator". The post says only that agents "must have well-defined human controllers" ("Securing AI agents", second element) and never says who that is; "operator" occurs nowhere on the page. All three places now say the post does not name the controller, and point to google2025secure_agents (run_2026_11), where the controller is the user who controls the agent. The feedback-route sentence now states what the post shows (an in-product mechanism capturing "user context") instead of a rule of access. All quotations exact in the hashed page; section headings confirmed in the HTML.
