# AI Desk-Screening Locks Authors and Reviewers Out, and Open Rebuttal Only Brings Everyone Back Under One Editorial Rule

*2026-12-18 · study: `org_frontier/studies/academic_peer_review_ai_screening_n4/`*

Journals are starting to use AI tools to screen submissions at the desk, before or instead of human review. We modeled a four-part review pipeline: an Author (`A`), a Peer Reviewer (`R`), a Journal Editor (`E`), and an AI Desk-Screen (`S`). We used exact Integrated Information Theory (IIT 4.0) to ask which parts form the system's irreducible core. We swept the weight of AI desk-screening (`s_ai`) against the strength of open rebuttal and dialogic review (`r_open`), under three editorial rules: `AND` (strict unanimous), `MAJ` (majority), and `XOR` (novelty-seeking). We also swept review noise. That is 135 exact cells and 23,760 `sia` evaluations.

## What we found

- **Full AI desk-screening shuts the author and reviewer out.** When `s_ai = 1` and there is no open rebuttal, the editor and the AI screen `{E, S}` form the core on **100%** of states under all three rules. The author and the reviewer are in the core **0%** of the time.
- **The author drops out halfway.** With no open rebuttal, author inclusion is 100% at `s_ai = 0` and `0.25`, and falls to **0%** from `s_ai = 0.5` onward, in every rule.
- **Open rebuttal restores the full pipeline only under the novelty-seeking rule.** Under full AI screening, full open rebuttal makes all four `{A, R, E, S}` the core on **50%** of states under `XOR`. Under `AND` and `MAJ` it never does (0%). Under `AND`, open rebuttal sometimes brings back the human-only triad `{A, R, E}` (6.25%). Under `MAJ`, the pipeline breaks into pairs such as `{R, E}`.
- **Partial openness helps the author most under `XOR`.** With full AI screening, raising open rebuttal to 0.5 or 0.75 brings author inclusion up to 81.25% and 87.5% under `XOR`, compared with at most 37.5% under `AND` and `MAJ`.
- **The novelty-seeking rule integrates the pipeline most; majority integrates least.** Averaged over the grid, whole-pipeline integration is `XOR` (0.2135 bits) > `AND` (0.0711) > `MAJ` (0.0083).

## Why it matters

Routing editorial decisions through an automated screen does not just speed up triage. In this model it cuts the author and the reviewer out of the causal core of review. Giving authors a real rebuttal channel helps, but whether it rebuilds one integrated pipeline depends on how the editor combines the inputs. Only the rule that responds to disagreement among the inputs brings all four parties back together.

All hypotheses were pre-registered before the runs. All three controls passed. We also logged seven PyPhi 4.0 issues found during the runs, including an 18x–20x slowdown when the connectivity matrix is left unspecified and system cause-state ties that make the specified state depend on node labelling.
