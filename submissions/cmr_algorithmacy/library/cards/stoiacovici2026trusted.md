---
key: stoiacovici2026trusted
apa: "Stoiacovici, C. A., Tănase, A. D., Marin, K. C., & Ilie, A. C. (2026). Trusted but not fully verified: Generative AI use and exposure to errors in clinical documentation among healthcare professionals. *Healthcare*, *14*(21), Article 3660. https://doi.org/10.3390/healthcare14213660"
authors: "Stoiacovici, Carla Aurelia; Tănase, Alina Doina; Marin, Karina Cristina; Ilie, Adrian Cosmin"
year: 2026
title: "Trusted but Not Fully Verified: Generative AI Use and Exposure to Errors in Clinical Documentation Among Healthcare Professionals"
venue: "Healthcare"
volume: "14"
issue: "21"
pages: "3660"
doi: "10.3390/healthcare14213660"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13762670/"
type: article
facets: [F1, F2]
claims: [c2, c3]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: PubMed Central HTML of the published article (PMC13762670; CC BY, MDPI), text layer extracted by the lead; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/stoiacovici2026trusted/stoiacovici2026trusted.html and .txt (tools/fetch.py; FETCH_LOG.tsv); date read: 2026-12-18; sha256 (HTML): 8f1b9e183eb1e02051e8458141c57c031d32a1a2b337b854b49ab856533b86a4; reference fields from crossref.json"
verified: corrected
verified_against: "stoiacovici2026trusted.txt (sha256 da6165df…) from the PMC HTML (sha256 8f1b9e18…, matches FETCH_LOG); crossref.json"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full in the PMC text layer: abstract, sections 1–5, Tables 1–7 as text, Appendix B item notes.
PMC HTML has no page numbers; locators are section numbers.

Stoiacovici, Tănase, Marin and Ilie (Victor Babeș University of Medicine and Pharmacy, Timișoara)
surveyed healthcare professionals at one Romanian tertiary hospital, January–March 2026 (§2.1). Of 315
invited, 145 returned a questionnaire (46.0%) and 126 were analysed (40.0% of those invited; §3.1;
the abstract pairs 126 with "46.0% of 315 invited"); 56 (44.4%) were regular users, defined as weekly or more
GenAI use for clinical documentation over three months (abstract; §2.2). They ask whether clinicians
who rely on GenAI also check its output, and whether regular use goes with lower documentation burden
and emotional exhaustion (§1).

Findings:
- Regular users reported a median of 2.4 hours a week of GenAI use (IQR 1.7–3.3; range 0.5–8.7),
  mostly ChatGPT (89.3%), mostly for referral and discharge letters and discharge summaries (Table 2,
  §3.2).
- Users said they verified a mean 70.3% of outputs line by line (SD 17.5); 64.3% had met at least one
  clinically relevant error. Higher trust went with less verification (ρ = −0.31); users who had met
  an error verified more (74.1% vs 63.5%) (§3.2).
- Emotional exhaustion (MBI-EE, nine items, own Romanian translation, α = 0.91) did not differ
  significantly between users and non-users: unadjusted −2.7 (p = 0.073), after overlap weighting
  −1.7 (95% CI −5.9 to 2.5; p = 0.427). Documentation burden was lower among users unadjusted (−7.8,
  p = 0.006) but not after weighting (−4.8, p = 0.204) (§3.3; §3.5). The authors call both results
  "inconclusive" (§4.4).

The authors tie incomplete verification to automation misuse and automation bias, and they note the
benign reading that experienced users verify selectively (§4.2). They suggest that "verification and
editing absorb part of the time saved in drafting" (§4.4). Their recommendations are institutional:
treat verification "as a distinct, trainable behavior", check drafts against the source record, name
approved tools and permitted data, specify "who is responsible for verification", and create an error
reporting route (§4.3, §4.6).

**Strain-study record.** Design: single-centre cross-sectional survey; users against non-users after
propensity-score overlap weighting. Strain measure: MBI emotional exhaustion subscale, nine items,
0–54, locally translated (no validated Romanian version; §2.3). Use volume: measured among users as
self-reported weekly hours; used as a descriptive, not as a predictor of exhaustion; the exposure in
the exhaustion model is user versus non-user. Supervision or checking: measured among users only, as a
self-estimated percentage of outputs verified line by line; related to trust and error exposure, never
to exhaustion. Setting and sample: "Pius Brînzeu" Clinical Emergency County Hospital, Timișoara;
physicians, residents, nurses, public health specialists; 126 respondents, 56 regular users.

## What the paper uses it for

