# Pre-Registered Hypotheses: Multi-Agent Competing Algorithms & Human Tie-Break Arbitration (n = 4)

**Study ID:** `multi_agent_competing_algorithms_n4`  
**Branch:** `study/dec18-multi-agent-arbitration-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi commit `b78d0e342`, `site-packages/pyphi/` unmodified on disk).

---

## 1. Research Question & Distinct Causal Topology

Prior `n = 4` algorithmacy studies modeled a *single* algorithmic intermediary interacting with two humans and a shared resource or outcome. Many high-stakes environments instead exhibit **dual-algorithmic contention**: two competing algorithms—such as automated repricing engines, competing trading/routing bots, or dual platform ranking models—directly couple to one another while acting on a shared environment, with a single Human Principal holding nominal or full tie-break arbitration authority.

We model this as a 4-node binary Markov system `(H, A1, A2, E)`:
- **Node 0 — `H` (Human Principal / Arbitrator):** Observes the shared environment `E`, and under active oversight (`h > 0`) also monitors both competing algorithms `(A1, A2)` to issue a tie-break arbitration signal.
- **Node 1 — `A1` (Competing Algorithm 1):** Reacts to `E`, couples directly to rival `A2` with inter-algorithm coupling weight `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`, and incorporates `H` with human tie-break authority `h ∈ {0.0, 0.50, 1.0}`.
- **Node 2 — `A2` (Competing Algorithm 2):** Symmetric counterpart to `A1`, reacting to `E`, coupling directly to `A1` at weight `c`, and incorporating `H` at weight `h`.
- **Node 3 — `E` (Shared Environment / Outcome):** Aggregates the actions of `(A1, A2)` alongside the Human Principal's tie-break signal `H` at weight `h`.

### Exact Transition Equations

For two binary inputs `x, y ∈ {0, 1}` and three binary inputs `x, y, z ∈ {0, 1}`, define the aggregation rules `rule ∈ {AND, XOR, MAJ}`:

- **`AND`:** `f2_AND(x, y) = x & y`, `f3_AND(x, y, z) = x & y & z`
- **`XOR`:** `f2_XOR(x, y) = (x + y) mod 2`, `f3_XOR(x, y, z) = (x + y + z) mod 2`
- **`MAJ`:** `f2_MAJ(x, y) = 0.5 * (x + y)` (unanimous consensus with fair-coin tie split), `f3_MAJ(x, y, z) = 1[x + y + z >= 2]`

Noiseless firing probabilities `p_i(s) = P(X_i(t+1) = 1 | X(t) = s)` for state `s = (H, A1, A2, E)`:

1. `p_H(s)  = (1 - h) * E + h * f3_rule(A1, A2, E)`
2. `p_A1(s) = (1 - h) * [(1 - c) * E + c * f2_rule(A2, E)] + h * [(1 - c) * f2_rule(H, E) + c * f3_rule(H, A2, E)]`
3. `p_A2(s) = (1 - h) * [(1 - c) * E + c * f2_rule(A1, E)] + h * [(1 - c) * f2_rule(H, E) + c * f3_rule(H, A1, E)]`
4. `p_E(s)  = (1 - h) * f2_rule(A1, A2) + h * f3_rule(H, A1, A2)`

With symmetric channel noise `eps ∈ [0, 0.5]`:
`P_eps(X_i(t+1) = 1 | s) = (1 - 2 * eps) * p_i(s) + eps`.

### Structural Connectivity Matrix (`CM`)
No self-loops (`diag(CM) = 0`). Directed edges `src -> dst`:
- `H  -> {A1, A2, E}` iff `h > 0`
- `A1 -> H` iff `h > 0`; `A1 -> A2` iff `c > 0`; `A1 -> E` always
- `A2 -> H` iff `h > 0`; `A2 -> A1` iff `c > 0`; `A2 -> E` always
- `E  -> {H, A1, A2}` always

### Sweep Design
- **Main Grid (45 cells):** `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × `h ∈ {0.0, 0.50, 1.0}` × `rule ∈ {AND, XOR, MAJ}` at `eps = 0.05`.
- **Noise Sweep (72 cells, 60 unique beyond main grid):** `(c, h) ∈ {(0.0, 0.0), (1.0, 0.0), (1.0, 0.50), (1.0, 1.0)}` × `rule ∈ {AND, XOR, MAJ}` × `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`.
- **Exact IIT 4.0 Computation:** For every unique network cell (105 unique 4-node networks), evaluate `pyphi.new_big_phi.sia()` across all 11 multi-node subsets (`|S| >= 2`) × 16 states. Clamped `Φ = max(0.0, raw_sia_phi)`; a state's winning complex is the subset(s) achieving `max_S clamped_Φ(S) > 0` (tolerance `1e-9`).

---

## 2. Pre-Registered Hypotheses (`H1–H6`)

- **H1 (Autonomous Algorithmic Triad Expels Passive Human at `h = 0.0`):**  
  At `(c = 1.0, h = 0.0, eps = 0.05)`, the Human Principal `H` has `0.0%` complex inclusion across all three rules (`AND`, `XOR`, `MAJ`), with `{A1, A2, E}` (or an algorithmic subset excluding `H`) winning `100%` of positive-`Φ` states; moreover, under `XOR`, the 3-node triad `{A1, A2, E}` uniquely wins `16/16` (`100%`) states.

