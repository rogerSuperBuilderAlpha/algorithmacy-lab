---
citekey: campagner2026complement
title: "When Do Humans and Machines Truly Complement Each Other? Formal Conditions and Empirical Evidence for Human-AI Synergy"
authors: Campagner, Andrea and Cabitza, Federico and Crupi, Vincenzo
year: 2026
doi: null
arxiv: 2610.27965
alphaxiv: 2610.27965
journal: "arXiv preprint (cs.AI), v1 20 Oct 2026; PDF header reads IEEE Transactions on Human-Machine Systems with placeholder volume and issue"
programs: [cognition]
pdf_status: ACQUIRED
source_basis: full-text
oa_source: arxiv
source_url: https://arxiv.org/pdf/2610.27965
sha256: 9edbe8f8d4f9e81abbb049baa0a47ac41534a1dc7b0743141ca809381e9917c8
pdf_path: literature/pdfs/campagner2026complement.pdf
verified: true
generated_run: 2026-12-30
corpus_status: "Not found in contrib by arXiv ID or title"
recommended_repo_path: org_frontier/research/cognition/literature/cards/campagner2026complement.md
discovered_via: "alphaXiv 'Related papers' list on https://www.alphaxiv.org/abs/2612.royce-system-interpretive-human-ai-judgment"
---

# When Do Humans and Machines Truly Complement Each Other? (Campagner, Cabitza, Crupi, 2026)

- alphaXiv: https://www.alphaxiv.org/abs/2610.27965 (has an alphaXiv AI Overview)
- arXiv: https://arxiv.org/abs/2610.27965 (v1, 20 Oct 2026)
- Found through: the related-papers list on Roger's alphaXiv page for "Beyond the Epistemic Customs Officer".

## Summary

The paper asks when a human and an AI together are more accurate than either alone, which it calls synergy or complementarity. It models the interaction through reliance patterns: for each case, whether the human's initial judgment, the AI's advice, and the final decision were correct. That gives eight correctness patterns.

It defines two corrective capacities. Human Correction (HC): Pr(101) > Pr(010), meaning that when the final decision follows the human against the AI, the AI is more likely wrong than right. Algorithmic Correction (AC): Pr(011) > Pr(100), the mirror case. Agreement says the final decision does not overturn the two agents when they agree. Under Agreement, HC and AC are sufficient for synergy, and synergy plus Agreement implies HC and AC (Theorem 1). Beneficial Aversion is a weaker alternative to Agreement.

Theorem 4 gives necessary and sufficient conditions without Agreement:
Pr(101) - Pr(010) > Pr(110) - Pr(001), and Pr(011) - Pr(100) > Pr(110) - Pr(001).
Synergy is a trade-off between corrective decisions and decisions that overturn agreement.

The framework is applied to seven clinical case studies (MRI, ECG, X-rays, and four endoscopy settings). Synergy appears in three: X-rays, UCEIS, and colorectal.

## Key facts it relies on

- Spinal X-ray study: final human-AI decisions correct 0.88 of the time, versus 0.79 for unaided clinicians and 0.78 for the AI. The alphaXiv overview reports seven orthopedists and 12 X-ray images.
- UCEIS: 0.84 versus 0.83 and 0.80. Colorectal: 0.80 versus 0.77 and 0.73.
- In all four settings without synergy, AI accuracy exceeded human accuracy and Human Correction failed; Algorithmic Correction held in all seven studies (per the alphaXiv overview).
- The authors describe the analysis as an ecological check on existing reliance-pattern data, not a controlled experimental validation (alphaXiv overview, citing p. 6).

## alphaXiv review notes

- The alphaXiv AI Overview is present and careful. It notes that the reported accuracies are proportions of recorded decisions classified as correct, not clinical outcome improvements, and that the "dominance trap" is the authors' interpretation of a pattern, not a causal finding.
- Strengths: necessary and sufficient conditions stated in observable pattern frequencies; a clear account of why a more accurate AI can reduce team performance, by eroding the human's corrective role.
- Caveats: small clinical datasets reused from earlier studies; the design proposals (training users on disagreement cases, case-level reliability information) are proposals, not tested benefits.

## Critical notes from the literature

- The overview places the paper next to Donahue, Chouldechova, and Kenthapadi on linear combinations of human and algorithm losses, and Peng, Garg, and Kleinberg on a no-free-lunch result for combining calibrated probabilities. The paper extends the question to case-by-case judgment rather than refuting those results.
- The setting is still a human plus an AI making one decision. It does not model a third party that serves two human parties.

## Why add to algorithmacy-lab corpus

- It gives formal, testable conditions for when adding a party improves a joint outcome. That is useful for the foundations question of when a triad does something its pairs do not: here the "something" is error correction that neither party achieves alone.
- It bears on the verification debate in Roger's series. Paper 2 argues that verification pays only under conditions; Campagner et al. give the complementary formal conditions for when human judgment corrects the machine and when it does not.
- The "dominance trap" connects to the moral crumple zone and rubber-stamp concerns in Papers 1 and 3: a strong algorithmic advantage can suppress the human correction that would make oversight worth having.
- Follow-up it unlocks: translate the eight reliance patterns into a small Boolean system (human, AI, final decision) and compare the pattern-frequency conditions with the lab's exact-Phi classification of the same three-node systems. Not yet run.

## Key topics covered

human-AI synergy; complementarity; reliance patterns; Human Correction; Algorithmic Correction; Agreement; Beneficial Aversion; dominance trap; automation bias; clinical decision support.
