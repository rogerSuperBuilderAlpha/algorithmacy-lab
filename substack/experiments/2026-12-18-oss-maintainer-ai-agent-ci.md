# An AI pull-request flood pushes human contributors out of open-source review — and requiring human review does not put the whole project back together

*Algorithmacy lab, experiment notes — December 18, 2026*

Open-source projects now get large numbers of AI-generated pull requests, and maintainers lean on CI test gates to screen them. We asked a structural question: when AI submissions flood the pipeline, does the project stay one coordinated system of maintainer, human contributor, AI agent and CI gate, or does it split into automated loops that leave the human contributor out? And does requiring direct maintainer–contributor review fix it?

We modeled four binary nodes — Maintainer (`M`), Human Contributor (`C`), AI Coding Agent (`G`) and CI / Test Gate (`I`) — and swept AI automation volume (`alpha`, the share of CI input coming from AI submissions) against direct `M <-> C` spec/review coupling (`rho`), each from `0` to `1` in steps of `0.25`, under three merge rules: `AND` (strict gate), `MAJ` (quorum) and `XOR` (novelty/conflict-sensitive). A separate sweep raised flaky-CI noise `eps` from `0.01` to `0.50`. That is 75 main-grid cells plus 45 noise cells, 11,040 exact IIT 4.0 `sia` evaluations in total, with all three controls passing.

## What we found

- **A full AI flood with no direct human review pushes the contributor out.** At `alpha = 1, rho = 0`, the human contributor is in the winning complex on **0.0%** of states under all three rules, and the automated pairs `{G, I}` and `{M, I}` win **100%** (`AND`), **75%** (`XOR`) and **100%** (`MAJ`) of states with positive integration (H1 supported).
- **The split starts early but does not grow steadily.** Without direct review, maintainer and contributor stop appearing together by `alpha = 0.25` in every rule, but that joint presence comes back partly at `alpha = 0.75` under `AND` and `MAJ`. Under `XOR`, contributor inclusion even rises from 50% to 100% at low AI volume before dropping to 0% at full flood (H2 refuted).
- **Requiring `M <-> C` review does not restore the four-part project.** At full AI volume and full review coupling, all four nodes win together on **0%** of states under `AND`, **25%** under `XOR`, and **0%** under `MAJ`. `AND` and `MAJ` instead split into a human pair `{M, C}` (6.25% and 37.5%) alongside automated pairs. `XOR` brings the contributor back (0% to 75% inclusion), mostly inside `{M, C, I}` (H3 refuted).
- **Only the parity rule ever integrates all four nodes.** The full `{M, C, G, I}` system is the unique winner only under `XOR`, in four high-volume, high-review settings, and never under `AND` or `MAJ`. In the middle of the grid, mean four-node integration is `0.034801` bits for `XOR`, `0.012684` for `AND`, and `0.000000` for `MAJ` (H4 supported).
- **Flaky CI weakens integration where it exists.** Under `AND` and `XOR`, four-node integration falls steadily as noise rises and reaches zero at `eps = 0.50`; `MAJ` is already at zero at every noise level, so the strict prediction fails (H5 refuted).

## PyPhi notes

Running these experiments surfaced six reproducible issues in pinned PyPhi 4.0, logged with file and line references in `results/pyphi_audit.json`. The most consequential: leaving out the connectivity matrix makes PyPhi assume every node is connected (`pyphi/network.py:93-105`), which ran **24x–35x** slower with the AI agent switched off and returned nonzero `Phi` (up to `0.355` bits) for a disconnected system. Negative `sia.phi` appeared on **24.82%** of calls and broke relabeling invariance on 68 of 73 negative pairs. At a ghost AI volume of `1e-6`, `PRECISION = 6` marked 6 `XOR` and 4 `MAJ` states as irreducible when `PRECISION = 13` did not.

## A caution

This is a minimal four-node binary model, not data from a real repository. Three of five substantive predictions were refuted, which is what pre-registration is for: AI floods do exclude contributors, but mandatory human review splits the project into human and automated pairs more often than it reunites it.

*Method details, code and every number:* [`org_frontier/studies/oss_maintainer_ai_agent_ci_n4/`](../../org_frontier/studies/oss_maintainer_ai_agent_ci_n4/).  
The calculation uses exact IIT 4.0 PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`); one unused helper library (`graphillion`) is replaced by a stub, disclosed in the study.
