---
key: sanmark2026evaluation
apa: "Sanmark, E., Vartiainen, V., Sanmark, J., Wettin, K., Saari, L., & Entezarjou, A. (2026). Evaluation of an AI medical scribe after 236,153 notes generated across care levels in a European health system: Mixed methods retrospective observational study. *JMIR Medical Informatics*, *14*, Article e90052. https://doi.org/10.2196/90052"
authors: "Sanmark, Enni; Vartiainen, Ville; Sanmark, Johan; Wettin, Katarina; Saari, Lukas; Entezarjou, Artin"
year: 2026
title: "Evaluation of an AI Medical Scribe After 236,153 Notes Generated Across Care Levels in a European Health System: Mixed Methods Retrospective Observational Study"
venue: "JMIR Medical Informatics"
volume: "14"
issue: ""
pages: "e90052"
doi: "10.2196/90052"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13354122/"
type: article
facets: [F1, F2, F13]
claims: [c2, c3]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: PMC HTML of the version of record (JMIR Med Inform 2026 Jul 10;14:e90052; PMCID PMC13354122); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/sanmark2026evaluation/sanmark2026evaluation.html (sha256 715cfa8a02261d548d8cb5c4bbbe294851d86a94b1c023aaa363b26b212e044f) and its text layer sanmark2026evaluation.txt (sha256 a32f0317ea17bbce26ddb2191e6bbdafaa933bcb6593bca5e72af6fdb1809431), fetched by S4 (FETCH_LOG.tsv); date read: 2026-12-18, abstract through conflicts-of-interest read in full; the seven multimedia appendices (survey instrument included) not read; reference fields from crossref.json in the same folder"
verified: corrected
verified_against: "PMC HTML of the version of record (sha256 715cfa8a…212e044f, rehashed) via sanmark2026evaluation.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full from the PMC HTML (body, tables, notes). The appendices, including the survey instrument,
were not read. The PMC page has no page numbers; locators are section headings.

Sanmark and colleagues evaluate one CE-marked AI medical scribe (Tandem, versions 1.0–1.1) deployed
across Capio Ramsay Santé in Sweden, 26 April 2024 to 27 October 2025. They join two data sources:
editing metadata on 236,153 notes from 1,295 clinicians (after removing 138,196 notes with no recorded
edit and 2,247 with edit times over three hours), and a one-time survey of "fully onboarded" clinicians
(three months of use, over 100 notes, at least one document, at least one conversational edit): 517
eligible, 451 invited, 177 responded (Results, Overview). The tool forbids transfer of a note to the
record "without a mandatory review period" (Introduction), so every note in scope passes a human check.

Findings. Recalled documentation time per note fell from 6.69 to 4.72 minutes. On a 5-point item,
"I can work without feeling stressed by administrative tasks", the mean rose from 2.41 (recalled,
without the scribe) to 3.14 (with it), P<.001, median change 0 (Survey-Related Results). Median editing
time was 93 seconds and did not fall with continued use (84.0 vs 84.5 s, first two months vs later).
In clinician-level regressions, longer median editing time went with a smaller improvement on the
stress item (β = −0.003 per second, 95% CI −0.005 to −0.001, P = .01; IPW-weighted the same, P = .01);
it did not predict change in perceived documentation time (β = 0.006, P = .06) or presence with
patients (β = −0.001, P = .52). Perceived ease of use predicted all three (stress β = 1.796, P<.001),
but only about 15 respondents formed the "not easy" reference group (Table 2 note c). The authors read
the stress result as a benefit of automation and a sign that scribes "may contribute meaningfully" to
clinicians' work experience (Discussion).

**Strain-study record.** Design: single-arm observational, retrospective paired recall (before vs
with the scribe) in one survey, linked to logged editing metadata; preregistered on OSF on 7 Oct 2025,
three weeks before data close, with the regression models added as exploratory (Methods). Strain
measure: one 5-point item on administrative stress, built for this survey; not a validated scale; the
outcome is a recalled change score. Use volume: logged (notes per clinician) and used as an
eligibility threshold; not entered as a predictor of the stress change in the models reported (the
IPW response model used note volume). Checking: measured as logged editing time inside the scribe
(first to last input event, idle time included); clinician median entered as a predictor. Edits made
after transfer to the record are not seen. Setting and sample: Swedish integrated provider, primary,
secondary and hospital care; 1,295 clinicians in the metadata (66.5% general practitioners), 177
survey respondents.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Weak support in the direction of the
  claim, and the only field result of its kind found by A2: a logged amount of checking (editing
  time) relates to a stress change score, so more checking goes with less relief. It stretches the
  source in four ways: (a) the coefficient is tiny per second and the outcome is one unvalidated,
  recalled item; (b) use volume is not a competing predictor in the same model; (c) the tool lowered
  reported stress overall, so checking appears as a drag on relief, not as a source of strain;
  (d) the sample is the selected group that kept using the tool. Gap A (A3 wording) stays open: no
  validated multi-item scale and no use-amount coefficient beside the checking coefficient.
