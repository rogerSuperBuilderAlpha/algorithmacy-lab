---
key: gong2026cognitive
apa: "Gong, E. J., Bang, C. S., & Lee, J. J. (2026). Cognitive workload and mental burden in health care professionals interacting with AI: Systematic review and meta-analysis. *Journal of Medical Internet Research*, *28*, e93618. https://doi.org/10.2196/93618"
authors: "Gong, Eun Jeong; Bang, Chang Seok; Lee, Jae Jun"
year: 2026
title: "Cognitive Workload and Mental Burden in Health Care Professionals Interacting With AI: Systematic Review and Meta-Analysis"
venue: "Journal of Medical Internet Research"
volume: "28"
issue: ""
pages: "e93618"
doi: "10.2196/93618"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13437520/"
type: article
facets: [F2, F13, G]
claims: [c2, c12]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: Europe PMC full-text XML of the published article (PMC13437520; 'Received 2026 Feb 16; Revised 2026 Jun 14; Accepted 2026 Jun 15'); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/gong2026cognitive/europepmc_PMC13437520_fulltext.xml, flattened by W4 to gong2026cognitive_from_xml.txt (same folder; text extraction only); date read: 2026-12-18; sha256 (XML): 2e390e4a088668a5c6f31fd0fa303669d91c1b58df562796cd6ccb315dd0d704"
verified: corrected
verified_against: "Europe PMC full-text XML PMC13437520 (sha256 2e390e4a…dd0d704, rehashed) via gong2026cognitive_from_xml.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full: abstract, Introduction, Methods, Results text (selection, characteristics, instruments,
risk of bias, certainty, synthesis), all Discussion subsections, Conclusions. Table cells and the
forest-plot images were not checked one by one; captions were read.

Gong, Bang and Lee review studies of health care professionals who use clinical AI and that measure
cognitive workload or burnout with a validated instrument (NASA-TLX and derivatives; PFI, Mini-Z,
OLBI, CBI; PROSPERO CRD420261284298). They include 21 studies, 2,885 professionals, 7 countries (15
from the US), 2019–2025; 3 RCTs, the rest crossover, simulation and observational designs. Thirteen
studies concern ambient AI documentation (AI scribes), the only category they pool.

For ambient documentation they report lower NASA-TLX temporal demand (SMD −1.46) and effort (SMD
−1.29), lower PFI work exhaustion (MD −0.35, k = 3, prediction interval crosses null) and lower burnout
prevalence (OR 0.47, 95% CI 0.25–0.86, k = 3, PI 0.06–3.82). GRADE certainty: moderate for workload,
low for burnout, very low for imaging AI and decision-support alerts, which gave mixed results and,
per the Principal Findings, "in some cases" raised workload (citing two studies; the sepsis prediction
model went NASA-TLX 43 → 57, while the prostate-MRI study is described elsewhere as no reduction).

The authors frame the clinician's new role as supervising AI output and name the cost "verification
burden", drawn from Bainbridge and the out-of-the-loop literature. They state that no included study
measured it. Verification burden is listed among the prespecified secondary outcomes (Methods,
Eligibility Criteria), and protocol deviation six says "several" prespecified secondary outcomes were
omitted because no study measured them with validated instruments; the deviation does not name them,
so that verification burden was among them is an inference, supported by the Conclusions sentence. They conclude that
whether AI lowers clinicians' mental burden "or simply shifts the demand from documentation to
verification" cannot be answered with present evidence.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Support for the absence only. The review
  is the peer-reviewed statement behind gap A: none of its 21 studies measured the effort of verifying
  AI output. It does not show that supervision drives strain. Its scope is clinical AI and validated
  instruments, so the absence is stated for health care, not for knowledge work at large.
- **c12 (the gap).** Same use, and a **contrast** on the outcome: its pooled burnout result favours AI
  scribes (OR 0.47), a tool whose every draft the clinician reviews and approves. That counts against
  any premise that routine checking of generative-AI output raises burnout. The authors themselves
  grade it low certainty, early-adopter, two products, 8–12 weeks.

## Loci

From the Europe PMC XML (object_read). JMIR has no page numbers; locators are section headings.

