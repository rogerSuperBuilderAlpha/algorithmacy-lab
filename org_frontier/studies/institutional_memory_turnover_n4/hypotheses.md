# institutional_memory_turnover_n4 — hypotheses (fixed before any script exists)

**Question.** How does member turnover reshape organizational integration in a 4-node triadic coordination
system `{Senior (S), Junior (J), Platform (P), Memory/Playbook (M)}` under exact IIT 4.0? Specifically:
1. Does rising turnover `p_turn` transfer the maximal complex from the full organization (or human triad)
   to the platform-memory core `{P, M}` when memory is platform-proprietary (A3), and at what threshold `p_turn*`?
2. Does a shared playbook (A2) or mutual apprenticeship (A4) preserve full-group or human-inclusive maximal
   complex membership to strictly higher `p_turn` than A3?
3. At `p_turn = 1.0` (complete `J` turnover every step), does `J` become a pure exogenous noise source that
   forces `whole_phi = 0` in all 4 architectures while `{S, P, M}` retains positive `Φ`?

## Model (fixed)

Four binary nodes `(S, J, P, M)` indexed `(0, 1, 2, 3)`, baseline execution noise `ε = 0.05`, exact IIT 4.0
`pyphi.new_big_phi.sia` (PyPhi pinned `b78d0e342`, default `PRECISION = 12`, one-file `graphillion` stub
disclosed). For each active node `i` with deterministic update rule `f_i(x) ∈ {0, 1}`, baseline noisy
activation is:

```
q_i(x) = ε + (1 - 2ε) * f_i(x)        (ε = 0.05 => 0.95 if f_i(x)=1, 0.05 if f_i(x)=0)
```

For a node `k` subject to turnover at rate `p_turn ∈ {0.0, 0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 0.85, 1.0}`,
the incumbent remains with probability `1 - p_turn` and is replaced by an uninformed member
(`Bernoulli(0.5)`) with probability `p_turn`:

```
P(X_k' = 1 | x) = (1 - p_turn) * q_k(x) + p_turn * 0.5
```

**Turnover panels (2):**
- `J_only`: only Junior (`J`) turns over at rate `p_turn`.
- `SJ_sym`: both Senior (`S`) and Junior (`J`) turn over independently at rate `p_turn`.

**Coordination rules (2):**
- `AND` (conjunctive): `g(a, b) = a & b`, `g3(a, b, c) = a & b & c`.
- `XOR` (parity): `g(a, b) = a ^ b`, `g3(a, b, c) = a ^ b ^ c`.

**Institutional-memory architectures (4):**

| arch | name | `S'` | `J'` | `P'` | `M'` |
|---|---|---|---|---|---|
| **A1** | No memory / exogenous `M` | `P` | `P` | `g(S, J)` | exogenous `Bern(0.5)` |
| **A2** | Shared playbook | `g(P, M)` | `g(P, M)` | `g(S, J)` | `g3(S, J, P)` |
| **A3** | Platform-proprietary memory | `P` | `P` | `g3(S, J, M)` | `P` |
| **A4** | Mutual apprenticeship | `g3(P, J, M)` | `g(P, S)` | `g(S, J)` | `g(S, P)` |

**Grid:** `4 architectures × 2 rules × 2 panels × 9 p_turn = 144 cells` (`136` unique TPMs after
deduplicating `p_turn = 0.0` across panels). For each cell and all `16` states `s ∈ {0, 1}^4`, compute exact
IIT 4.0 `sia` for all `11` multi-node subsets (6 pairs, 4 triads, 1 full 4-node system `SJPM`). Define each
subset's network score as `Φ_max(sub) = max_s Φ(sub, s)`, `top_phi = max_sub Φ_max(sub)`, and tie-aware
maximal complex set `top_ties = {sub : Φ_max(sub) >= top_phi - 1e-9}` (empty if `top_phi <= 1e-12`). Also
record mean `Φ` across states, peak-state MIP cuts, and full PyPhi upstream audit diagnostics.

