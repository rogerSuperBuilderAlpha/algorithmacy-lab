---
citekey: desai2026agency
title: "Using Agency Law to Tame AI Agents"
authors: Desai, Deven R. and Riedl, Mark O.
year: 2026
doi: 10.15779/Z38KW57M6R
arxiv: 2502.18359
alphaxiv: 2502.18359
journal: "Berkeley Technology Law Journal, Volume 41, no. 2, 2026, pp. 465-516"
programs: [qualitative]
pdf_status: ACQUIRED
source_basis: full-text
oa_source: arxiv
source_url: https://arxiv.org/pdf/2502.18359
sha256: c2464748264c3c5019e52b5d057a6a31884d19f04ef6ce8d5f142df83787faf3
pdf_path: literature/pdfs/desai2026agency.pdf
verified: true
generated_run: 2026-12-30
corpus_status: "arXiv ID not found in contrib; title appears only in a search log (submissions/dxd_animation/library/search/F16.jsonl), not in a card"
recommended_repo_path: org_frontier/research/qualitative/literature/cards/desai2026agency.md
discovered_via: "alphaXiv 'Related papers' list on https://www.alphaxiv.org/abs/2612.ai-personhood-triadic-accountability"
---

# Using Agency Law to Tame AI Agents (Desai and Riedl, 2026)

- alphaXiv: https://www.alphaxiv.org/abs/2502.18359 (no overview yet)
- arXiv: https://arxiv.org/abs/2502.18359 (v2, 16 Oct 2026; first posted 25 Feb 2025)
- DOI: https://doi.org/10.15779/Z38KW57M6R
- Found through: the related-papers list on Roger's alphaXiv page for "The Character and the Animator".

## Summary

The article addresses legal concerns about AI agents (rogue commerce, manipulation, defamation, intellectual property infringement) by starting from agency law and then asking how computer science can address those problems, rather than imposing rules designed for human agents on software.

Its conclusion says software ought not be seen as functioning like a human. It argues that APIs provide inherent limits on AI agents, and that computer science techniques used in ecommerce address core legal agency concerns such as authority and whether a principal can pay. It also argues that value alignment provides protections against an LLM-powered agent producing defamation or other undesired outcomes.

The article discusses explainability as support for contestability, while cautioning that explanations and chain-of-thought traces are rationales that are not guaranteed to be faithful to how a system produced its output.

## Key facts it relies on

- Published in Berkeley Technology Law Journal, Volume 41, no. 2, 2026, pp. 465-516 (arXiv metadata).
- The conclusion notes that computer science's theory of software agents lacks explicit attention to third-party concerns.

## alphaXiv review notes

- No alphaXiv AI overview is available. This review is based on the abstract, the conclusion, and the explainability discussion near the end.
- Strengths: connects legal agency concepts (authority, principal, third parties) to concrete software mechanisms such as APIs.
- Caveats: focused on the user-agent-counterparty problems of agent commerce; it does not develop a platform-mediated setting where the operator has its own objective.

## Critical notes from the literature

- The article's own conclusion flags limited attention to third-party concerns. That is the opening "The Character and the Animator" develops: platform verdicts bind two human parties, and the operator behind the agent can route blame between them.
- Its caution that chain-of-thought traces are not guaranteed faithful matches the animator paper's argument that readable reasoning is not enough for accountability.

## Why add to algorithmacy-lab corpus

- It is a leading statement of the dyadic principal-agent legal framing for AI agents. The lab's triadic account is defined partly against that framing, so the corpus should hold it.
- It supplies legal vocabulary (authority, principal, third party, contestability) for the accountability questions in the animator paper.
- Follow-up it unlocks: map agency-law roles (principal, agent, third party) onto the lab's Worker, System, Counterpart, and Principal nodes, and check where the legal model assumes a dyad that the formal model treats as irreducible. Not yet run.

## Key topics covered

agency law; AI agents; principal and agent; authority; APIs; ecommerce; value alignment; explainability; contestability; chain-of-thought faithfulness; third-party concerns.
