---
key: marupudi2026hidden
apa: "Marupudi, V., Zheng, Z., Zahedi, Z., Akash, K., & Mehrotra, S. (2026). Hidden cost of re-engagement: Workload in dynamic multi-operator supervision of autonomous systems. *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*, *70*(1), 1866–1871. https://doi.org/10.1177/10711813261475191"
authors: "Marupudi, Vijay; Zheng, Zhaobo; Zahedi, Zahra; Akash, Kumar; Mehrotra, Shashank"
year: 2026
title: "Hidden Cost of Re-Engagement: Workload in Dynamic Multi-Operator Supervision of Autonomous Systems"
venue: "Proceedings of the Human Factors and Ergonomics Society Annual Meeting"
volume: "70"
issue: "1"
pages: "1866–1871"
doi: "10.1177/10711813261475191"
url: ""
type: proceedings
facets: [F3, F4, F9]
claims: [c4, c10]
role: contrast
load: exists
read_depth: abstract
object_read: "version: abstract as deposited with Crossref (online 2026-08-03, print September 2026) and the 17-item reference list; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/marupudi2026hidden/crossref.json (fetched 2026-12-18 09:55 by the run's fetch tool); date read: 2026-12-18. Full text not read: SAGE, closed (OpenAlex oa_status closed)."
verified: verified
verified_against: "Crossref record crossref.json (abstract; 17 references); OpenAlex record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract card. Only the Crossref abstract and reference list were read.

Marupudi and colleagues note that supervision of autonomous systems is moving from one operator per
agent to fleets, where operators alternate between monitoring, waiting and brief intervention. In a
2 × 2 × 2 between-subjects online experiment, participants who had passed a proficiency threshold were
assigned to single-operator/single-agent supervision or to three-operator/six-agent supervision with a
shared FIFO task queue; workload schedules varied by intervention intensity and by how evenly tasks
were distributed. Tasks were landing, flying, supervisory flying and monitoring. Measures were
baseline-normalized accuracy, task duration and NASA-TLX subscales, analysed with linear mixed-effects
models. Multi-operator supervision did not lower normalized accuracy, but operators reported lower
perceived performance and greater effort. The authors conclude that distributed supervision "can
maintain short-term performance while imposing hidden workload costs" (all from the abstract).

**Strain-study record (from the abstract).** Design: online between-subjects experiment, 2 × 2 × 2.
Strain measure: NASA-TLX subscales (workload, not strain). Use volume: workload intensity manipulated.
Supervision: manipulated (single vs. shared multi-operator supervision). Setting and sample: simulated
supervision of autonomous agents doing landing and flying tasks; sample size not in the abstract.

## What the paper uses it for

- **c4 (human factors knew supervising automation is costly).** Support from current human factors:
  supervising autonomous agents carries a workload cost that performance measures miss.
- **c10 (coordinated work is triadic).** Contrast. When three operators shared supervision of six agents
  through a common queue, effort rose and perceived performance fell, with accuracy unchanged. Sharing
  the supervision of automation among people did not relieve load here. It counts against any
  assumption that putting people together around a shared AI lowers strain (the ledger's direction
  warning, E2). It is not generative AI and not knowledge work, and the multi-operator arm also
  doubled the agents per operator (six agents for three operators vs. one for one), so team sharing is
  confounded with fleet size.

## Loci

None (abstract card).

## Caution

- **Confound, from the abstract's own description.** Single-operator/single-agent against
  three-operator/six-agent: agents per operator rise from 1 to 2 along with sharing. The re-engagement
  cost in the title may come from either.
- **Unread body.** Sample size, which TLX subscales differed and effect sizes are unknown
  (BROWSER_LIST: SAGE).
- **Same lab as `mukhopadhyay2026exploring`.** Akash and Mehrotra are co-authors of both.

## Verification

- 2026-12-18, verifier V3 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified**.
- Checked: no Loci (abstract card); every claim and the one quoted phrase against the Crossref abstract
  (2 × 2 × 2 online between-subjects; single-operator/single-agent vs three-operator/six-agent with a
  shared FIFO queue; NASA-TLX subscales; accuracy not degraded, lower perceived performance, greater
  effort); 9 bibliographic fields (5 authors, vol 70, issue 1, pp. 1866–1871, DOI, online 2026-08-03,
  print 2026-09); reference count 17. Akash and Mehrotra are co-authors of `mukhopadhyay2026exploring`
  (Crossref).
- Changed: nothing. The agents-per-operator confound is correctly drawn from the abstract's own design.
