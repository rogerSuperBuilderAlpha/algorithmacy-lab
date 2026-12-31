---
citekey: guo2024decision
title: "A Decision Theoretic Framework for Measuring AI Reliance"
authors: Guo, Ziyang and Wu, Yifan and Hartline, Jason and Hullman, Jessica
year: 2024
doi: 10.1145/3630106.3658901
arxiv: 2401.15356
alphaxiv: 2401.15356
journal: "ACM Conference on Fairness, Accountability, and Transparency (ACM FAccT '24), June 3-6, 2024, Rio de Janeiro, Brazil; arXiv v5 dated 25 Sep 2025"
programs: [cognition]
pdf_status: ACQUIRED
source_basis: full-text
oa_source: arxiv
source_url: https://arxiv.org/pdf/2401.15356
sha256: a9b73567ca96ab3de533b9fd93f71e07ac58aa2ef5302bdcd7c53b7a7f0e9188
pdf_path: literature/pdfs/guo2024decision.pdf
verified: true
generated_run: 2026-12-30
corpus_status: "arXiv ID not found in contrib; title appears only in a search log (submissions/cmr_algorithmacy/library/search/S2A.jsonl), not in a card or bibliography"
recommended_repo_path: org_frontier/research/cognition/literature/cards/guo2024decision.md
discovered_via: "alphaXiv 'Related papers' list on https://www.alphaxiv.org/abs/2612.royce-system-interpretive-human-ai-judgment"
---

# A Decision Theoretic Framework for Measuring AI Reliance (Guo, Wu, Hartline, Hullman, 2024)

- alphaXiv: https://www.alphaxiv.org/abs/2401.15356 (no overview yet)
- arXiv: https://arxiv.org/abs/2401.15356 (v5, 25 Sep 2025; first posted 27 Jan 2024)
- DOI: https://doi.org/10.1145/3630106.3658901
- Found through: the related-papers list on Roger's alphaXiv page for "Beyond the Epistemic Customs Officer".

## Summary

The paper studies AI-advised decision making, where an AI recommends an action and the human keeps the final decision. It argues that the usual definition of "appropriate reliance" lacks formal statistical grounding and can lead to contradictions.

It defines reliance as the probability that the decision-maker follows the AI's recommendation, and separates that from the difficulty of telling when the AI's recommendation has the better expected payoff. The appropriate reliance level is the reliance level of a rational decision-maker. A behavioral decision-maker under-relies when its reliance is below that level and over-relies when it is above.

The framework splits the behavioral decision-maker's loss in score, relative to a rational benchmark, into two sources: loss from mis-reliance, and discrimination loss, the loss from not accurately distinguishing when the AI recommender has the better expected payoff and when the human recommender does. The authors apply the framework to published AI-advised decision studies.

## Key facts it relies on

- Definitions 3 and 4: under-reliance when the behavioral reliance level is below the appropriate reliance level; over-reliance when it is above.
- The rational benchmark upper-bounds the expected performance of any decision-maker facing the same task (as stated in the paper).
- Demonstration section reanalyzes three published studies, including Lai and Tan and Bansal et al., to separate mis-reliance loss from discrimination loss.

## alphaXiv review notes

- No alphaXiv AI overview is available. This review is based on the abstract and the definitions and framework sections of the PDF.
- Strengths: a precise definition of reliance, and a decomposition that shows a reliance rate alone can mislead when payoffs are close.
- Caveats: assumes a decision task with a defined payoff and observed human and AI recommendations; the demonstrations are reanalyses, not new experiments.

## Critical notes from the literature

- The framework keeps the verificationist structure that Roger's series examines: the AI recommends, and the human accepts or overrides. It measures how well that dyadic step is done; it does not ask whether the human shaped the options.

## Why add to algorithmacy-lab corpus

- It is a standard formal baseline for "appropriate reliance", the concept at the center of the oversight literature that Papers 1 and 2 critique. Having it carded lets the lab state precisely what reliance measures capture and what they leave out.
- Its split between mis-reliance and discrimination loss is a useful contrast with the triadic view: discrimination loss is about reading signals, which in a mediated setting includes reading what the intermediary did to the signal.
- Follow-up it unlocks: use the rational benchmark idea as a comparison point when modeling a human who must infer a hidden counterpart through an intermediary. Not yet run.

## Key topics covered

AI reliance; appropriate reliance; over-reliance; under-reliance; decision theory; rational benchmark; discrimination loss; mis-reliance; human-AI complementarity.
