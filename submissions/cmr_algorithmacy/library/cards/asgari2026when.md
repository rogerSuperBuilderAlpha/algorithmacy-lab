---
key: asgari2026when
apa: "Asgari, N., Nayak, D., & Jacobs, C. (2026). *When Copilot joins the crew: AI adoption and team performance* [Preprint]. SSRN. https://doi.org/10.2139/ssrn.7679979"
authors: "Asgari, Navid; Nayak, Deepak; Jacobs, Charlotte"
year: 2026
title: "When Copilot Joins the Crew: AI Adoption and Team Performance"
venue: "SSRN"
volume: ""
issue: ""
pages: ""
doi: "10.2139/ssrn.7679979"
url: ""
type: preprint
facets: [F4, F6, G]
claims: [c10, c12]
role: contrast
load: load-bearing
read_depth: abstract
object_read: "version: SSRN preprint abstract as deposited with Crossref (posted-content, subtype preprint, issued 2026; no reference list deposited); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/asgari2026when/crossref.json (sha256 prefix bdf70d273c7c412c; fetched --records-only, SSRN skipped), 2026-12-18; date read: 2026-12-18. Full text not read: SSRN serves a bot challenge (per D6, not retried); Consensus blocked; no arXiv or author copy found."
verified: verified
verified_against: "Crossref record crossref.json (abstract; sha256 prefix bdf70d273c7c412c, rehashed); 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract card. Only the Crossref-deposited abstract was read.

Asgari, Nayak and Jacobs argue that individual AI adoption can disrupt team coordination by changing
members' customary activities, on which colleagues rely to anticipate each other's contributions.
They test this in collaborative software development after GitHub Copilot's introduction: a
classifier detects AI-assisted code, dates each member's adoption and each team's first exposure to
an adopting member, and the generalized synthetic control method builds counterfactual output. In a
monthly panel of 556 teams, exposure reduces output by about 3.6 merged pull requests per month, or
11 percent of pre-exposure output; the loss widens over the following year and holds in a broader
sample of 6,801 teams. Losses are larger in larger, more interdependent and time-zone-dispersed teams
and smaller in teams with denser review networks. Exposure raises activity-mix divergence, which
mediates part of the loss (abstract).

**The lead's questions (gap D).**
- *Uses Okhuysen & Bechky's integrating conditions?* **Not confirmed.** The mechanism (colleagues can
  no longer anticipate each other's contributions) is predictability in all but name, but the
  abstract does not use the term or cite anyone. Crossref holds no reference list, so D6's "cites
  O&B" (from the Consensus citation graph) is still unchecked against a reference list.
- *Measures or diagnoses worker strain?* **No.** Outcome is team output (merged pull requests).
- *Derives levers?* **Not in the abstract**; the moderators (denser review networks soften the loss;
  interdependence and dispersion deepen it) point toward levers, and the closing line says AI's value
  "depends partly on how teams accommodate changes in members' contributions".

Study fields: design = observational panel with generalized synthetic control and mediation; outcome =
team output, not strain; use = individual adoption inferred by a code classifier; setting and sample =
556 software teams (6,801 in a broader sample).

## What the paper uses it for

- **c10 (coordinated work is triadic).** Support at abstract level, and the strongest causal-design
  evidence in this batch: one member's AI use changes what teammates can anticipate and costs the
  team output. AI use is a team-level coordination event, not only a worker–tool relation.
- **c12 (the gap).** Contrast. It is empirical evidence that AI adoption erodes predictability among
  coworkers, with output as the outcome. It counts against any claim that no study links AI adoption
  to loss of predictability in teams. It does not count against the D6 restatement: no strain, no
  condition-based diagnosis in the abstract, and the O&B link is unverified.

## Loci

None (abstract card).

## Caution

- **Preprint tier.** SSRN, not peer reviewed. Cite as working paper.
- **The phrase quoted in What it argues** ("depends partly on how teams accommodate changes in
  members' contributions") is from the Crossref abstract, final sentence.
- **O&B citation unverified.** Needs the PDF's reference list. BROWSER_LIST: Asgari, Nayak & Jacobs
  2026, SSRN 7679979 (bot challenge).
- Software teams only; output counts pull requests, not quality.

## Verification

- 2026-12-18, verifier V8 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **verified**.
- Checked: no Loci (abstract card); the one quoted phrase ("depends partly on how teams accommodate
  changes in members' contributions") is verbatim in the Crossref abstract's last sentence; numbers
  (556 teams, ~3.6 merged pull requests per month, 11 percent, 6,801 teams) against the abstract;
  moderators and mediation as stated; Crossref deposits no references (reference-count 0), so the
  O&B citation stays unverified as the card says. Bibliographic fields (3 authors, title, posted
  2026, preprint, DOI). SSRN not fetched. No change.
