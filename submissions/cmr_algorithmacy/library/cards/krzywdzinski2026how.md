---
key: krzywdzinski2026how
apa: "Krzywdzinski, M., Wotschack, P., Gonnermann-Müller, J., & Gronau, N. (2026). How team organization influences the ability to solve automation failures: An experimental study on human–AI decision-making in teams. *AI & Society*, *41*(4), 3605–3620. https://doi.org/10.1007/s00146-025-02761-5"
authors: "Krzywdzinski, Martin; Wotschack, Philip; Gonnermann-Müller, Jana; Gronau, Norbert"
year: 2026
registered_year: 2025
title: "How team organization influences the ability to solve automation failures: an experimental study on human–AI decision-making in teams"
venue: "AI & Society"
volume: "41"
issue: "4"
pages: "3605–3620"
doi: "10.1007/s00146-025-02761-5"
url: "https://link.springer.com/article/10.1007/s00146-025-02761-5"
type: article
facets: [F4, F6, F7]
claims: [c8, c9]
role: method
load: exists
read_depth: partial
object_read: "version: publisher PDF, version of record (Open Access, 'Published online: 2 December 2025', issue header 'AI & SOCIETY (2026) 41:3605–3620', 'corrected publication 2025'); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/krzywdzinski2026how/krzywdzinski2026how.pdf (folder and files renamed to the volume year by the lead, 2026-12-18), read through krzywdzinski2026how_reading_order.txt (added by W4); fetched from link.springer.com per FETCH_LOG.tsv; date read: 2026-12-18; sha256 (PDF): 8a52c1190558cd7f6d85ec793d5efadf56b0ce58178faceac3f2d17011e84e1f"
verified: corrected
verified_against: "publisher PDF krzywdzinski2026how.pdf (sha256 8a52c119…e84e1f, rehashed), page by page with pdftotext; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read: abstract; 3.2 Experiment design; 3.3 Measurement; Table 1 (sample); results of the SEM; 5.1–5.3.
Not read: Introduction and theory sections in full, the appendix tables.

Krzywdzinski, Wotschack, Gonnermann-Müller and Gronau run a laboratory experiment in the Industrial
Transformation Lab, University of Potsdam. Two-person teams run a simulated lens production line with
six programmed machine breakdowns and a tablet AI assistant whose output is identical for every team
(correct in four scenarios, wrong in two, with stated probabilities). People are recruited individually
and randomly assigned to a **hierarchical** team (the person at machine 2 is leader and decides) or a
**self-managed** team (equal rights, joint responsibility). After exclusions 87 runs remain: 49
self-managed, 38 hierarchical. Outcomes are productivity (production time) and quality (errors);
communication frequency and quality are coded by two observers and self-rated.

Self-managed teams communicate more and better, which gives higher productivity and fewer errors; SEM
shows full mediation by communication. The authors argue for self-management or better communication in
hierarchies in AI-assisted production.

**Strain-study record.** Design: lab experiment, random assignment, one session. Strain measure: none
(no stress, workload, fatigue or well-being outcome in the parts read). Use volume: AI output held
constant by design; how often teams followed it is not reported in the parts read. Supervision or mode:
team organization is manipulated; checking AI recommendations is part of the task for both arms.
Setting and sample: simulated manufacturing; 87 two-person teams (174 people implied; mean age 25 in
both arms per Table 1, 'Sample description'); participant pool not named in the parts read.

## What the paper uses it for

- **c8 (coordination levers untested against strain).** Method precedent: it shows that a
  coordination arrangement among people (who decides) can be randomized while the AI is held constant.
  It does not measure strain, so it does not fill D3a.
- **c9 (managers lack evidence-based levers).** Support: the tested lever has a performance outcome
  only.

## Loci

Matched against krzywdzinski2026how_reading_order.txt; journal page = PDF page + 3604.

- p. 3610: "The subjects were recruited individually and randomly assigned to a hierarchical or a selfmanaged team, in order to exclude that familiarity between team members influences the outcomes."
- p. 3610: "The output of the assistance system was programmed to ensure that all subjects received the same output in all situations."
- p. 3611: "a total of 87 experiment runs remained for the analysis: 49 self-managed teams and 38 hierarchical teams."
- p. 3615: "The impact of team organization on performance is fully mediated by communication."
- p. 3615: "workers must be able to assess the reliability of AI recommendations."

## Caution

- **Year split.** Online 2 December 2025; issue 41(4), print April 2026 (Crossref). DECISIONS keyed it
  2025 (the online year), against README rule 4 (volume year). The lead has since renamed the key to
  krzywdzinski2026how (the pdf folder too); `year` and `apa` give the issue year and `registered_year:
  2025` the online year (OpenAlex and the online date).
- **Reliability claim.** The text calls Cohen's kappa of 0.21 "substantial" inter-coder reliability
  for CommB (p. 3611); 0.21 is low by usual benchmarks. It does not touch the card's use.
- Production setting, not knowledge work; AI is a recommender, not generative AI.
- The DECISIONS line "sample size not found" is resolved: 87 teams.

## Verification

- 2026-12-18, verifier V4 (subagent; ran on Opus 5.5, not Fable). Verdict: **corrected**.
- Checked: 5 of 5 quotations verbatim, each on the stated journal page (PDF page + 3604 confirmed from
  the printed folios: pp. 3610, 3610, 3611, 3615, 3615); 12 numbers and facts (87 runs, 49/38, six
  breakdowns, four correct and two wrong recommendations, stated probabilities 70% or 65% for correct and 60% for incorrect recommendations, kappa
  0.21 called "substantial" on p. 3611, mean age 25 in both arms, Industrial Transformation Lab, machine
  2 leader); 10 bibliographic fields against Crossref (four authors, issue year 2026 and online
  2025-12-02, title, venue, 41(4), 3605–3620, DOI) and the PDF header.
- Changed: (1) `object_read` and the Loci line named files `krzywdzinski2026how.pdf` and
  `..._reading_order.txt`, which do not exist; the folder was renamed but the files inside are still
  `krzywdzinski2026how.*` (hash matches the recorded sha256). (2) The sample table is Table 1 ("Sample
  description"), not Table 2 (Table 2 is the results table). (3) Caution updated: the key has been
  renamed, so the "lead should rule" note is settled.
