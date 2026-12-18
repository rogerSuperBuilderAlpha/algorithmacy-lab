---
key: dhiman2026verification
apa: "Dhiman, S. (2026). Verification fatigue in human-in-the-loop creative review pipelines: Structured checklists as a countermeasure to automation bias in brand-asset review [Preprint]. SSRN. https://doi.org/10.2139/ssrn.7479579"
authors: "Dhiman, Siddharth"
year: 2026
title: "Verification Fatigue in Human-in-the-Loop Creative Review Pipelines: Structured Checklists as a Countermeasure to Automation Bias in Brand-Asset Review"
venue: "SSRN"
volume: ""
issue: ""
pages: ""
doi: "10.2139/ssrn.7479579"
url: ""
type: preprint
facets: [F1, F3, F9]
claims: [c3, c4]
role: contrast
load: exists
read_depth: abstract
object_read: "version: Crossref record for the SSRN posting (posted-content, group title SSRN, record created 2026-09-19T00:58:59Z), abstract read in full; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/dhiman2026verification/crossref.json (sha256 93838ca0d87eb0841ccc1443acdb79546e0a7843c519d26c52d83e70a883cdbb), with openalex.json in the same folder; date read: 2026-12-18. The paper was not read: SSRN returned 403 to S4 (FETCH_LOG.tsv) and no open copy was found."
verified: verified
verified_against: "crossref.json (sha256-matched) and openalex.json; V5, 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract card: only the Crossref abstract was read.

Dhiman argues that generative tools move creative teams from producing brand assets to reviewing them,
so the human role narrows to repeated approve-or-reject decisions. The risk he names is "verification
fatigue": reviewer vigilance declines over a continuous review session, so off-brand, non-compliant or
flawed synthetic assets pass more often as the session goes on. He grounds this in the
human-in-the-loop governance literature (oversight as a designed control point that can fail) and in
cognitive ergonomics (vigilance decrement, automation bias, supervisory control workload). He
**proposes** a controlled experiment with 16 to 20 participants comparing open visual review
(Condition A) against review with structured micro-checklists for typography, colour contrast and
geometry (Condition B). Outcomes would be error-detection and error-escape rates across the review
sequence, plus NASA-TLX workload. He expects checklists to slow the decline in detection at some cost
in speed, with implications for review-interface design. The abstract reports no results.

## What the paper uses it for

- **c3 (checking AI output is labour).** Support, by framing: a named construct ("verification
  fatigue") for the shift from producing to reviewing generative output, in a commercial creative
  setting.
- **c4 (human factors knew; what transfers).** Contrast for gap B. It transfers vigilance decrement,
  automation bias and supervisory-control workload to reviewing generative-AI output, which is part of
  gap B's move. Its remedy is an interface and task aid for one reviewer (checklists), not a job-, team-
  or firm-level remedy, and its target outcome is detection accuracy, not strain. So it does not
  close gap B; it shows that the HF-to-GenAI-review transfer is in print at the interface level.

**Bearing on the gaps (late addition, as asked).**
- **Gap A: no.** No field data; no use-volume or strain measure.
- **Gap B: yes, narrows only the interface-level part.** See c4 above. Nothing in the abstract makes
  the three-point contrast or derives organizational remedies.
- **Gap D (D3a): no.** It proposes, and has not run, a controlled comparison. The manipulated factor
  is a checklist used by a single reviewer, not a coordination mechanism among people; the workload
  outcome is NASA-TLX, a task-load index, not a burnout, exhaustion, fatigue or technostress scale.
  If run as proposed it still would not fill D3a.

## Loci

None (abstract card).

## Caution

- **Title.** The Crossref title field carries the subtitle inside stray HTML ("Verification Fatigue
  in Human-in-the-Loop Creative Review Pipelines&amp;nbsp; <div> Structured Checklists as a
  Countermeasure to Automation Bias in Brand-Asset Review </div>"). OpenAlex runs the two together. I
  joined them with a colon; the title given in the run's brief (main title only) is correct as far as
  it goes.
- **A proposal, not a study.** The abstract describes a planned experiment; there are no data.
- **Tier.** Single-author SSRN preprint; Crossref gives no affiliation (ORCID 0009-0004-6158-2558,
  authenticated). No institution seen, so FACETS Rule 5 (named institution for preprints) is not met
  on what I read.
- **Date.** Crossref issued 2026; record created 2026-09-19.
- **BROWSER_LIST.** Add (SSRN 403). Low priority: the abstract already shows it cannot close A, B or
  D3a.

## Verification

2026-12-18, verifier V5 (Fable subagent). Verdict: **verified** (no change).

- Bibliographic fields checked (6): author (authenticated ORCID 0009-0004-6158-2558, no
  affiliation), year 2026, title (the Crossref field holds the subtitle inside HTML, as the card
  says; joining it with a colon is reasonable), SSRN posted-content, DOI, record created
  2026-09-19. crossref.json sha256 matches.
- Quotations: Loci None (abstract card). The construct "verification fatigue" and every design detail
  in the body (16 to 20 participants, Conditions A and B, checklist targets, detection and escape
  rates, NASA-TLX, expected trade-off) match the Crossref abstract.
- Numbers checked (2): 16–20 participants; two conditions.
- Uses: c3 and c4 are fair. The negative bearings on gaps A, B and D3a follow from the abstract.
  `read_depth: abstract` is honest. The card asks for a BROWSER_LIST entry; Dhiman is not yet on
  BROWSER_LIST.md.