- **c2 (supervision, not use volume, drives strain).** Support only as the clearest instance of the
  gap. The same 56 users report use hours, a checking share and an MBI-EE score, and the authors never
  relate the three. Gap A's sentence rests on this absence: the data to test supervision against use
  volume exist here, and the analysis was not run. The paper gives no evidence for or against c2. Its
  one strain result (users against non-users) shows no significant exhaustion difference, which is
  mild evidence against "AI use raises exhaustion" and silent on supervision.
- **c3 (checking AI output is labour).** Support. Users checked about seven in ten outputs line by line,
  and the authors argue that verification and editing absorb part of the time saved (§4.4) and should
  be a designated, trained duty (§4.6).

## Loci

All from the PMC HTML text layer (object_read), matched against `stoiacovici2026trusted.txt`.

- Abstract: "Users verified a mean of 70.3% (95% CI 65.6–75.0) of outputs line by line, and 36 (64.3%; 95% CI 51.2–75.5) had encountered at least one clinically relevant error."
- Abstract: "Associations with documentation burden and emotional exhaustion were inconclusive. Institutions should treat verification as a distinct, trainable behavior and pair access with explicit confidentiality guidance."
- §2.3: "Emotional exhaustion was measured with the nine-item emotional exhaustion subscale of the Maslach Burnout Inventory (MBI-EE) [27], scored 0–54. No formally validated Romanian version of the MBI-EE was available"
- §2.3: "Regular users additionally reported their weekly hours of GenAI use, the tools used and the documentation tasks for which they used them (multiple-response items), their self-estimated documentation time saved per working day, the percentage of GenAI outputs that they verified line by line before incorporation into the record"
- §3.5: "After weighting, the difference in documentation burden was attenuated and no longer statistically significant (−4.8 points, 95% CI −12.1 to 2.6; p = 0.204), as was the difference in emotional exhaustion (−1.7 points, 95% CI −5.9 to 2.5; p = 0.427)."
- §4.2: "The survey cannot distinguish calibrated selective review from complacency"
- §4.4: "Task-level time savings may be real while total documentation burden is unchanged, because verification and editing absorb part of the time saved in drafting and because burden has organizational contributors that a drafting tool cannot address [37]."
- §4.5: "the verification measure was a self-estimated percentage rather than an observed behavior"
- §4.3: "Institutions should make explicit which tools are approved, which data may be entered, who is responsible for verification, and how errors should be reported [31]"

## Caution

- **Locators.** Section numbers are the article's own headings as they stand in the text layer (§2.1–
  §5); I checked each locus's line against the heading above it. No page numbers in this object; take
  pages from the MDPI PDF before quoting.
- **Small and selected.** 56 users; 46% response; effective weighted samples 29.1 users and 33.9
  non-users (§3.5). E-values 1.97 and 1.70.
- **Self-reported checking.** The verification share is a self-estimate (§4.5); checking was not asked
  of non-users or occasional users.
- **Ethics date.** Approval No. 316 is dated 7 April 2025 for data collected January–March 2026
  (§2.3); not an error on its face, noted only.
- **Clinical documentation, consumer chatbots.** Not general knowledge work; not integrated scribes.
- **DECISIONS §4a row confirmed** (design, MBI-EE nine items, hours not entered as a predictor of
  exhaustion, checking share related to trust and errors only, 126/56).

## Verification

2026-12-18, verifier V1 (Fable subagent). Verdict: **corrected**.

Checked: 9 of 9 Loci quotations verbatim, each under the stated section heading. Numbers checked
(about 30): 315 invited, 145 returned (46.0%), 126 analysed, 56 users (44.4%), median 2.4 h/week (IQR
1.7–3.3, range 0.5–8.7), ChatGPT 89.3%, verification 70.3% ± 17.5, 36 (64.3%) errors, ρ = −0.31,
74.1% vs 63.5%, MBI-EE nine items α = 0.91 with local translation, unadjusted −2.7 (p = 0.073) and
−7.8 (p = 0.006), weighted −1.7 (p = 0.427) and −4.8 (p = 0.204), effective n 29.1/33.9, E-values 1.97
and 1.70, approval No. 316 of 7 April 2025, January–March 2026. Text search finds no analysis relating
use hours or verification share to exhaustion: the gap-A reading holds. Bibliographic fields against
Crossref (8). Change: the sample sentence said "126 were analysed (46.0% response)"; the article gives
145 returns (46.0%) and 126 analysed (40.0% of invited) (§3.1), while the abstract pairs 126 with
46.0%. Corrected in "What it argues". Gap A unaffected.
