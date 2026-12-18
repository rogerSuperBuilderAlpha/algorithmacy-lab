# IIT 3.0 versus IIT 4.0 across the 4,096 three-node wiring forms — pre-registered hypotheses

Locked 17 Dec 2026 before any run script for this study exists. Addresses `org_frontier/studies/iit3_vs_iit4_verdict/BACKLOG.md` items #1 and #2 (extending O05 from the 256-form strict-mediation slice to the full 4,096-wiring family with back-channels, and comparing major complexes in addition to whole-system Φ).

## Instrument

- **Corpus:** All 4,096 deterministic three-node Boolean wiring forms `W' = f(S, C)`, `S' = h(W, C)`, `C' = g(W, S)`, where each node implements one of the 16 two-input Boolean functions (`16^3 = 4,096`), enumerated identically to `org_frontier/studies/three_node_orbits/run.py`. Under the 48-element symmetry group `S_3 × Z_2^3` (6 node relabelings × 8 bit flips), these 4,096 forms partition into 112 orbits. The 256-form strict-mediation family (and its 40 all-links-live forms) is a subset of this 4,096-form corpus.
- **IIT 4.0 side:** Repo's pinned PyPhi (`feature/iit-4.0`, commit `b78d0e342`; stub `graphillion` disclosed) in `/workspace/obgs-venv/bin/python`.
  - Whole-system Φ at reachable state `s`: `pyphi.new_big_phi.sia(Subsystem(net, s, (0, 1, 2))).phi`. Whole-system 4.0-triadic iff `max_{s in R} Φ_4(s) > 1e-9`.
  - Major complex at reachable state `s`: evaluate `sia(Subsystem(net, s, M)).phi` over all 7 nonempty subsets `M ⊆ {0, 1, 2}` (reachable subsystems; avoiding `maximal_complex`'s tie-hiding and empty-case type mismatch). Let `M_4*(s)` be the set of subsets achieving `max_M Φ_4(s, M) > 1e-9` (within `1e-9`). The whole system `(0, 1, 2)` is a **strict major complex** at `s` iff `M_4*(s) = {(0, 1, 2)}`, and a **weak (tied-or-strict) major complex** at `s` iff `(0, 1, 2) ∈ M_4*(s)`. A form has a whole-system major complex if that holds in at least one reachable state.
- **IIT 3.0 side:** PyPhi 1.2.0 (`pyphi==1.2.0`, Python 3.9, default EMD configuration, `PARALLEL_* = False`) in `/workspace/iit3-venv/bin/python`.
  - Whole-system Φ at reachable state `s`: `pyphi.compute.phi(Subsystem(net, s, (0, 1, 2)))`. Whole-system 3.0-triadic iff `max_{s in R} Φ_3(s) > 1e-9`.
  - Major complex at reachable state `s`: evaluate `pyphi.compute.complexes(net, s)` (and cross-check against `pyphi.compute.major_complex(net, s)`). Let `M_3*(s)` be the set of subsets achieving `max_M Φ_3(s, M) > 1e-9` (within `1e-9`). Same strict and weak whole-system major-complex definitions.
- **Symmetry and full coverage:** Evaluate all 112 orbit representatives in both IIT 3.0 and IIT 4.0, verify orbit invariance directly (0 disagreements across all 4,096 forms in IIT 4.0, and direct evaluation of all 4,096 forms in IIT 3.0 if runtime permits or full multi-member orbit audit + all 256 strict-mediation forms).

## Controls

- **C1 (IIT 4.0 baseline match):** Whole-system 4.0 triadic count on the 4,096 family equals **2,288 / 4,096** (61 / 112 orbits), and on the 256 strict-mediation slice equals **24 / 256**, matching `three_node_orbits` and `population.csv`.
- **C2 (IIT 3.0 baseline match):** Whole-system 3.0 triadic count on the 256 strict-mediation slice equals **40 / 256**, matching `org_frontier/studies/iit3_vs_iit4_verdict/results/iit3_phi.csv` on all 256 forms within `1e-6`.
- **C3 (Orbit invariance):** Within every one of the 112 orbits, whole-system `max Φ`, whole-system verdict, and whole-system major-complex verdicts (strict and weak) are constant across orbit members in both IIT 3.0 and IIT 4.0 (0 orbit disagreements).

## Hypotheses

- **H1 (Whole-system agreement ≥ 90%):** Across all 4,096 forms, IIT 3.0 and IIT 4.0 agree on the whole-system triadic/dyadic verdict on at least 90% of forms (`≥ 3,687 / 4,096`).
- **H2 (One-sidedness — 4.0 is strictly stricter):** Every whole-system verdict disagreement across all 4,096 forms is 3.0-triadic / 4.0-dyadic (0 forms are 4.0-triadic and 3.0-dyadic). Refuted by any form with `max Φ_4 > 1e-9` and `max Φ_3 ≤ 1e-9`.
- **H3 (Strong connectivity characterizes IIT 3.0):** IIT 3.0 calls a form whole-system triadic if and only if its reads graph is strongly connected (2,576 / 4,096 forms, 68 / 112 orbits), so the 3.0-only disagreements are exactly the 288 strongly connected 4.0-dyadic forms from `three_node_orbits`. Refuted by any strongly connected form with `max Φ_3 ≤ 1e-9` or any non-strongly-connected form with `max Φ_3 > 1e-9`.
- **H4 (Magnitude rank correlation among both-triadic forms):** Among all forms called whole-system triadic by both versions, Spearman `ρ` between `max Φ_3` and `max Φ_4` is `≥ 0.5`.
- **H5 (Major-complex comparison on the 40 all-links-live strict-mediation forms):** On the 40 all-links-live strict-mediation forms, IIT 3.0 and IIT 4.0 agree on whether the whole 3-node system is a weak major complex on at least 24 / 40 forms, and every disagreement is 3.0-yes / 4.0-no (0 forms 4.0-yes / 3.0-no).
- **H6 (Major-complex agreement across all 4,096 forms):** Across all 4,096 forms, requiring the whole 3-node system to be a strict major complex reduces the triadic count relative to whole-system `Φ > 0` on both versions, and the two versions agree on the strict whole-system major-complex verdict on at least 85% of all 4,096 forms (`≥ 3,482 / 4,096`).

## Verdict rule

- `VERSION_ROBUST` if H1 holds with 0 whole-system disagreements across all 4,096 forms.
- `VERSION_ROBUST_MOSTLY` if H1 holds with some whole-system disagreements (all characterized by orbit and reads-graph structure in `FINDINGS.md`).
- `VERSION_DEPENDENT` if H1 fails.
