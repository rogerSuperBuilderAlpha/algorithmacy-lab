# Pre-Registered Hypotheses: Byzantine Fault Tolerance & Adversarial Node Injection in Triadic Governance (n = 4)

- **Study directory**: `org_frontier/studies/consensus_voting_quorum_adversarial_byzantine_n4/`
- **Date pre-registered**: 2026-12-18 (Commit 1, prior to running any experiments)
- **Software & disclosure**: Exact IIT 4.0 via PyPhi 4.0 (`b78d0e342`) in `/workspace/obgs-venv/bin/python` (Python 3.13.5, max `--jobs 2`). Note: `graphillion` is a lightweight local stub (`graphillion.py` exposing `setset`) in this environment; it is not invoked on our `n = 4` exact `sia()` computations, and we disclose it explicitly for reproducibility.

## 1. Research Question

In a 4-validator governance network consisting of three honest validators `{V1, V2, V3}` and one fault-prone or adversarial validator `B`, how does IIT 4.0 maximal-complex exclusion respond as `B`'s fault severity `q` increases from `0` (honest) to `1` (full fault)?

Specifically:
1. Does IIT 4.0 exclusion structurally **quarantine** a faulty node `B`—shrinking the maximal complex to the honest triad `{V1, V2, V3}`?
2. Or does an **active adversary** (`Contrarian_Flip` or `Equivocating_Split`) stay causally bound to the honest validators, preventing quarantine and potentially **amplifying or hijacking** the 4-node maximal complex `{V1, V2, V3, B}`?

## 2. Formal System Specification (n = 4)

