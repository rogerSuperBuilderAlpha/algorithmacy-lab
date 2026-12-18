---
key: mukhopadhyay2026exploring
apa: "Mukhopadhyay, A., Salubre, K., Javed, H., Mehrotra, S., & Akash, K. (2026). Exploring the impact of proactive generative AI agent roles in time-sensitive collaborative problem-solving tasks. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–25). ACM. https://doi.org/10.1145/3772318.3791592"
authors: "Mukhopadhyay, Anirban; Salubre, Kevin; Javed, Hifza; Mehrotra, Shashank; Akash, Kumar"
year: 2026
title: "Exploring The Impact of Proactive Generative AI Agent Roles In Time-Sensitive Collaborative Problem-Solving Tasks"
venue: "CHI '26"
volume: ""
issue: ""
pages: "1–25"
doi: "10.1145/3772318.3791592"
url: "https://arxiv.org/abs/2602.17864"
type: proceedings
facets: [F1, F4]
claims: [c3, c5, c10]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: authors' version on arXiv, 2602.17864v1 (19 Feb 2026), 25 pp., marked 'This is the author's version of the work ... The definitive Version of Record was published in Proceedings of the 2026 CHI Conference'; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/mukhopadhyay2026exploring/mukhopadhyay2026exploring.pdf, fetched by the run's fetch tool from arxiv.org/pdf/2602.17864 (FETCH_LOG.tsv); date read: 2026-12-18; sha256: ad7a9b3ad269e4f087ab0642ed56b75b2861b3a7fff912b60288976e03821311. Read through fresh pdftotext extractions (plain and -layout) in the session scratchpad: abstract, introduction, design, methods, results (performance, coordination, workload, qualitative themes), discussion of RQ2, limitations, Appendix F (Table 2). Formative-study detail and reference list skimmed only."
verified: corrected
verified_against: "arXiv 2602.17864v1 PDF (sha256 ad7a9b3a…1311, rehashed), fresh pdftotext plain and -layout; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full in the arXiv author version (formative study and references skimmed).

Mukhopadhyay and colleagues (Virginia Tech; Honda Research Institute USA) compare two proactive
GPT-based agents in co-located, time-pressured group problem solving: a facilitator agent ("Fiona")
that offered summaries and group structures, and a peer agent ("Ava") that proposed ideas and answered
queries (abstract). Twenty-four participants in six groups of four solved digital escape-room puzzles in
three conditions (no AI, peer, facilitator), within subjects, 20 minutes per session, order
counterbalanced by a Latin square (p. 9). Participants were recruited by convenience from Honda
Research Institute USA; they already knew and worked with one another (pp. 9, 17).

Workload (NASA-TLX, items summed per participant per session) differed by condition (F = 5.75,
p = .005). Estimated marginal means: facilitator 30.4, no AI 31.6, peer 47.5. The peer agent produced
higher workload than the facilitator (d = −0.88, p = .011) and than no AI (d = −0.82, p = .013);
facilitator and no AI did not differ (Appendix F, Table 2, p. 23; Section 6.3, pp. 11–12). Puzzle
difficulty had a larger effect (P1 19.7 vs. P2 44.1, P3 45.7). Perceived team coordination did not
differ by condition (p. 11). In the discussion the authors attribute the peer agent's extra workload to
"interaction and monitoring demands": its contributions "had to be read, checked, and often queried
under time pressure" (p. 16). Qualitatively the peer agent sometimes helped with hints and memory, but
disrupted flow, pulled members into private chats ("siloed communication") and fostered over-reliance
(abstract; Figure 1; p. 16).

**Strain-study record.** Design: within-subjects lab study, three conditions, six groups. Strain
measure: NASA-TLX composite (six items, raw scores summed; a validated workload index, not a strain
scale). Use volume: not measured; agent presence is the manipulation. Supervision or checking: not
measured; the checking explanation is the authors' interpretation. Setting and sample: 24 employees of
one research lab (19 male, 5 female; ages 24–51), co-located escape-room puzzles; 75% often used AI in
daily life and work (p. 9).

## What the paper uses it for

- **c3 (checking AI output is labour).** Support, interpretive. The authors explain the peer agent's
  higher workload by the work of reading, checking and querying its contributions. The checking was not
  measured, so the claim rests on the authors' reading plus a TLX difference.
- **c5 (the mode of collaboration is a variable).** Support. Holding the group constant, the AI's role
  (contributing peer vs. facilitator of group process) changed workload by about 17 TLX points, while a
  facilitator left workload at the no-AI level.
- **c10 (coordinated work is triadic).** Support with a limit. The facilitator works on coordination
  among the people; the peer adds an AI contributor whose output each person checks. That is close to
  c10's contrast between supervising AI output and coordinating through AI. The study has no solitary
  arm, so it cannot say whether working through the AI with others beats working alone with it (ledger
  E3 says the same). The use stretches the source if the manuscript says the facilitator lowered
  workload: it equalled no AI.

## Loci

Matched against the arXiv PDF (object_read), page numbers of that PDF. Inner double quotation marks
are written as single quotes.

- p. 1 (abstract): "Results show that the peer agent occasionally enhanced problem-solving by offering timely hints and memory support; however, it also disrupted flow, increased workload, and created over-reliance."
- p. 9: "We conducted a within-subjects user study with six groups of four participants each."
- p. 11: "Post hoc contrasts showed that the peer agent produced significantly higher workload than the facilitator"
- p. 16: "This suggests that any offloading the peer provided was outweighed by the additional interaction and monitoring demands it introduced."
- p. 16: "Because its contributions had to be read, checked, and often queried under time pressure, the peer added to participants’ workload."
- p. 23 (Table 2): "EMMs (Condition): Facilitator = 30.4, NoAI = 31.6, Peer = 47.5"
- p. 17: "First, we recruited participants through a convenience sample pool who already knew and worked closely with one another."

## Caution

- **Version.** arXiv author version; page numbers will differ from the ACM Digital Library version.
  Check quotations against the version of record before use.
- **Small sample, one lab.** Six groups; employees of one of the authors' institutions (Honda Research Institute USA); 19 of 24 male. The TLX analysis
  uses participant-level data (df 60) within six groups.
- **Workload, not strain.** NASA-TLX is task load over a 20-minute session; it is not burnout or
  exhaustion.
- **Ledger figures (E3) confirmed.** TLX 47.5 vs. 30.4 and d ≈ 0.8 match Table 2 (d = −0.88 against the
  facilitator; −0.82 against no AI).

## Verification

- 2026-12-18, verifier V3 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 7 of 7 quotations on the stated pages (the abstract quotation is interrupted only by the
  page-1 footer in the extraction); 18 numbers (24 participants, 6 groups of 4, 20 min, F = 5.75,
  p = .005, EMMs 30.4/31.6/47.5, d = −0.88 p = .011, d = −0.82 p = .013, puzzle EMMs 19.7/44.1/45.7,
  t(60), 19 male / 5 female, ages 24–51, 75%); perceived coordination null (F = 0.22, p = .812) on
  p. 11; 9 bibliographic fields against Crossref.
- Changed: the d and p values for the contrasts are on p. 12 (continuing Section 6.3), not p. 11;
  locator changed to pp. 11–12.
