---
key: liu2026first
apa: "Liu, X., Song, H., & Terwiesch, C. (2026). *The first draft problem: Productivity, quality, and physiological strain in LLM-assisted writing* [Preprint]. SSRN. https://doi.org/10.2139/ssrn.7309400"
authors: "Liu, Xufei; Song, Hummy; Terwiesch, Christian"
year: 2026
title: "The First Draft Problem: Productivity, Quality, and Physiological Strain in LLM-Assisted Writing"
venue: "SSRN Electronic Journal (preprint)"
volume: ""
issue: ""
pages: ""
doi: "10.2139/ssrn.7309400"
url: ""
type: preprint
facets: [F1, F2]
claims: [c2, c3, c1]
role: support
load: load-bearing
read_depth: abstract
object_read: "version: SSRN preprint abstract as deposited in Crossref (type posted-content; issued 2026; no posting date); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/liu2026first/crossref.json and openalex.json (fetched by S4); date read: 2026-12-18. Full text not read: SSRN returned 403 (FETCH_LOG); a web search on 18 Dec found no author or repository copy. No PDF saved."
verified: verified
verified_against: "Crossref record (deposited abstract) and OpenAlex record (authors, institutions); FETCH_LOG row (SSRN 403); 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract card: only the abstract deposited with Crossref was read.

Liu, Song and Terwiesch study the "first draft problem": an LLM draft does not remove documentation
work but moves it into revising and editing. They report two preregistered studies. **Study 1:** an
online experiment with 16 clinicians writing documentation after a teletherapy encounter. Against their
hypotheses, editing an LLM draft rather than writing from scratch brought no average time saving or
quality gain; clinicians split between heavy revisers (no time saved, much better quality) and light
revisers (time saved, no quality change). **Study 2:** a lab experiment with 100 university students
summarizing video interviews, with keystroke logs, "validated self-reports of workload", and
physiological and eye-tracking measures. Editing cut completion time by roughly 70%, raised quality and
lowered self-reported workload, yet physiological markers showed fatigue accumulating faster when
editing an LLM draft than when writing from scratch. The authors conclude that editing lowers reported
cognitive load while "the body still tires faster over time".

**Strain-study record (from the abstract only).** Design: two preregistered experiments; the
editing-vs-writing role is manipulated within or between subjects (not stated). Strain measure:
"validated self-reports of workload" (instrument not named) and physiological fatigue markers (not
named). Use volume: held by design (one task per condition). Checking: manipulated as the editing
condition; amount of revision logged by keystrokes. Setting and sample: 16 clinicians (online); 100
university students (lab).

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** The closest experimental support found:
  with the task held fixed, working as the editor of an AI draft rather than as the writer is
  manipulated, and physiological fatigue rises faster in the editing role. It stretches: the
  self-reported workload goes the other way (lower when editing), the fatigue result is from students
  in a lab, and the clinician study reports no strain result in the abstract.
- **c3 (checking AI output is labour).** Support: the abstract's own framing is that the draft
  "relocates" documentation work "into revising and editing".
- **c1 (the asymmetry exists).** Weak support: heterogeneity in how clinicians engage with the same
  draft (heavy vs light revisers) is a case of the same tool producing different work.
- **Gap A.** Does not close it (an experiment, not a field study of employed workers, and no
  validated burnout or fatigue scale named). It may bear on gap E only through the solitary editor
  role; there is no shared-AI arm.

## Loci

None (abstract card).

## Caution

- **Preprint; institution confirmed from the registry only.** OpenAlex lists all three authors at the
  University of Pennsylvania. The SSRN page itself was not seen. Under FACETS Rule 5 the work is a
  preprint with a named institution (per OpenAlex); keep it as a lead until the full text is read.
- **The two strain signals disagree** (self-report down, physiology up). Any use must report both.
- Physiological measures, sample details for Study 2, and preregistration identifiers are not in the
  abstract. Goes to BROWSER_LIST for the SSRN PDF.
- E3's description ("the reviewing role is manipulated and strain is the named outcome") matches the
  abstract.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified** (at abstract depth).
- Checked: no quotations in Loci (abstract card); the phrases quoted in the body ("validated
  self-reports of workload", "relocates", "into revising and editing", "the body still tires faster
  over time") are in the Crossref abstract; 3 numbers (16 clinicians, 100 students, roughly 70%);
  8 bibliographic fields against Crossref and OpenAlex (3 authors, year 2026 with no posting date,
  title, SSRN / posted-content, DOI, publisher Elsevier BV, University of Pennsylvania for all
  three). FETCH_LOG shows SSRN 403. The web-search claim (no author copy) was not rerun.
- Changed: nothing.
