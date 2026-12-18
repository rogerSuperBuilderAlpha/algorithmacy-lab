---
key: kao2026attention
apa: "Kao, J. (2026). *Attention-constrained oversight for agentic AI: Risk, reversibility, authority, and human attention* [Preprint]. SSRN. https://doi.org/10.2139/ssrn.7515238"
authors: "Kao, Johnny"
year: 2026
title: "Attention-Constrained Oversight for Agentic AI: Risk, Reversibility, Authority, and Human Attention"
venue: "SSRN"
volume: ""
issue: ""
pages: ""
doi: "10.2139/ssrn.7515238"
url: ""
type: preprint
facets: [F3, F9, F10, F11]
claims: [c4, c7, c9]
role: contrast
load: exists
read_depth: abstract
object_read: "version: SSRN preprint abstract as deposited with Crossref (posted-content, subtype preprint, issued 2026, licence CC BY 4.0; no reference list deposited); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/kao2026attention/crossref.json (sha256 prefix b97f334e2091cfad; fetched --records-only, SSRN skipped), 2026-12-18; date read: 2026-12-18. Full text not read: SSRN bot wall; Consensus blocked; no arXiv or other copy found by web search or arXiv title search."
verified: verified
verified_against: "Crossref record crossref.json (abstract; sha256 prefix b97f334e2091cfad, rehashed); 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract card. Only the Crossref-deposited abstract was read.

Kao argues that once AI systems execute actions rather than recommend them, human oversight cannot be
a binary choice between autonomy and a human in the loop. He proposes designing agent autonomy around
four variables: risk, reversibility and authority (the consequence profile of an action) and human
attention (the scarce oversight resource available to review it). Drawing on levels of automation,
appropriate reliance, automation bias, meaningful human oversight and recent empirical studies of
software agents, he argues that frequent approval requests can reduce meaningful control when they
consume attention faster than humans can exercise judgment. The framework adds an action-level
oversight demand, an explicit human-attention budget, an extension for cumulative exposure, two
design principles (exception-based oversight; approval quality over approval count), four modes of
oversight (boundary setting, monitoring, escalation, audit), task-level delegation contracts and
adaptive safeguards when review conditions degrade. The contribution, by his account, is integrative:
oversight as allocating human judgment where its marginal value is highest (abstract).

**The lead's questions (gap D).**
- *Uses Okhuysen & Bechky's integrating conditions?* **No sign of it.** The abstract names human
  factors and oversight literatures only; Crossref holds no reference list, so absence of an O&B
  citation is unchecked. "Authority" and "delegation contracts" sit near accountability, but as
  properties of an action and a human–agent contract, not as a condition among coworkers.
- *Measures or diagnoses worker strain?* **No.** Attention is treated as a capacity budget that limits
  oversight quality; the abstract names no fatigue, burnout or other strain outcome.
- *Derives levers?* **Yes, design levers for oversight** (exception-based review, attention budgets,
  oversight modes, delegation contracts), derived from human factors and oversight research and aimed
  at control quality, not worker strain. Untested by the abstract's account (a framework paper).

## What the paper uses it for

- **c4 (human factors knew supervising automation is costly).** Support: the same automation-bias and
  levels-of-automation literature is carried to agentic AI, with attention as the binding cost.
- **c7 (organizations install supervision).** Contrast and partial support: Kao treats routine
  synchronous approval as a design choice that can be removed ("routine, bounded actions proceed
  without synchronous review", abstract), so the posture is adjustable, which fits c7; but his remedy
  is to redesign the human–agent oversight loop, not to replace supervision with coordination among
  people.
- **c9 (managers lack evidence-based levers).** Weak support: a recent lever set for oversight load
  that is proposed, not tested.

**Bearing on gaps.** Gap B (transfer of human factors remedies): this is a near neighbour, an
attention-budget remedy for overseeing AI agents above the single-approval level, but its outcome is
control quality, not strain. Gap D: no bearing beyond showing that oversight-design levers exist from
another theory.

## Loci

None (abstract card).

## Caution

- **Preprint tier, single author**, framework only. Cite as working paper.
- **Key.** The fetch tool derives `kao2026attentionconstrained` from the hyphenated first title word; I
  kept `kao2026attention` because the record folder and FETCH_LOG row use it. No collision either way.
- BROWSER_LIST: Kao 2026, SSRN 7515238 (CC BY, but SSRN bot wall).
- Agentic AI that executes actions, mostly in software; transfer to knowledge workers checking
  generative output is the author's framing of agents, not tested.

## Verification

- 2026-12-18, verifier V8 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified**.
- Checked: no Loci (abstract card); the one quoted phrase ("routine, bounded actions proceed without
  synchronous review") is verbatim in the Crossref abstract; the four variables, two design
  principles, four oversight modes, delegation contracts and adaptive safeguards against the
  abstract; reference-count 0; CC BY 4.0 licence. Bibliographic fields (single author, title,
  posted 2026, preprint, DOI). SSRN not fetched. No change.
