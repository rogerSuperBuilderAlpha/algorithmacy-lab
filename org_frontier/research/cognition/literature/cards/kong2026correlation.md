---
citekey: kong2026correlation
title: "AI-Assisted Classification under Correlation Neglect and Trust"
authors: Kong, Dingwen and Lyu, Liang and Amin, Saurabh and Bennouna, Amine and Huttenlocher, Daniel and Ozdaglar, Asuman
year: 2026
doi: null
arxiv: 2611.05870
alphaxiv: 2611.05870
journal: "arXiv preprint (cs.GT), v1 4 Nov 2026; text notes 40th Conference on Neural Information Processing Systems (NeurIPS 2026)"
programs: [cognition]
pdf_status: ACQUIRED
source_basis: full-text
oa_source: arxiv
source_url: https://arxiv.org/pdf/2611.05870
sha256: bf9857e2c1e81b329c26e728cf513606eca32102a1642af93c9be743c998a03e
pdf_path: literature/pdfs/kong2026correlation.pdf
verified: true
generated_run: 2026-12-30
corpus_status: "arXiv ID not found in contrib; the phrase 'Correlation Neglect' appears only in an unrelated card (submissions/dxd_foundation/literature/library/arteaga2022smart.md)"
recommended_repo_path: org_frontier/research/cognition/literature/cards/kong2026correlation.md
discovered_via: "alphaXiv 'Related papers' list on https://www.alphaxiv.org/abs/2612.verificationist-human-judgment-ai-outputs"
---

# AI-Assisted Classification under Correlation Neglect and Trust (Kong et al., 2026)

- alphaXiv: https://www.alphaxiv.org/abs/2611.05870 (no overview yet)
- arXiv: https://arxiv.org/abs/2611.05870 (v1, 4 Nov 2026)
- Found through: the related-papers list on Roger's alphaXiv page for "Who Guards the Border?".

## Summary

The paper asks when an AI assistant improves a human decision and when it hurts. Its answer depends on AI accuracy, on how much the AI's evidence overlaps with the human's, and on how the human combines the two.

A worker makes a binary decision from her own signal and an AI recommendation. Each side's evidence is summarized by a log-likelihood ratio, and the worker decides by the sign of a weighted sum wH * lH + wA * lA. The overlap coefficient lambda is the share of the AI's cues the human already holds. Two behavioral parameters describe the worker: correlation awareness (how well she accounts for the overlap) and trust (how much weight she puts on the AI). A Bayes-rational worker accounts for overlap fully and weights optimally; a correlation-neglect worker treats the two signals as independent and can count shared evidence twice.

The analysis gives a closed-form phase diagram over AI capability and overlap, with regions of complementarity, impairment, and automation, and splits accuracy loss into a correlation-neglect cost and an undertrust cost.

## Key facts it relies on

- Empirical setting: ChatBench. The abstract reports that AI assistance raises accuracy by 21 points, yet workers apply only about a quarter of the Bayes-rational weight to AI information.
- GPT-4o falls in the automation region and Llama-3.1-8b stays at the complementarity boundary; calibrating trust recovers about 2.6 points for GPT-4o but almost nothing for Llama-3.1-8b (abstract).
- Undertrust may compensate for correlation neglect, so the trust level that maximizes accuracy depends on the deployment parameters (abstract).

## alphaXiv review notes

- No alphaXiv AI overview is available. This review is based on the abstract and the paper's introduction, model section, and conclusion.
- Strengths: separates three reasons a human-AI pair can fail (overlap, awareness of overlap, trust) and gives an estimation strategy that pairs the same workers with different AIs.
- Caveats: binary classification with a linear combination rule; the empirical test is one benchmark.

## Critical notes from the literature

- The introduction cites Vaccaro et al. (2024), whose meta-analysis finds human-AI teams on average perform worse than the better of human or AI alone, as motivation. Roger's Paper 2 also cites Vaccaro et al. (2024).

## Why add to algorithmacy-lab corpus

- It formalizes a hidden dependence between two sources of information. In a triadic setting, the platform often supplies information that overlaps with, or is derived from, one party's own input. Correlation neglect is one mechanism by which a mediated signal can mislead a human party.
- It gives a behavioral model of reliance that can be compared with the verification claims in Roger's series: more capable AI does not guarantee better joint decisions.
- Follow-up it unlocks: extend the overlap idea to a three-party setting where the intermediary's signal mixes both parties' inputs, and ask when a party double-counts evidence that the intermediary already shaped. Not yet run.

## Key topics covered

human-AI classification; correlation neglect; trust; overlap; complementarity; impairment; automation; ChatBench; phase diagram.
