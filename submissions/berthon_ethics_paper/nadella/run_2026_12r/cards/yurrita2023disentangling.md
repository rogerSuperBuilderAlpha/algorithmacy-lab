---
citekey: yurrita2023disentangling
title: Disentangling Fairness Perceptions in Algorithmic Decision-Making: the Effects of Explanations, Human Oversight, and Contestability
authors: Yurrita, Mireia; Draws, Tim; Balayn, Agathe; Murray-Rust, Dave; Tintarev, Nava; Bozzon, Alessandro
year: 2023
doi: 10.1145/3544548.3581161
source_basis: partial-text
pages_read: pp. 1-3 (abstract, introduction, background), 6-9 (contestability manipulation, descriptive statistics, hypothesis tests), 15 (§6.5 Limitations)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RA/yurrita2023disentangling/yurrita.pdf
sha256: c6b2d2078250d817e138e4cb86bfa627f2c4ace970a0f18bed6a9ba3a4b00664
verified: corrected
structure_sections: E11; F3; correction; counter
type: conference paper
venue: CHI '23: Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems, Hamburg, 23-28 April 2023, ACM, 21 pp.
source_url: https://zenodo.org/api/records/8116443/files/chi23-478.pdf/content
record_check: crossref (scout: title, first author, 2023, CHI match); OpenAlex doi lookup this run (title, 2023, CHI; lists zenodo 8116443 and TU Delft repository copies); zenodo record 8116443 metadata title matches; the PDF's own ACM reference block gives DOI 10.1145/3544548.3581161. Copy read is the authors' deposited version on Zenodo (ACM DL returned 403)
facet: RA
supersedes: none
written: 2026-12-04
---

## Summary

Read: abstract, introduction and background, the experimental manipulations, the main hypothesis tests and the limitations. The authors ran an online between-subjects experiment (n = 267) in a loan-approval scenario that varied explanations, human oversight, contestability (none; contest the initial decision with new information; contest the decision-maker, i.e. a human review) and decision stakes. Explanations raised perceived informational fairness and contestability raised perceived procedural fairness; they found no evidence that human oversight changed procedural fairness perceptions. A qualitative analysis shows tensions between information overload and understanding, human involvement and speed, and personal circumstances and consistency. Participants judged a third-person hypothetical case, not a decision about themselves, and the authors note that participants generally endorsed negative outcomes when explanations and contestation were in place.

## Key facts it relies on

- Design: "a user study" with n = 267 "in a loan approval scenario" investigating explanations, human oversight and contestability. [paraphrase; the abstract's n is set in a symbol font that does not extract] (abstract, p. 1)
- Contestability arms: no contestability; option to contest the initial decision and provide additional information, reviewed by the same system or human; contest the decision-maker. [paraphrase] (§4.2, p. 7)
- Result, contestability: "there was a strong" effect of contestability on procedural fairness perceptions (F(2, 254) = 20.60, p < 0.001). [quote of the opening words only; statistic paraphrased because symbols do not extract] (§5.2, p. 9)
- Result, oversight: no evidence that human oversight affected procedural fairness perceptions; a Bayesian analysis gave moderate evidence for no effect (BF01 = 7.43). [paraphrase] (§5.2, p. 9)
- Prior finding they report: "Vaccaro et al. [93] found that none of their appeal designs improved these perceptions." [quote] (§2, p. 3)
- Limit and caution: "participants were happy to endorse negative outcomes if explanations and contestation mechanisms were in place" [quote] (§6.5, p. 15)
- Sample: 60% had at least a bachelor's degree; 72% had heard of or experienced an algorithmic system making a loan decision. [paraphrase] (§5.1, p. 9)

## Critical notes

Perceptions, not outcomes: the study measures what third-party participants think is fair about a fictional applicant's case, not whether people subject to real decisions obtain explanation or redress. Online sample (recruitment platform not checked here), one scenario, one-shot interaction (p. 15). The extracted text drops "fi"/"ff" ligatures and symbol-font statistics, so quotations here avoid those words. The statistics have since been read on the page image of p. 9 (V-1, and R-2 independently): "F(2, 254) = 20.60, p < 0.001, ηp² = 0.14; BF10 > 1000" for contestability (H1c); "BF01 = 7.43" for human oversight (H1b); "Of the 267 participants" (§5.1); 60% with at least a Bachelor's degree and 72% who had heard of or had experience with an algorithmic system making the decision (§5.1). All match the card.

What it shows for DRAFT_v6: people judge a process with a route to contest as fairer, and that judgement holds even when the outcome is negative (p. 15). That supports recourse as something decision subjects value. Against the paper, it also shows a risk the paper does not discuss: a contest route can make people accept adverse outcomes (p. 15), and a human in the loop added nothing to perceived fairness (p. 9).

Bearing: supports E11 and F3 (decision subjects value a route to contest and an explanation; pp. 1, 9); correction (contest-by-design raises procedural fairness, p. 9); counter in part (contestation can legitimate adverse decisions, p. 15; human oversight showed no effect, p. 9).

Draft lines: Table 1 recourse column (L575-595); §7 reader and receipt duties (L875-881, context); no direct bearing on L234, L289-291, L344-348, L684-690, L700-708.

Reader R-2 (4 Dec 2026): read pp. 3, 7, 14, 15, 18 in the text and p. 9 as a rendered image. All five quoted strings are exact. The only change is the Critical notes sentence that asked for the page-image check, which is now done and recorded. Nothing else changed.
