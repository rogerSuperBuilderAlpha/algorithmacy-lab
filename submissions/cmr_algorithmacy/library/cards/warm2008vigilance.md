---
key: warm2008vigilance
apa: "Warm, J. S., Parasuraman, R., & Matthews, G. (2008). Vigilance requires hard mental work and is stressful. *Human Factors*, *50*(3), 433–441. https://doi.org/10.1518/001872008x312152"
authors: "Warm, Joel S.; Parasuraman, Raja; Matthews, Gerald"
year: 2008
title: "Vigilance Requires Hard Mental Work and Is Stressful"
venue: "Human Factors: The Journal of the Human Factors and Ergonomics Society"
volume: "50"
issue: "3"
pages: "433–441"
doi: "10.1518/001872008x312152"
url: ""
type: article
facets: [F3]
claims: [c4]
role: anchor
load: load-bearing
read_depth: abstract
object_read: "version: abstract only, Crossref record (structured abstract) matched against the Europe PMC record (PMID 18689050; 'Review, Journal Article'); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/warm2008vigilance/crossref.json and europepmc_core_18689050.json; date read: 2026-12-18; sha256: not recorded for the JSON records; full text not read (SAGE, closed per OpenAlex; no open copy found by fetch)"
verified: corrected
verified_against: "Crossref record (abstract) and Europe PMC PMID 18689050; OpenAlex record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract only (Crossref, same text in Europe PMC). Warm, Parasuraman and Matthews review vigilance
research against the older view that monitoring tasks are undemanding and that the vigilance decrement
comes from under-arousal. They review four lines of work: task type (successive versus simultaneous),
perceived mental workload, neural measures of resource demand (transcranial Doppler sonography), and
task-induced stress. Subjective reports show that the workload of vigilance is high and rises with
processing demands; physiological and subjective reports show that vigilance lowers task engagement and
raises distress, more so as difficulty rises. They conclude that vigilance "requires hard mental work
and is stressful", and the application statement extends this to human–machine systems that require
monitoring, "particularly those involving automated subsystems".

## What the paper uses it for

- **c4 (human factors knew that supervising automation is costly).** Anchor for the "what was known"
  half: a peer-reviewed review that monitoring is effortful and stressful, not boring and easy, and
  that this applies to supervising automated subsystems. What it does not carry: the evidence is from
  laboratory vigilance tasks (signal detection over time), not from judging every output of a
  generative system, and its stress is acute task-induced distress, not burnout. Gap B's three
  differences remain to be argued.

## Loci

None (abstract card).

## Caution

- Abstract only. The four-area structure and the conclusion are in the abstract; specific studies,
  effect sizes and the stress instruments (the abstract does not name them) are unread. Goes to
  BROWSER_LIST for the full text.
- Crossref, OpenAlex and Europe PMC all give the DOI in lower case ("x312152"), as DECISIONS does;
  the card now follows the records (DOIs are case-insensitive).
- Review article; Crossref records an F1000 review of it (10.3410/f.1159457.619823), not read.

## Verification

- 2026-12-18, verifier V4 (subagent; ran on Opus 5.5, not Fable). Verdict: **corrected**.
- Checked: no quotations in Loci (abstract card); the two phrases quoted in the body ("requires hard
  mental work and is stressful", "particularly those involving automated subsystems") match the
  Crossref and Europe PMC abstracts verbatim; the four review areas and the results summary; Europe PMC
  pubType "Review, Journal Article"; Crossref has-review relation 10.3410/f.1159457.619823; 9
  bibliographic fields against Crossref (three authors, 2008, title, venue, 50(3), 433–441, DOI).
- Changed: the Caution said Crossref gives the DOI in upper case; the Crossref record (and OpenAlex and
  Europe PMC) give lower case. `doi` and `apa` now use the record's form; Caution rewritten.
- Use check: the c4 bullet keeps to the abstract and states what the source does not carry (lab
  vigilance, acute distress, not burnout). Fair.
