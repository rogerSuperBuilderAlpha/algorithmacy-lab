---
key: leon2026governing
apa: "Leon, M. (2026). Governing generative AI in organizations: A design theory and quasi-experimental field study of sociotechnical guardrails. *The Journal of Supercomputing*, *82*(12), Article 641. https://doi.org/10.1007/s11227-026-08760-7"
authors: "Leon, Maikel"
year: 2026
title: "Governing generative AI in organizations: a design theory and quasi-experimental field study of sociotechnical guardrails"
venue: "The Journal of Supercomputing"
volume: "82"
issue: "12"
pages: "641"
doi: "10.1007/s11227-026-08760-7"
url: "https://link.springer.com/content/pdf/10.1007/s11227-026-08760-7.pdf"
type: article
facets: [F6, F7, F10]
claims: [c7, c8, c9]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: publisher PDF, version of record, open access ('© The Author(s) 2026'; received 18 June 2026, accepted 28 July 2026; 41 pp., article 641); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/leon2026governing/leon2026governing.pdf (sha256 90f46c4d88a95a4115720921fece02d5c9d580b2d60335055e9617bb8a2bda12) and text layer leon2026governing.txt (sha256 9de48beb33521f814b7a4d8ff7be7f75c28b9d5ee4b9c792037dea7dfde0eea1), fetched by S4 from link.springer.com (FETCH_LOG.tsv); date read: 2026-12-18; read: abstract, sections 1, 2.4, 5.4, 7 (design, manipulation check, measures), 8 (results, trade-offs, workarounds), 9.2–9.3, Appendix B (full survey instrument); the theory sections 3–4 and 6 skimmed by search only"
verified: corrected
verified_against: "Springer PDF (sha256 90f46c4d…8a2bda12, rehashed), per-page text extracted with pdftotext; leon2026governing.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Full text held; read in the parts listed in `object_read`, with the whole survey instrument
(Appendix B). Page numbers are "Page n of 41" in the article PDF.

Leon (University of Miami Business School) treats AI guardrails as sociotechnical governance
mechanisms with policy, technical and workflow layers. He builds on Grisold, Berente and Seidel's
(2025) norm-based coordination theory and says he makes "no claim of novelty" for its
encode–monitor–intervene chain (p. 6). His artifact, deployed with a generative-AI copilot for
management consultants at a Fortune 500 professional services firm, adds prompt constraints, an output
filter that reviews every output, and workflow rules: **approval gates** that require supervisor review
before a consultant acts on a high-risk output, and **escalation paths** to fairness, security and
legal specialists (p. 15).

He tests it in a stepped-wedge quasi-experiment: 20 teams, 28 weeks, 10,200 interactions; every team
starts in control and moves to the guardrail condition at a randomly assigned wave (pp. 19–20).
Two-way fixed-effects difference-in-differences (Table 9, p. 26): interaction entropy fell from 1.20 to
0.78; the fairness gap from 0.18 to 0.05; hallucinations per task from 0.40 to 0.20; audit
completeness rose from 53% to 96%; respondents reporting clear accountability rose from 34% to 79%.
Costs: task time rose 12% (30.0 to 33.6 min, p < 0.05, d = 0.38), "driven primarily by the time spent
reviewing flagged outputs and completing approval workflows", and did not dissipate by week 28;
satisfaction fell 0.2 points on a five-point scale (p < 0.10, d = 0.19) in the first month and
recovered (p. 27). In 7 of 20 teams at least one consultant worked around blocked tasks on a personal
device or unmonitored channel (p. 28). Open-text complaints: blocked legitimate queries, confusion over
escalation paths, approval workflow built "for compliance rather than productivity" (p. 27).

**Strain-study record (near item for D3a).** Design: stepped-wedge quasi-experiment with random
assignment of rollout wave; four survey waves. Strain measure: **none**. The survey (Appendix B,
p. 37) holds three scales only: user satisfaction (5 items), accountability understanding (3 items),
perceived guardrail fairness (3 items). Use volume: interactions logged; not an analysed predictor.
Supervision or checking: partly logged — the approval gate fired on 7.2% of outputs and produced
supervisor review records (p. 21); review time is named as the driver of the task-time cost. Setting
and sample: management consultants in 20 teams at one Fortune 500 professional services firm; 400
unique users in each period, 41% senior consultants (sample table, p. 21; corrected by verifier V2,
the card had said the number was not found).

## What the paper uses it for

