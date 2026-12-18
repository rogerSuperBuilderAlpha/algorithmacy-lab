---
key: olson2025use
apa: "Olson, K. D., Meeker, D., Troup, M., Barker, T. D., Nguyen, V. H., Manders, J. B., Stults, C. D., Jones, V. G., Shah, S. D., Shah, T., & Schwamm, L. H. (2025). Use of ambient AI scribes to reduce administrative burden and professional burnout. *JAMA Network Open*, *8*(10), Article e2534976. https://doi.org/10.1001/jamanetworkopen.2025.34976"
authors: "Olson, Kristine D.; Meeker, Daniella; Troup, Matt; Barker, Timothy D.; Nguyen, Vinh H.; Manders, Jennifer B.; Stults, Cheryl D.; Jones, Veena G.; Shah, Sachin D.; Shah, Tina; Schwamm, Lee H."
year: 2025
title: "Use of Ambient AI Scribes to Reduce Administrative Burden and Professional Burnout"
venue: "JAMA Network Open"
volume: "8"
issue: "10"
pages: "e2534976"
doi: "10.1001/jamanetworkopen.2025.34976"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12492056/"
type: article
facets: [F2, F13]
claims: [c1, c2]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: PMC JATS XML of the version of record (PMC12492056; CC BY; published 2 Oct 2025); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/olson2025use/PMC12492056.xml (sha256 9b78395100056270398d9433bce7167b2c6b8ca98dfd391a850298c94db8890a) and text layer olson2025use.txt (sha256 39bcb136d3336ddeeb8e06584e79293247cb530fd5f4995f92d382c8e67e9dad), fetched 2026-12-18 by the earlier W2 agent from NCBI eutils (provenance.txt); date read: 2026-12-18; read in full (key points, abstract, methods, results, discussion, limitations); Supplement 1 not read; Table 2 and 3 cells only as quoted in the text"
verified: verified
verified_against: "PMC JATS XML PMC12492056 (sha256 9b783951…4db8890a, rehashed) via olson2025use.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full from the PMC XML; Supplement 1 not read. Locators are section headings.

Olson and ten co-authors report a multicenter quality-improvement evaluation of one ambient AI scribe
(Abridge) in six US health systems, 1 February to 31 October 2024 (Methods). Ambulatory physicians and
advanced practice practitioners volunteered through their systems' digital health leaders and answered
a survey before and 30 days after starting the scribe. Of 451 enrolled, 272 completed both surveys and
263 were analysed; one academic site did not ask the burnout item, so 194 entered the primary analysis
(Results). The scribe drafts a note that the clinician views and edits on a portal before it is
imported into the record (Methods).

Findings. The share reporting burnout fell from **51.9% to 38.8%** (OR 0.26, 95% CI 0.13–0.54;
hierarchical logistic regression with clinicians nested in sites). On 10-point transformed scales,
note-related cognitive task load fell 2.64 points, after-hours documentation fell 0.90 hours a week,
and the burnout score fell from 4.59 to 4.12 (Abstract; Results). The authors suggest that small time
savings "may have an outsized influence" on burnout (Discussion).

**Strain-study record.** Design: single-group pre–post survey, 30 days, no control group;
preregistered analysis plan (reference 23, not read); one-sided P < .05; no correction for multiple
comparisons on secondary outcomes. Strain measure: the single-item Mini-Z burnout question (validated
against MBI emotional exhaustion, per the authors), dichotomized at ≥3; plus a 3-item note-related
task-load composite adapted from NASA-TLX. Use volume: not measured; exposure is 30 days of access.
Supervision or checking: **not measured**; the workflow includes viewing and editing every draft, but
no review time or edit rate is reported, and the authors note the findings were "not paired with
quantitative data on clinical documentation efficiency from the EHR". Setting and sample: 263
ambulatory clinicians (88.2% physicians; 63.9% academic), six US systems; surveys distributed by the
vendor at five sites; not anonymous.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Contrast. Clinicians who must view and
  edit every AI draft reported less burnout and lower note-related task load after a month. This
  counts against the premise that supervising generative-AI output raises strain. Like the scribe
  trials, it compares a draft-and-review workflow with writing notes oneself, so it shows that
  reviewing a draft can be lighter than producing the text; it does not compare supervising with
  coordinating, and it does not measure the review.
- **c1 (the asymmetry exists).** Contrast for the premise; this is a relief result for a group whose
  AI use consists of reviewing drafts.
- **Gap A.** Does not close it (no use amount, no checking amount). A2's note holds: "None enters
  editing or review time as a predictor".

## Loci

All matched against `olson2025use.txt` (text layer of PMC12492056.xml, sha256 above).

- "After 30 days with the ambient AI scribe, the proportion of participants experiencing burnout decreased significantly from 51.9% to 38.8% (odds ratio, 0.26; 95% CI, 0.13-0.54)." (Abstract, Results)
- "After recording, documentation was instantaneously generated in a standard medical office note format on a secure online portal that allowed viewing and editing." (Methods, Participants, Setting, and Intervention)
- "Burnout was assessed with a 5-point, single-item metric that has been validated against the emotional exhaustion domain of the full Maslach Burnout Scale.17,18,19" (Methods, Measures)
- "The statistical analysis plan was preregistered, including a commitment to report null findings.23" (Methods, Statistical Analysis)
- "There was no control group to adjust for temporal trends." (Discussion, Limitations)
- "These early adopters may have responded favorably to please their digital health leadership, as the survey was not anonymous." (Discussion, Limitations)

## Caution

- **Design.** DECISIONS recorded the design as "n/r"; it is a quality-improvement pre–post survey with
  no control group, 30-day follow-up, convenience sample, vendor-distributed at five sites.
- **Internal count mismatch.** Methods say site 5 "included 63 participants"; Table 1 lists 69 for
  site 5, and the Limitations say "69 respondents". The burnout sample of 194 equals 263 − 69.
- **Single-item burnout measure**, dichotomized; one-sided tests.
- **Title.** The XML repeats the title with a short running title; the article title is "Use of
  Ambient AI Scribes to Reduce Administrative Burden and Professional Burnout", which matches the
  search record DECISIONS cited.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified**.
- Checked: 6 of 6 quotations verbatim in the text layer under the stated headings (XML and text-layer
  sha256 recomputed and match); 2 further quoted phrases in the body ("may have an outsized
  influence", "not paired with quantitative data on clinical documentation efficiency from the EHR")
  found; 24 numbers (1 Feb – 31 Oct 2024, 6 systems, 451, 272, 263, 194, 51.9% → 38.8%, OR 0.26 with
  CI, 2.64, 0.90 h, 4.59 → 4.12, 88.2%, 63.9%, 1-sided P < .05, no multiple-comparison correction,
  cutoff ≥3, 3-item NASA-TLX composite, 10-point transformation, vendor distribution at 5
  organizations, site 5 = 63 in Methods vs 69 in Table 1 and Limitations); 10 bibliographic fields
  against Crossref (11 authors, year, title, venue, volume 8, issue 10, e2534976, DOI, issued
  2025-10-02, publisher).
- Changed: nothing. Note for the hand-check: the XML also carries an fpage "e2534982"; it belongs to
  the related commentary block, not to this article (elocation-id e2534976).