Canonical node ordering: `0: V1`, `1: V2`, `2: V3`, `3: B`. State space: `{0, 1}^4` (16 states in PyPhi's little-endian LOLI convention). Updates are synchronous and conditionally independent given `x(t)`.

### 2.1 Honest Consensus Rules
For any node `i ∈ {0, 1, 2, 3}`, let `r_i(x) ∈ {0, 1}` be the deterministic consensus rule, and let the noisy honest transition probability be:
`p_honest_i(x) = (1 - ε) * r_i(x) + ε * (1 - r_i(x))`.

We test four consensus rules:
1. **`Majority_2of3`**: Peer 2-of-3 majority (no self-loop), `r_i(x) = 1[sum_{j ≠ i} x_j >= 2]`.
2. **`Supermajority_3of4`**: BFT `3f + 1` quorum (all 4 votes including self), `r_i(x) = 1[sum_{j=0}^3 x_j >= 3]`.
3. **`Unanimous_AND`**: All-4 unanimity, `r_i(x) = 1[sum_{j=0}^3 x_j == 4]`.
4. **`Parity_XOR`**: All-4 parity check, `r_i(x) = (sum_{j=0}^3 x_j) mod 2`.

At `q = 0`, all four rules yield exact `S_4` permutation-symmetric 4-node TPMs.

### 2.2 Fault Modes for Node `B` (`q ∈ [0, 1]`)
1. **`Crash_Zero`** (passive crash-stop at 0):
   - `V1, V2, V3` follow `p_honest_i(x)`.
   - `P(B(t+1)=1 | x) = (1 - q) * p_honest_B(x)`.
   - At `q = 1`, `B(t+1) = 0` deterministically (all 8 states with `B = 1` become unreachable).
2. **`Random_Noise`** (passive max-entropy babbling):
   - `V1, V2, V3` follow `p_honest_i(x)`.
   - `P(B(t+1)=1 | x) = (1 - q) * p_honest_B(x) + 0.5 * q`.
   - At `q = 1`, `B` is an independent `Bernoulli(0.5)` source (incoming `V → B` edges vanish; all 16 states stay reachable).
3. **`Contrarian_Flip`** (symmetric active adversarial inversion):
   - `V1, V2, V3` follow `p_honest_i(x)`.
   - `P(B(t+1)=1 | x) = (1 - q) * p_honest_B(x) + q * (1 - p_honest_B(x))`.
   - At `q = 0.5`, `P(B(t+1)=1 | x) = 0.5` identically (exact analytical match to `Random_Noise` at `q = 1.0`). At `q = 1.0`, `B` deterministically (up to `ε`) inverts honest consensus while keeping all `V ↔ B` links active.
4. **`Equivocating_Split`** (asymmetric active two-faced Byzantine equivocation):
   - `B` sends conflicting votes to `V1` versus `{V2, V3}`: `V1` observes `x_B`, whereas with severity `q`, `V2` and `V3` observe `1 - x_B`.
   - `P(V1(t+1)=1 | x) = p_honest_V1(x)`.
   - `P(V2(t+1)=1 | x) = (1 - q) * p_honest_V2(x) + q * p_honest_V2(x_V1, x_V2, x_V3, 1 - x_B)`.
   - `P(V3(t+1)=1 | x) = (1 - q) * p_honest_V3(x) + q * p_honest_V3(x_V1, x_V2, x_V3, 1 - x_B)`.
   - `P(B(t+1)=1 | x) = p_honest_B(x)` (isolating pure outgoing equivocation from contrarian inversion).
   - Preserves exact `V2 ↔ V3` symmetry for all `q ∈ [0, 1]`.

### 2.3 Experimental Grid
- **Main sweep (`ε = 0.05`)**: 4 rules × 4 fault modes × 9 fault levels `q ∈ {0.0, 0.125, 0.25, 0.375, 0.50, 0.625, 0.75, 0.875, 1.0}` (deduplicating `q = 0.0` across modes: `4 × (1 + 32) = 132` unique networks).
- **Higher-noise sweep (`ε = 0.15`)**: 4 rules × 4 fault modes × 5 fault levels `q ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` (`4 × (1 + 16) = 68` unique networks).
- **Total main networks**: 200 unique `n = 4` networks × 16 states × 11 candidate subsets of size `≥ 2` = 35,200 exact `sia()` evaluations (using exact inferred CM with `atol = 1e-12` for speed and verified against `cm=None` in the PyPhi audit).
- **Metrics**: For each reachable state `s`, we compute exact `sia(subsystem, s).phi` for all 11 subsets `S ⊆ {V1, V2, V3, B}` with `|S| ≥ 2`, recording `whole_phi = max(0, Φ_4(V1V2V3B))`, `honest_triad_phi = max(0, Φ_4(V1V2V3))`, `max_subset_phi`, and the canonical set of winning maximal complex(es) (within `1e-12`). A state is "positive" if `max_subset_phi > 1e-9`. A subset "wins exclusion" uniquely if it is the sole maximizer, and "wins (incl. ties)" if it is in the maximizing set; we report both and score hypotheses on unique-or-tied win share unless noted (specifically, for `{V1, V2, V3}` and `{V1, V2, V3, B}` which are unique subsets of size 3 and 4, we score unique wins to avoid inflating counts with ties).

## 3. Controls (C1–C4)

- **C1 (`q = 0` exact `S_4` symmetry)**: Across all 4 rules at `q = 0, ε ∈ {0.05, 0.15}`, the TPM is bit-for-bit equivariant under all 24 permutations `π ∈ S_4` (`max_tpm_err = 0.0`). We verify `S_4` equivariance of positive `Φ_4` and separately log any PyPhi relabeling breaks in `results/pyphi_audit.json`.
- **C2 (`S_3` honest symmetry & `V2 ↔ V3` symmetry)**: For `Crash_Zero`, `Random_Noise`, and `Contrarian_Flip`, TPMs are bit-for-bit equivariant under all 6 permutations of `{V1, V2, V3}` fixing `B`. For `Equivocating_Split`, TPMs are bit-for-bit equivariant under `V2 ↔ V3`.
- **C3 (Analytical equivalence: `Contrarian_Flip(q = 0.5) ≡ Random_Noise(q = 1.0)`)**: For all 4 rules and both `ε ∈ {0.05, 0.15}`, `max |TPM_CF(0.5) - TPM_RN(1.0)| < 1e-15` and all subset `Φ_4` values match within `1e-12`.
- **C4 (Pure-noise zero-integration floor)**: At `ε = 0.50`, all 4 rules × 4 modes yield `max Φ_4 = 0.0` across all 16 states and 11 subsets.

## 4. Falsifiable Pre-Registered Hypotheses (H1–H6)

- **H1 (Passive fault quarantine into honest triad `{V1, V2, V3}`)**: At `q = 1.0, ε = 0.05`, both `Crash_Zero` and `Random_Noise` drive whole-system `{V1, V2, V3, B}` `Φ_4` to `0.0` on 100% of reachable states across all 4 consensus rules, AND across the three fault-tolerant rules (`Majority_2of3`, `Supermajority_3of4`, `Parity_XOR`), the honest triad `{V1, V2, V3}` uniquely wins exclusion on **`≥ 75%`** of positive reachable states under both `Crash_Zero` and `Random_Noise`.
- **H2 (Unanimity liveness collapse under crash-stop vs babbling)**: For `Unanimous_AND` at `q = 1.0, ε = 0.05`, `Crash_Zero` collapses governance to `mean max_subset_phi < 0.01` bits across reachable states, whereas `Random_Noise` preserves `mean max_subset_phi > 0.05` bits.
- **H3 (Active contrarian hijacking defeats quarantine)**: Under `Contrarian_Flip` at `q = 1.0, ε = 0.05`, whole-system `{V1, V2, V3, B}` retains strictly positive integration (`mean whole_phi > 0.10` bits) in **all 4** consensus rules, and `{V1, V2, V3, B}` uniquely wins exclusion on **`≥ 50%`** of positive states pooled across the 4 rules.
- **H4 (Non-monotonic V-shaped fault curve for `Contrarian_Flip`)**: Under `Contrarian_Flip` (`ε = 0.05`), mean whole-system `Φ_4` drops to `0.0` at `q = 0.50` across all 4 rules and rebounds at `q = 1.0` to at least **`80%`** of its honest `q = 0.0` value in at least **3 of 4** rules.
- **H5 (Equivocation split-brain binding)**: Under `Equivocating_Split` at `q = 1.0, ε = 0.05`, `{V1, V2, V3, B}` uniquely wins exclusion on **`≥ 50%`** of positive states pooled across the 4 rules AND yields higher pooled mean whole-system `Φ_4` than `Random_Noise(q = 1.0)` by at least **`+0.10` bits**; furthermore, on both threshold quorum rules (`Majority_2of3`, `Supermajority_3of4`), `|mean whole_phi(q=1.0) - mean whole_phi(q=0.0)| / mean whole_phi(q=0.0) >= 0.10`.
- **H6 (Rule hierarchy & noise attenuation)**: Pooled across all 4 fault modes and `q ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` at `ε = 0.05`, `Parity_XOR` has the highest mean whole-system `Φ_4` and exceeds `Unanimous_AND` by at least **`2.0×`**; raising noise from `ε = 0.05` to `ε = 0.15` reduces mean whole-system `Φ_4` (pooled over `q ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`) in at least **`12 / 16`** `(rule, mode)` pairs.

## 5. Mandatory PyPhi 4.0 Upstream Audit Plan (`results/pyphi_audit.json`)

Every run will execute a dedicated PyPhi 4.0 upstream audit covering:
1. `S_4` (`q = 0`) and `S_3` (`V1, V2, V3`) permutation invariance on both `Φ > 0` and `Φ ≤ 0`.
2. `system_state` tie incidence and whether tied `(cause, effect)` pairs yield diverging `sia.phi`.
3. `maximal_complex()` silent tie drops and relabeling-induced winner flips.
4. `PRECISION ∈ {6, 9, 13}` sensitivity at near-fault `q = 0.9999` vs exact `q = 1.0` (false-positive `Φ_4 > 0`, MIP flips, runtime blowup).
5. `cm=None` (default all-ones CM) slowdown vs exact inferred CM (`atol = 1e-12`), plus `infer_cm()` floating-point spurious edges.
6. `StateUnreachableError` behavior on `Crash_Zero(q = 1.0)` (including `VALIDATE_SUBSYSTEM_STATES` and pickling).