## Falsifiable Hypotheses

- **H1 (A3 platform-memory takeover):** In A3, rising `p_turn` transfers `top_ties` to the human-excluding
  platform-memory core `PM` (`PM ∈ top_ties` and no human-inclusive subset strictly exceeds `PM`) at a
  strictly interior threshold `0 < p_turn* ≤ 0.50` in all 4 `(panel, rule)` combinations.
  *(Falsified if `PM` is already in `top_ties` at `p_turn = 0`, or if `PM` has not entered `top_ties` by `p_turn = 0.50` in any `(panel, rule)`.)*

- **H2 (Human-inclusive preservation in A2 and A4 vs A3):** Both A2 (shared playbook) and A4 (mutual
  apprenticeship) keep `top_ties` strictly human-inclusive (every subset in `top_ties` contains `S` or `J`)
  for all `p_turn < 1.0` in both `J_only` and `SJ_sym` panels and both rules (64/64 cells), AND at least one
  of A2 or A4 preserves full 4-node `SJPM ∈ top_ties` to a strictly higher `p_turn` than A3 in at least one
  `(panel, rule)` condition.

- **H3 (Mutual apprenticeship A4 vs shared playbook A2 under `J_only` turnover):** Under `J_only` turnover,
  A4 achieves strictly higher `whole_phi(SJPM)` than A2 at every interior rate
  `p_turn ∈ {0.10, 0.20, 0.35, 0.50}` for both `AND` and `XOR` (8/8 comparisons).

- **H4 (Monotonic turnover decay & symmetric-panel penalty):** For every `(arch, panel, rule)` with
  `whole_phi(0) > 0` (A2, A3, A4), `whole_phi(SJPM)` is monotonically non-increasing (tolerance `1e-9`)
  across `p_turn ∈ [0.0, 1.0]`, and `whole_phi(SJ_sym) < whole_phi(J_only)` for every interior
  `p_turn ∈ {0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 0.85}` where `whole_phi(J_only) > 0`.

- **H5 (Rule sensitivity — XOR vs AND):** At `p_turn = 0.0`, `whole_phi(SJPM)` under `XOR` is strictly
  higher than under `AND` in all three memory architectures (A2, A3, A4), and `XOR` retains
  `SJPM ∈ top_ties` to at least as high a `p_turn` as `AND` in every `(arch, panel)`.

- **H6 (Complete turnover boundary at `p_turn = 1.0`):**
  - In `J_only` at `p_turn = 1.0`, `whole_phi(SJPM) = 0` (`≤ 1e-12`) in all 8 `(arch, rule)` cells, while
    `Φ_max(SPM) > 0` in all 6 memory cells (A2, A3, A4 × AND, XOR) and `Φ_max(SPM) = 0` in A1 (2/2, where
    `Φ_max(SP) > 0`).
  - In `SJ_sym` at `p_turn = 1.0`, `Φ_max(PM) > 0` in A3 (2/2 rules) while every multi-node subset has
    `Φ_max = 0` in A1, A2, and A4 (6/6 cells).

## Controls

- **C1 (Exogenous `M` in A1):** In A1, `whole_phi(SJPM) = 0` and every subset containing `M` has
  `Φ_max ≤ 1e-12` across all 36 cells, while `Φ_max(SJP) > 0` at `p_turn = 0.0`.
- **C2 (Panel identity at `p_turn = 0.0`):** For all 8 `(arch, rule)` combinations, `J_only` and `SJ_sym`
  yield identical TPMs and identical subset `Φ` tables at `p_turn = 0.0`.
- **C3 (`{P, M}` turnover invariance in A3):** In A3, `Φ_max(PM)` is invariant (max spread `< 1e-12`) across
  all 9 values of `p_turn ∈ [0.0, 1.0]` in all 4 `(panel, rule)` series.