- **c3 (checking AI output is labour).** Support. Every note must be reviewed before transfer; the
  authors log the review as editing time (median 93 s per edited note) and treat it as documentation
  work. About 42% of generated notes show no edits, and the authors cannot tell whether these were
  accepted, edited later in the record, or discarded (Discussion).
- **Counts against.** As a scribe study it also counts against the bare premise that supervising AI
  raises strain: with review mandatory on every note, mean reported administrative stress fell.

## Loci

All matched against `sanmark2026evaluation.txt` (PMC HTML text layer, sha256 above). Section headings
as locators; no page numbers in this version.

- "Clinicians cannot transfer AI-generated notes to the medical record without a mandatory review period, and input of large unreviewed text blocks is restricted." (Introduction)
- "Secondary outcomes were change in responses to questions 'I can work without feeling stressed by administrative tasks' and 'I feel fully present with the patient during the consultation' in a 5-point Likert scale." (Methods, Participants, Setting, and Exposure)
- "The survey was developed specifically for this evaluation, with some clinician Likert items adapted from a patient survey by Mishra et al [28]." (Methods, Survey)
- "Editing time was defined as the interval between the first and last recorded input event (keyboard edit, dictation, or conversational edit) on a given note, without exclusion of idle time" (Methods, Statistical Analysis)
- "On a 5-point Likert scale (Figure 4), mean ability to work without stress related to administrative tasks was higher after the introduction than before (2.41 vs 3.14; P<.001), although the median change was 0 points (95% CI 0‐1)." (Results, Survey-Related Results)
- "Lower objective editing time was significantly associated with reduced administrative stress (β=−0.003, 95% CI −0.005 to −0.001; P=.01), but it did not significantly predict perceived documentation time (β=0.006, 95% CI 0.000-0.012; P=.06) or presence with patients (β=−0.001, 95% CI −0.002 to 0.001; P=.52)." (Results, Survey-Related Results)
- "In our study, the reduction in stress was associated both with the perceived ease of use of the AI medical scribe and with shorter editing time for the generated notes." (Discussion, Principal Findings)
- "Although this was a mixed methods study, the survey component was not controlled: it was administered only once and did not include a comparison group." (Discussion, Strengths and Limitations)

Quotation marks inside the source are changed from curly double to single quotes, per README (verifier V2; the card had kept them as printed).

## Caution

- **Vendor authorship.** Three of six authors work for or own equity in Tandem Health; one works for
  Capio (Conflicts of Interest). The authors state that the analyst (VV) has no vendor tie.
- **Reporting quirks.** The Results section prints the before/after means in the order "(2.41 vs
  3.14)" after "higher after the introduction than before", so the order is reversed relative to the
  sentence; the abstract gives "mean 3.14 vs 2.41". The Methods say the editing-time predictor is the
  median in seconds, then say "sensitivity analyses using median edit times instead of mean log-edit
  times produced consistent conclusions" (Statistical Analysis), which reverses which is primary. The
  Conflicts statement records that an internal editorial annotation was left in an earlier circulated
  version. None of these changes the β cited above.
- **Direction of the stress item.** The item is phrased positively ("I can work without feeling
  stressed"); a higher score means less stress. The negative β means longer editing went with a
  smaller gain on that item.
- **Survivor sample.** Eligibility required sustained use and a conversational edit; the authors flag
  survivor bias. The 42% of unedited notes were excluded from the editing analysis.
- **Not read.** Multimedia Appendix 1 (the survey instrument, translated from Swedish) and the other
  appendices.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected** (format only).
- Checked: 8 of 8 quotations verbatim in the text layer under the stated headings (HTML and text-layer
  sha256 recomputed and match); 30 numbers (26 Apr 2024 – 27 Oct 2025; Tandem versions 1.0–1.1,
  CE-marked; 236,153 notes, 1,295 clinicians; 138,196 and 2,247 excluded, 3-hour cutoff; 517 / 451 /
  177; ≥3 months, >100 notes; 6.69 → 4.72 min; stress 2.41 → 3.14, median change 0, abstract order
  3.14 vs 2.41; editing median 93 s; 84.0 vs 84.5 s; β −0.003 (−0.005 to −0.001) P .01, IPW P .01;
  0.006 P .06; −0.001 P .52; ease of use 1.796 P < .001; ~15 in the reference group; OSF 7 Oct
  2025, three weeks before close; 66.5% GPs; ~42% unedited); 9 bibliographic fields against Crossref
  (6 authors, year, title, venue, volume 14, no issue, e90052, DOI, issued 2026-07-10). Conflicts of
  interest checked: JS, LS and AE give Tandem Health affiliations, LS holds equity, KW is employed by
  Capio, VV does the analysis without vendor tie.
- Changed: inner curly quotation marks in the Methods locus changed to single, and the note under
  Loci updated, per README. Content unchanged; the c2 reading and its four stretches match the
  source.