- **H2 (Nominal Tie-Break Authority `h = 0.50` Fails to Prevent Human Expulsion Under Tight Inter-Algorithm Coupling):**  
  At `(c = 1.0, h = 0.50, eps = 0.05)`, tight inter-algorithm coupling (`c = 1.0`) keeps Human Principal `H` complex inclusion strictly below `50.0%` across at least two of the three aggregation rules (`AND`, `XOR`, `MAJ`), as the coupled algorithmic subsystem `{A1, A2, E}` (or `{A1, A2}`) out-integrates the 4-node `{H, A1, A2, E}` system despite `H` having nominal tie-break edges into every node.

- **H3 (Full Tie-Break Authority `h = 1.0` Recovers 4-Node Integration Under `XOR`, Not Under `AND`/`MAJ`):**  
  At `(c = 1.0, h = 1.0, eps = 0.05)`, `XOR` achieves `>= 80.0%` unique 4-node `{H, A1, A2, E}` complex wins (with `H` inclusion `= 100.0%`) and strictly higher `mean clamped Φ_4` than both `AND` and `MAJ`, whereas `AND` and `MAJ` each remain below `50.0%` unique 4-node wins.

- **H4 (Rule Ordering & Coupling Amplification on the Main Grid):**  
  Across the 45-cell main grid (`eps = 0.05`), grand `mean clamped Φ_4` strictly orders `XOR > AND > MAJ`; and at full human authority `(h = 1.0, eps = 0.05)`, tight inter-algorithm coupling amplifies 4-node integration under `XOR` (`mean clamped Φ_4(c=1.0) > mean clamped Φ_4(c=0.0)`).

- **H5 (Monotonic Noise Decay Across Corner Regimes):**  
  Across all 12 corner noise curves (`(c, h) ∈ {(0.0, 0.0), (1.0, 0.0), (1.0, 0.50), (1.0, 1.0)}` × `{AND, XOR, MAJ}`, `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), `mean clamped Φ_4` is monotonically non-increasing (within `1e-9` tolerance) and reaches `0.000000` bits at `eps = 0.50` on `12/12` curves.

- **H6 (PyPhi 4.0 Upstream Audit Reproduces Empirical Instrument Defects):**  
  Running a systematic PyPhi 4.0 (`b78d0e342`) software audit on this study's exact networks reproduces at least `7/9` pre-registered upstream defects without modifying `site-packages/pyphi/` on disk:
  1. Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
  2. Node-relabeling asymmetry in raw (and/or clamped) `sia.phi` under reversal `(0,1,2,3) -> (3,2,1,0)` or twin swap `A1 ↔ A2` `(0,1,2,3) -> (0,2,1,3)`.
  3. `pyphi.network.infer_cm()` round-trip mutation adding false edges to sparse `CM`s.
  4. `Network(tpm, cm=None)` runtime slowdown (and/or `Φ` drift) relative to explicit `CM`.
  5. `1e-9` ghost-edge perturbation in TPM triggering `infer_cm()` false edges and `sia()` slowdown.
  6. `pyphi.new_big_phi.maximal_complex()` returning 1-node singletons, `NullPhiStructure`, or relabeling winner flips.
  7. `NullPhiStructure` missing attributes (`AttributeError`) when accessed like a `PhiStructure`.
  8. `StateUnreachableError` fired on deterministic `eps = 0.0` states (and pickle doubling across `ProcessPoolExecutor`).
  9. `pyphi.partition._cut_matrices(4, symmetric=True)` returning asymmetric cut matrices (`32/63`).

---

## 3. Pre-Registered Controls (`C1–C3`)

- **C1 (TPM/CM Causal-Support & Max-Noise Control):**  
  Every unique network TPM has shape `(16, 4)` with probabilities in `[0, 1]`; at `eps = 0.05`, empirical causal dependence (whether flipping source node `i` changes destination node `j`'s firing probability by `> 1e-12` in at least one state) matches the declared structural `CM` on `45/45` main-grid cells (0 missing edges, 0 extra edges); and at `eps = 0.50`, `max clamped Φ = 0.0` across all 12 corner networks × 11 subsets × 16 states.

- **C2 (Node-Relabeling Invariance Audit):**  
  On `(c, h) ∈ {(1.0, 0.0), (1.0, 0.50), (1.0, 1.0)}` × `{AND, XOR, MAJ}` at `eps = 0.05` (9 networks), compare `sia()` across all 11 subsets × 16 states under (a) full node reversal `(0,1,2,3) -> (3,2,1,0)` and (b) symmetric twin swap `A1 ↔ A2` `(0,1,2,3) -> (0,2,1,3)` (3,168 subset-state comparisons). Report raw and clamped `max |ΔΦ|` and exact asymmetry counts.

- **C3 (PyPhi Site-Packages Immutability):**  
  Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files before and after execution must match identically (`cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).