- **c8 (coordination theory supplies levers no one has tested against strain).** Support, and a
  boundary. Leon derives workflow rules (approval gates, escalation paths) from norm-based coordination
  theory and tests them in the field, so coordination-derived levers for generative AI have been
  tested. The outcomes are predictability, fairness, safety and auditability, not strain. The full
  instrument confirms no strain scale, which settles the uncertainty DECISIONS noted ("A strain scale
  reported outside those passages would change the tables"). D3a stays open on this work.
- **c7 (organizations install supervision).** Support. The design adds a supervisor-review layer and
  more review of flagged outputs, and the measured cost is time spent reviewing. It is a firm
  installing supervision by design, with its costs measured in minutes and satisfaction, not strain.
- **c9 (managers lack evidence-based levers).** Partial contrast: this is an intervention study of an
  organizational lever for generative-AI work. Its levers aim at governance outcomes, so it does not
  supply evidence on strain levers.
- **Counts against (direction warning for D).** Assigning rules and review steps raised task time
  persistently, dipped satisfaction and provoked workarounds in a third of teams. A thesis that
  coordination mechanisms relieve strain must meet this: in this field test, added coordination rules
  were felt as friction.

## Loci

All matched against `leon2026governing.txt` (text layer of the Springer PDF, sha256 above).

- "The mechanism chain at the heart of the present theory (norm encoding, output monitoring, and escalation) is a direct descendant of that encode–monitor–intervene logic, and we make no claim of novelty for it." (p. 6, §2.4)
- "Approval gates require supervisor review before consultants may act on any output classified as high risk by the output filter or bias monitor." (p. 15, §5.4)
- "We evaluate the guardrail artifact through a stepped-wedge quasi-experimental design in which all 20 teams begin in the control condition and transition to the guardrail condition at staggered, randomly assigned time points [52]." (p. 19, §7.1; the text layer hyphenates "con- dition" at a line break)
- "Task completion time increased by 12 percent (from 30.0 to 33.6 min, p < 0.05, d = 0.38), a moderate effect driven primarily by the time spent reviewing flagged outputs and completing approval workflows." (p. 27, §8.2)
- "User satisfaction declined by 0.2 points (on a five-point scale) in the first month of implementation ( p < 0.10, d = 0.19, a small effect) before recovering to near-baseline levels as users adapted." (p. 27, §8.2; spacing as in the text layer)
- "In 7 of 20 teams (35 percent), at least one consultant was observed, through metadata patterns in the interaction logs and through responses to the S3 and S4 open-text survey items, switching to a personal device or an unmonitored communication channel to complete tasks that the guardrail system had blocked." (p. 28)
- "Survey data were collected at S1 through S4 using validated multi-item scales adapted from prior IS research." (p. 22, §7.4)

## Caution

- **Author name.** Crossref and the PDF print "Maikel Leon" without an accent; DECISIONS and the gap
  reports wrote "León". The card follows the PDF.
- **Venue.** A computing journal (*The Journal of Supercomputing*) for an IS design-science field
  study; peer-reviewed, sole author, received-to-accepted in six weeks (p. 1).
- **Quasi-experiment, not a trial.** Rollout waves were randomized, but teams were not blinded, and
  the author grants that generic change disruption is "difficult to rule out entirely" as the source of
  the time and satisfaction costs (p. 32).
- **Satisfaction significance** is p < 0.10 only; the author calls it small.
- The time cost is for the consultants; the added load on supervisors who review gated outputs is not
  reported in the parts read.
- **Strain words without a strain measure (added by verifier V2).** The full text names cognitive
  costs twice but never measures them. In the literature review: "Prior work shows that coordination
  failures arise from unpredictable system behavior, cognitive overload in oversight tasks, and the
  erosion of human accountability when errors can be attributed to the machine [5, 6]." (p. 4, §2.1).
  In hypothesis H5: "monitoring increases cognitive load" (p. 12, §4.4). A search of the text layer
  finds no occurrence of burnout, stress, exhaustion, fatigue, workload, NASA-TLX or well-being.
  For gap D the first sentence runs the other way from D's diagnosis: overload in oversight is a
  cause of coordination failure, not strain diagnosed as a coordination failure; it is a sentence
  in a literature review, with no strain outcome. It does not change D3a or D4b, but a gap-D
  write-up that cites Leon should meet it.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 7 of 7 quotations, each found on the stated PDF page (6, 15, 19, 27, 27, 28, 22) in a
  per-page extraction; six verbatim in the text layer, one (§7.1) verbatim once a line-break hyphen
  is joined. 24 numbers against the PDF (received 18 June / accepted 28 July 2026; 41 pp.; 20 teams,
  28 weeks, 10,200 interactions; Table 9 p. 26: entropy 1.20 → 0.78, fairness gap 0.18 → 0.05,
  hallucinations 0.40 → 0.20, audit 53 → 96%, accountability clarity 34 → 79%, task time 30.0 →
  33.6; 12%, d 0.38; satisfaction −0.2, p < 0.10, d 0.19; 7 of 20 teams; approval gate on 7.2% of
  outputs, p. 21; 400 users, p. 21). 9 bibliographic fields against Crossref (author, year, title,
  venue, volume 82, issue 12, article 641 from the PDF, DOI, issued 2026-08-16).
- **No strain scale: confirmed.** Appendix B (p. 37) lists all survey items: user satisfaction (SAT1–5),
  accountability understanding (ACC1–3), perceived guardrail fairness (PGF1–3). Nothing else is
  administered. A whole-text search finds no burnout, stress, exhaustion, fatigue, workload, TLX or
  well-being term.
- Changed: (1) the sample size: 400 unique users per period is in the sample table on p. 21; the
  card had said it was not found. (2) Hyphenation note on the §7.1 locus. (3) New Caution bullet on
  the two cognitive-load sentences (pp. 4, 12) and how they bear on gap D.
