---
key: wang2026workplace
apa: "Wang, K., & Li, Y. (2026). Workplace AI usage, intrinsic motivation, and job burnout: Evidence from a longitudinal study. *Behavioral Sciences*, *16*(9), Article 1587. https://doi.org/10.3390/bs16091587"
authors: "Wang, Kaiyue; Li, Yongxin"
year: 2026
title: "Workplace AI Usage, Intrinsic Motivation, and Job Burnout: Evidence from a Longitudinal Study"
venue: "Behavioral Sciences"
volume: "16"
issue: "9"
pages: "1587"
doi: "10.3390/bs16091587"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13603196/"
type: article
facets: [F2, F12]
claims: [c1, c2, c6]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: PMC JATS XML of the version of record (PMC13603196, CC BY, MDPI; epub 7 Sep 2026); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/wang2026workplace/PMC13603196.xml (sha256 6eb7a384077ae4b926b9a3eb405a2f66a2e1743840e4bd80ed714a12b2fbeee5) and text layer wang2026workplace.txt (sha256 37d46dbe6fa03464255e467ea84a77ea93c635dd3b9dc371197fe044046ba905), fetched 2026-12-18 by the earlier W2 agent from NCBI eutils (provenance.txt in the folder); date read: 2026-12-18; read: abstract, §2.1, §3 (methods, measures), §4 (all results), §5.2–5.3; tables seen only as cited in the text"
verified: corrected
verified_against: "PMC JATS XML PMC13603196 (sha256 6eb7a384…b2fbeee5, rehashed; contrib-group read for roles) via wang2026workplace.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read from the PMC full-text XML (sections listed in `object_read`). The XML has no page numbers;
locators are section numbers.

Wang and Li argue from conservation of resources theory and the job demands–resources model that
AI use at work is a resource investment that can turn into a demand, and so predicts later burnout
(§2.1). They ran a two-wave survey one month apart of Chinese enterprise employees with work-related
AI experience, recruited by convenience sampling in Chongqing, Zhejiang, Guangdong and Henan: 401 at
wave 1, 385 at wave 2, 313 matched (§3.1). In a cross-lagged panel model with age and income as
covariates (§4.5): T1 AI usage predicted T2 burnout (β = 0.110, p = 0.002) and lower T2 intrinsic
motivation (β = −0.111, p = 0.019); T1 intrinsic motivation predicted lower T2 burnout (β = −0.177,
p < 0.001); T1 burnout predicted T2 AI usage (β = 0.142, p = 0.011). AI usage added about 1% of
variance in T2 burnout (ΔR² ≈ 0.010). By dimension, T1 AI usage predicted cynicism (β = 0.124) and
reduced professional efficacy (β = 0.303) but **not emotional exhaustion** (β = 0.075, p = 0.076). In
the latent sensitivity model the AI usage → burnout path held (β = 0.116, p = 0.003) and the reverse
path lost significance (β = 0.072, p = 0.073) (§4.6).

In the practical section the authors suggest that when AI enters core tasks, employees "may need to
spend additional effort reviewing, verifying, revising, and integrating AI outputs" (§5.2). They did
not measure this.

**Strain-study record.** Design: two-wave panel survey, one-month lag, cross-lagged panel model.
Strain measure: MBI-GS, 15 items, seven-point scale, overall composite (α = 0.923 T1, 0.949 T2);
validated. Use volume: measured with Tang et al.'s (2022) three-item AI usage scale, a rated extent of
involvement (e.g. "I spent most of the time working with artificial intelligence"), not hours; "AI" in
general, not generative AI specifically (the authors flag this, §5.3). Supervision or checking: **not
measured**. Setting and sample: 313 employees in managerial, operational, marketing, financial and
professional roles in four Chinese provinces; 57.5% female.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Contrast. Use amount alone predicts later
  burnout on a validated scale over one month, with no checking measure in the model. This counts
  against any claim that use volume does not matter. It cannot refute the supervision claim, because
  checking was never measured; the authors' own explanation in §5.2 is a reviewing-and-verifying
  story they did not test. The effect is small (about 1% added variance) and does not reach emotional
  exhaustion, the strain dimension closest to "AI brain fry".
- **c1 (the asymmetry exists).** Contrast. The study reports a uniform positive association; it shows
  no subgroup for whom heavy use brings relief.
- **c6 (existing accounts each explain part).** Support. A resource and motivation account
  (intrinsic motivation as the indirect path, b = 0.074) is one rival account of who is strained.
- **Gap A.** Does not close it (no checking amount). It is one of the use-only studies on the
  "against" side of A_STAKES.

## Loci

All matched against `wang2026workplace.txt` (text layer of PMC13603196.xml, sha256 above).

- "As shown in Table 4, after controlling for the autoregressive effects of each variable as well as age and income, T1 AI usage significantly and positively predicted T2 job burnout (β = 0.110, p = 0.002) and significantly and negatively predicted T2 intrinsic motivation (β = −0.111, p = 0.019)." (§4.5)
- "Thus, T1 AI usage accounted for approximately 1% additional variance in subsequent job burnout beyond prior job burnout, intrinsic motivation, age, and income." (§4.5)
- "T1 AI usage significantly predicted higher T2 cynicism (β = 0.124, p = 0.003) and higher T2 reduced professional efficacy (β = 0.303, p < 0.001), whereas its prospective association with T2 emotional exhaustion was weaker and did not reach statistical significance (β = 0.075, p = 0.076)." (§4.5)
- "Items include 'I use AI to accomplish most of my job functions', 'I spent most of the time working with artificial intelligence', 'I worked with artificial intelligence in making major work decisions'." (§3.2; inner curly double quotation marks changed to single per README)
- "When AI is involved in complex or central tasks, employees may need to spend additional effort reviewing, verifying, revising, and integrating AI outputs into their work, which may create additional cognitive and coordination demands." (§5.2)
- "Different forms of AI use, such as generative AI, automation, augmentation, and algorithmic management, may have different implications for employees’ motivation and well-being." (§5.3)

## Caution

- **Author count (corrected by verifier V2).** Two authors: Kaiyue Wang and Yongxin Li (Li is
  corresponding author). The XML's contrib-group tags Tungju Wu as contrib-type "editor", role
  "Academic Editor"; the flattened text layer had listed Wu beside the authors. Crossref, OpenAlex,
  DECISIONS and A3 all give two authors. The card had wrongly added Wu as third author.
- **Short lag, convenience sample, CLPM.** The authors note the traditional CLPM does not separate
  between- and within-person variance (§5.3).
- **"AI" not generative AI.** The usage items do not name a tool type.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 6 of 6 quotations verbatim in the text layer under the stated sections (XML and text-layer
  sha256 recomputed and match); 25 numbers (401 / 385 / 313; one-month interval; four provinces;
  57.5% female; MBI-GS 15 items, seven-point scale, α 0.923 / 0.949; Tang et al. three items;
  β 0.110 p .002, −0.111 p .019, −0.177 p < .001, 0.142 p .011; ΔR² ≈ 0.010 (74.5% vs 73.6%);
  cynicism 0.124, reduced efficacy 0.303, exhaustion 0.075 p .076; sensitivity 0.116 p .003 and
  0.072 p .073; indirect b 0.074); 9 bibliographic fields against Crossref (authors, year, title,
  venue, volume 16, issue 9, article 1587, DOI, issued 2026-09-07).
- Changed: (1) removed Tungju Wu from `apa`, `authors` and the first sentence of What it argues; the
  XML marks Wu as Academic Editor, not author; Caution bullet rewritten. (2) Inner curly quotation
  marks in the §3.2 locus changed to single per README.
