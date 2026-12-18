# Pre-Registered Hypotheses: Open-Source Maintainer, Contributor, AI Coding Agent & CI Gate Coordination (n = 4)

**Study**: `org_frontier/studies/oss_maintainer_ai_agent_ci_n4`  
**Branch**: `study/dec18-oss-maintainer-ai-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; the unused `graphillion` helper is replaced by a stub on this box, disclosed in study artifacts).

---

## 1. System Definition

We model a 4-node open-source governance system with binary nodes `(M, C, G, I)` indexed `(0, 1, 2, 3)`:

- `M` (node 0): **Maintainer** (`0` = idle / not reviewing, `1` = actively reviewing and merging)
- `C` (node 1): **Human Contributor** (`0` = inactive, `1` = actively submitting / revising a PR)
- `G` (node 2): **AI Coding Agent** (`0` = inactive, `1` = actively generating PRs)
- `I` (node 3): **CI / Test Gate** (`0` = failing / idle, `1` = passing)

Channel noise (flaky CI / process noise) is applied symmetrically by the affine map `clip_eps(p) = eps + (1 - 2 * eps) * p`. The main grid uses `eps = 0.05`; the flaky-CI sweep uses `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`.

### Parameters

- **AI PR flood / automation volume**: `alpha in {0.0, 0.25, 0.5, 0.75, 1.0}`. `alpha` is the share of the CI gate's input that comes from the AI agent's automated submissions (`G -> I`), which then reach the maintainer through `I -> M`. At `alpha = 0` the AI agent is switched off: `G` is an exogenous fair coin and nothing reads it.
- **Human-in-the-loop spec/review coupling**: `rho in {0.0, 0.25, 0.5, 0.75, 1.0}`. `rho` is the weight of direct `M <-> C` review and spec-gating. At `rho = 0` the human contributor only sees CI outcomes; at `rho = 1` maintainer and contributor are coupled directly by specification and review.
- **Merge / review rule** `f_r` on 3 inputs, `r in {AND, XOR, MAJ}`:
  - `AND`: strict gate, `1` iff all three inputs are `1`.
  - `XOR`: novelty / conflict-sensitive parity, `x XOR y XOR z`.
  - `MAJ`: quorum, `1` iff at least two of the three inputs are `1`.

### Transition Equations (State-by-Node TPM, little-endian order)

For each current state `(m, c, g, i) in {0, 1}^4`:

1. **CI / Test Gate `I`**: `P(I' = 1) = clip_eps((1 - alpha) * f_r(c, m, i) + alpha * f_r(g, m, i))`
   *(The gate weighs the human PR against the AI PR by `alpha`, checks it against maintainer policy `m`, and keeps its own previous verdict `i`.)*
2. **Maintainer `M`**: `P(M' = 1) = clip_eps((1 - rho) * i + rho * f_r(i, c, m))`
   *(At `rho = 0` the maintainer merges on the CI verdict alone; at `rho = 1` the maintainer's decision is the review rule applied to the CI verdict, the human contributor, and the maintainer's own prior state.)*
3. **Human Contributor `C`**: `P(C' = 1) = clip_eps((1 - rho) * i + rho * m)`
   *(At `rho = 0` the contributor reacts only to CI; at `rho = 1` the contributor is spec-gated directly by the maintainer.)*
4. **AI Coding Agent `G`**: `P(G' = 1) = 0.5` if `alpha = 0` (switched off, exogenous); otherwise `P(G' = 1) = clip_eps(0.5 * m + 0.5 * i)`
   *(The agent is prompted by the maintainer and iterates on CI feedback.)*

### Design Size

- **Main grid**: `5 (alpha) x 5 (rho) x 3 (rules) = 75` cells at `eps = 0.05`.
- **Flaky-CI sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at `(alpha, rho) in {(0.5, 0.5), (1.0, 0.0), (1.0, 1.0)}` x 3 rules = `45` cells (`9` overlap the main grid).
- Each cell is evaluated across all `16` binary states and all `11` multi-node candidate subsystems (`|S| >= 2`) with exact IIT 4.0 `new_big_phi.sia`, using the inferred connectivity matrix `cm = ExplicitTPM(tpm).infer_cm()`. A subsystem that is not strongly connected under `cm` is assigned `Phi = 0`.
- For each state, the maximal complex is the subset(s) attaining `max(0, Phi)` over the 11 subsets (ties within `1e-12` are kept as ties). Node inclusion counts a node if it belongs to any tied maximal complex of a positive state.
- **Quick mode** (`--quick`, CI): main grid restricted to `alpha, rho in {0.0, 0.5, 1.0}` (27 cells), flaky-CI sweep at `(0.5, 0.5)` only, and reduced audit probes. Hypotheses whose evaluation needs omitted cells are reported as `N` (not evaluated) in quick mode.

---

## 2. Explicit Controls (Pre-Registered)

- **C1 (Zero-AI human baseline, `alpha = 0`)**: Across all 15 `alpha = 0` main-grid cells (5 `rho` x 3 rules), the `G` row and `G` column of `cm` are identically zero, `G` inclusion in maximal complexes is `0.0%`, the full 4-node system `{M, C, G, I}` never wins, and `max(0, Phi_4) = 0`.
- **C2 (Relabeling invariance on untied positive states)**: Under the cyclic relabeling `perm = (1, 2, 3, 0)` for all 3 rules at `(alpha, rho) in {(0.5, 0.5), (1.0, 1.0), (0.25, 0.75)}` (9 networks, 144 state pairs), every state pair in which `Phi_4 > 0` on either side and the original system state has no cause/effect tie satisfies `|Phi_4(orig) - Phi_4(perm)| <= 1e-12`. Positive pairs with a system-state tie, and negative-`Phi` pairs, are recorded separately for the audit.
- **C3 (Flaky-CI collapse at `eps = 0.50`)**: Across all 9 `eps = 0.50` sweep cells, every TPM entry equals `0.5`, `cm` is all zeros, no state has a positive-`Phi` maximal complex, and `max |sia.phi|` over the evaluated subsystems is `0`.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (AI slop flood fractures integration and expels the human contributor)**: At `rho = 0.0` and `alpha = 1.0`, Human Contributor `C` inclusion in maximal complexes is `0.0%` in all 3 rules, AND the automated loops `{G, I}` and `{M, I}` together are the unique maximal complex on at least `50%` of positive-`Phi` states in at least 2 of the 3 rules.
  - *Falsification*: Refuted if `C` inclusion at `(alpha = 1, rho = 0)` exceeds `0%` in any rule, or if `{G, I} + {M, I}` unique capture is `< 50%` of positive states in 2 or more rules.

- **H2 (Critical `alpha*` crossover for maintainer–contributor decoupling)**: Define decoupling at `rho = 0.0` as the joint `{M, C}` inclusion (share of positive-`Phi` states whose maximal complex contains both `M` and `C`) falling to at most half of its `alpha = 0` value. For each rule the critical value `alpha*` is the smallest grid `alpha > 0` at which this holds. H2 holds if `alpha*` exists and lies in `{0.25, 0.5, 0.75}` for every rule, and joint `{M, C}` inclusion is non-increasing in `alpha` at `rho = 0`.
  - *Falsification*: Refuted if any rule never decouples on the grid, if decoupling first occurs only at `alpha = 1.0` in any rule, or if joint `{M, C}` inclusion increases at any `alpha` step in any rule.

- **H3 (Mandatory `M <-> C` spec/review coupling restores 4-node integration rather than collapsing to `{M, C}`)**: At `alpha = 1.0`, raising `rho` from `0.0` to `1.0` strictly increases the unique 4-node win rate (share of all 16 states where `{M, C, G, I}` is the unique maximal complex) in all 3 rules, AND at `(alpha = 1.0, rho = 1.0)` the unique 4-node win rate is at least `50%` and strictly exceeds the unique `{M, C}` win rate in at least 2 of the 3 rules.
  - *Falsification*: Refuted if the unique 4-node win rate at `(1, 1)` is not strictly above `(1, 0)` in any rule, or if the `>= 50%` and `> {M, C}` condition fails in 2 or more rules.

- **H4 (Merge-rule differences: `XOR` novelty/conflict sensitivity integrates the four nodes best)**: Over the interior main grid (`alpha in {0.25, 0.5, 0.75}`, `rho in {0.25, 0.5, 0.75}`), `XOR` has a strictly higher mean `mean_pos_phi_4 = mean(max(0, Phi_4))` and a strictly higher mean unique 4-node win rate than both `AND` and `MAJ`.
  - *Falsification*: Refuted if `AND` or `MAJ` equals or exceeds `XOR` on either metric.

- **H5 (Flaky-CI noise monotonically erodes integration)**: At `(alpha, rho) = (0.5, 0.5)`, for each rule, `mean_pos_phi_4` is non-increasing at every step of `eps` over `{0.01, 0.05, 0.15, 0.30, 0.50}`, strictly lower at `eps = 0.50` than at `eps = 0.01`, and equal to `0` at `eps = 0.50`.
  - *Falsification*: Refuted if `mean_pos_phi_4` increases at any `eps` step in any rule, or is not `0` at `eps = 0.50`.

- **H6 (PyPhi 4.0 upstream audit — standing rule)**: Instrumenting these exact experiments against pinned PyPhi 4.0 will document at least 3 distinct, reproducible upstream PyPhi issues with exact `file:line` citations and quantitative measurements, drawn from: (a) `Network(tpm, cm=None)` all-ones default bypassing `is_strong()` at `alpha = 0` and `eps = 0.50`; (b) negative `sia.phi` values and relabeling-invariance breakdown; (c) `maximal_complex()` silent tie-dropping / `NullPhiStructure` API friction; (d) `infer_edge()` exact-inequality ghost-edge slowdown at `alpha = 1e-6`; (e) `PRECISION = 6` vs `13` sensitivity; (f) any other bug, edge case, or ergonomics friction met while running the study.
  - *Falsification*: Refuted if fewer than 3 reproducible upstream issues are empirically observed and documented with exact `file:line` references.