- Discussion, Limitations: "Finally, none of the 21 studies directly measured the subtler costs of working with AI. These unmeasured costs include the effort required to verify its output, the tendency to overtrust the system, and the subsequent loss of vigilance. As a result, the original question behind this review (whether AI genuinely reduces the mental burden of clinicians or simply shifts the demand from documentation to verification) cannot be answered with the present evidence and remains a priority for future research."
- Discussion, Principal Findings: "Third, we asked about subtler costs, including the effort required to double-check AI output and the tendency to overtrust it. None of the 21 studies measured these constructs directly with validated tools."
- Conclusions: "AI tool developers should incorporate human-centered design that anticipates verification burden as a primary outcome, a metric that was not directly measured in any included study."
- Methods, Reporting Standards and Protocol Deviations: "Sixth, several prespecified secondary outcomes were omitted because no included studies measured them with validated instruments."
- Discussion, Future Research Directions: "While narrower constructs such as trust, usability, and alert fatigue were assessed in some studies, the broader cognitive-cost framework remains unmeasured."
- Discussion, The Hidden Cost of AI: "We refer to the cognitive cost of reviewing, validating, and reconciling AI-generated outputs with clinical judgment as 'verification burden.'" (inner double quotation marks changed to single)
- Methods, Eligibility Criteria: "Secondary outcomes included alert fatigue, automation bias, trust calibration, verification burden, and System Usability Scale [30]."
- Abstract, Results: "burnout prevalence (OR 0.47, 95% CI 0.25-0.86; k=3; I2=0%; 95% PI 0.06-3.82)"
- Abstract, Results: "GRADE certainty was moderate for cognitive workload reduction with ambient AI, low for burnout reduction with ambient AI, and very low for imaging AI and CDSS outcomes."

## Caution

- **The ledger's quotation is spliced.** GAP_LEDGER (A2 entry) prints "none of the 21 studies directly
  measured ... the effort required to verify its output". In the source these are two sentences; the
  ellipsis joins them. Quote both sentences whole (first locus).
- **Scope of the absence.** "Directly measured ... with validated tools": the Principal Findings
  sentence qualifies it, and Future Research notes that trust, usability and alert fatigue were
  measured. Clinical AI only; medical students and non-clinical AI excluded (Methods, Eligibility).
- **Burnout pool.** Three pre-post studies (Olson, You, Pelletier per the text), single-item or
  validated instruments; no included study used the full MBI. Volunteer early adopters; the authors
  say benefits may be overstated.
- **Not a strain-study row of its own**, but for the record: design meta-analysis; strain measured as
  NASA-TLX and burnout instruments; use volume not analysed; checking not measured; health care, 2,885
  professionals.
- DECISIONS §1 depth (full_text) and PMCID confirmed.

## Verification

- 2026-12-18, verifier V4 (subagent; ran on Opus 5.5, not Fable). Verdict: **corrected**.
- Checked: 8 of 8 quotations verbatim in the flattened text, each under its stated section heading (the
  Limitations passage also found in the XML itself; XML sha256 recomputed and matches); 22 numbers
  (21 studies, 2,885, 7 countries, 15 US, 2019–2025, 3 RCTs, 13 ambient, SMDs −1.46 and −1.29, MD
  −0.35 with k = 3 and PI, OR 0.47 with CI, k and PI, NASA-TLX 43 → 57, burnout pool refs 4/9/38, 8–12
  weeks, two products, no full MBI); 9 bibliographic fields against Crossref (authors, year, title,
  venue, volume 28, no issue, e93618, DOI, issued 2026-08-04).
- **Gap A quotation.** Confirmed: "Finally, none of the 21 studies directly measured the subtler costs
  of working with AI." and "These unmeasured costs include the effort required to verify its output,
  ..." are two consecutive sentences (Discussion, Limitations). The ledger's spliced form joins them
  with an ellipsis; the card already flags this. The absence holds as the review states it, for
  clinical AI and for direct measurement with validated tools; it does not change gap A's verdict.
- Changed: (1) the protocol-deviation claim: deviation six omits "several" secondary outcomes without
  naming them, so the card now cites the Eligibility Criteria list (which names verification burden)
  and marks the link as an inference; a locus for that list was added (checked verbatim). (2) "In two
  studies raised workload" softened to the authors' "in some cases" with the two cited studies
  described as the text describes them. (3) Inner curly quotation marks in one locus changed to single
  per README.
