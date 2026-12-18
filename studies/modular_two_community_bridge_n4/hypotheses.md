# Pre-Registered Hypotheses: Two-Community Modular Bridge / Weak-Tie Brokerage (`modular_two_community_bridge_n4`)

- **Study ID:** `modular_two_community_bridge_n4`
- **Branch:** `study/dec18-modular-bridge-n4`
- **System size:** `n = 4` binary nodes: `0: H1`, `1: O1` (Community 1 dyad) and `2: H2 / A`, `3: O2` (Community 2 dyad).
- **Instrument:** Exact IIT 4.0 whole-system `pyphi.new_big_phi.sia()` (pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`).
- **Pre-registration rule:** Committed alone before executing any PyPhi computation.

## 1. Theoretical Motivation & Model Specification

Granovetter's (1973) *strength of weak ties* and Burt's (1992) *structural holes* argue that cross-community bridges determine whether modular clusters remain isolated silos or integrate into a larger coordinating system—and who captures brokerage power when an intermediary spans the hole. In organizational algorithmacy, replacing a human boundary-spanner (`H2`) with an algorithmic broker (`A`) introduces asymmetric brokerage: the platform ingests cross-community signals while splitting or capturing return influence.

We model two tightly coupled intra-community dyads `{H1, O1}` and `{H2, O2}` connected by a tunable bridge strength `b in [0, 1]` across four logic rules `R in {MAJ, OR, AND, XOR}` and three channel noise levels `eps in {0.0, 0.05, 0.15}`.

### Local & Bridged Update Functions
For a binary node with local inputs `(u, v)` and optional cross-community bridge input `w`:
- **`AND`:** `p_local(u, v) = u & v`; `p_bridged(u, v, w) = u & v & w`
- **`OR`:** `p_local(u, v) = u | v`; `p_bridged(u, v, w) = u | v | w`
- **`XOR`:** `p_local(u, v) = u ^ v`; `p_bridged(u, v, w) = u ^ v ^ w`
- **`MAJ`:** `p_local(u, v) = 0.5 * (u + v)` (unbiased 2-input majority); `p_bridged(u, v, w) = 1 if (u + v + w >= 2) else 0` (exact 3-input majority)

Each node's noiseless probability `P_0(i' = 1 | s)` is passed through symmetric channel noise `eps`:
`P_eps(i' = 1 | s) = (1 - eps) * P_0(i' = 1 | s) + eps * (1 - P_0(i' = 1 | s))`.
Because each node updates independently given the current state `s`, the `16 x 4` state-by-node TPM is conditionally independent by construction.

### Three Bridge Regimes
1. **`sym_human_bridge` (Symmetric Human-Human Bridge):**
   - `H1`: `(1 - b) * p_local(H1, O1) + b * p_bridged(H1, O1, H2)`
   - `O1`: `H1` (intra-community copy channel)
   - `H2`: `(1 - b) * p_local(H2, O2) + b * p_bridged(H2, O2, H1)`
   - `O2`: `H2` (intra-community copy channel)
2. **`asym_broker_hub` (Budget-Matched Asymmetric Algorithmic Broker, node 2 = `A`):**
   - `A`: `(1 - b) * p_local(A, O2) + b * p_bridged(A, O2, H1)` (full intake from `H1`)
   - `H1`: `(1 - b/2) * p_local(H1, O1) + (b/2) * p_bridged(H1, O1, A)` (attenuated return to `H1`)
   - `O1`: `(1 - b/2) * H1 + (b/2) * p_bridged(H1, O1, A)` (direct algorithmic bypass onto `O1`; total C2->C1 weight `b/2 + b/2 = b`)
   - `O2`: `A`
3. **`asym_broker_oneway` (Unidirectional Algorithmic Extraction, node 2 = `A`):**
   - `A`: `(1 - b) * p_local(A, O2) + b * p_bridged(A, O2, H1)`
   - `H1`: `p_local(H1, O1)` (zero return path)
   - `O1`: `H1`; `O2`: `A`

### Parameter Grid
- **Primary Bridge Sweep (`eps = 0.05`):** 3 regimes x 4 rules x 9 bridge strengths `b in {0.0, 0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9, 1.0}` (108 configs, 100 unique networks).
- **Noise Sensitivity Sweep (`eps in {0.0, 0.15}`):** 3 regimes x 4 rules x 5 bridge strengths `b in {0.0, 0.25, 0.5, 0.75, 1.0}` x 2 noise levels (120 configs, 104 unique networks).
- **Measurements:** Exact whole-system `Phi_4`, all 11 non-singleton subset `Phi` values across all 16 states to determine exact maximal complex `C*`, node inclusion probabilities `P(i in C*)`, MIP cut classification (inter-community `{0,1}|{2,3}` vs intra-community / single-node cuts), and exact IIT-4.0 distinction and pairwise congruent relation counts on representative bridge levels.

---

## 2. Falsifiable Pre-Registered Hypotheses (H1-H6)

- **H1 (Isolated-Silo Baseline & Positive Bridge Integration):**
  At `b = 0.0`, whole-system `Phi_4 = 0.0` across all 4 rules, all 3 regimes, and all noise levels, and the maximal complex is always an `n = 2` silo (`{H1, O1}` or `{H2, O2}`). Under `sym_human_bridge` at `eps = 0.05`, `b = 1.0` yields strictly positive mean `Phi_4 > 0` for all 4 rules, and `Phi_4(b = 1.0) > Phi_4(b = 0.25)` for at least 3 of 4 rules.
- **H2 (Weak-Tie Phase Transition to Unified `n = 4` Complex):**
  Under `sym_human_bridge` at `eps = 0.05`, the fraction of states where the full 4-node system `{H1, O1, H2, O2}` is the unique maximal complex (strictly exceeding all `n = 2` and `n = 3` sub-complexes) reaches `>= 50%` at `b = 1.0` for at least 2 of the 4 rules, with a critical transition threshold `b* <= 0.6` under `XOR`.
- **H3 (Rule Hierarchy of Bridge Integration):**
  Pooled across `b > 0` under `sym_human_bridge` at `eps = 0.05`, mean whole-system `Phi_4` satisfies `XOR > MAJ > max(AND, OR)`, with `XOR` exceeding both `AND` and `OR` by at least `2.0x`.
- **H4 (One-Way Algorithmic Extraction Cannot Integrate):**
  Under `asym_broker_oneway`, whole-system `Phi_4 = 0.0` identically across every `b in [0, 1]`, every rule, and every noise level, and the full 4-node system wins `0%` of states.
- **H5 (Algorithmic Broker Captures Complex Membership & Degrades Whole-System Integration):**
  Comparing budget-matched `asym_broker_hub` against `sym_human_bridge` across `b > 0` at `eps = 0.05`, the algorithmic broker `A` achieves strictly higher maximal-complex inclusion than human `H1` (`P(A in C*) - P(H1 in C*) >= +10.0 pp` pooled across rules), while `asym_broker_hub` yields lower mean whole-system `Phi_4` than `sym_human_bridge` in at least 3 of 4 rules.
- **H6 (MIP Cut Shift & Channel-Noise Attenuation):**
  Under `sym_human_bridge` at `eps = 0.05`, for weak bridges (`0 < b <= 0.4`) the whole-system MIP severs the inter-community bridge (`{H1, O1} | {H2, O2}`) in `> 50%` of positive-`Phi_4` states, whereas at `b = 1.0` the MIP shifts away from the inter-community cut in at least one rule; and increasing noise from `eps = 0.05` to `eps = 0.15` reduces pooled mean `Phi_4` across `b > 0` by at least `30%`.

---

## 3. Controls (C1-C3)

- **C1 (Disconnected Silos Exact Zero Control):** At `b = 0.0`, `max_s Phi_4(s) == 0.0` (tolerance `< 1e-12`) across all 12 `(regime, rule)` pairs and all `eps`.
- **C2 (Community-Swap Relabeling Invariance Control):** Applying the exact community-swap permutation `(0, 1, 2, 3) -> (2, 3, 0, 1)` to `sym_human_bridge` networks leaves clamped `max(0.0, sia.phi)` invariant within `1e-9` across all 16 states for every tested `(rule, b, eps)` (raw unclamped asymmetries are logged separately as PyPhi defects).
- **C3 (PyPhi Site-Packages Integrity Control):** SHA-256 checksums of every file under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` before and after execution match identically (`0` files modified).

---

## 4. PyPhi 4.0 Upstream Defect Audit Plan (Read-Only)

During and after execution, inspect `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` read-only and log exact `file:line` references and minimal reproducers for:
1. **Negative raw `sia.phi` values** returned by `pyphi.new_big_phi.sia()`.
2. **Raw `sia.phi` node-relabeling asymmetry** under exact community-swap permutation `(0,1,2,3) -> (2,3,0,1)`.
3. **`StateUnreachableError` on subsets at `eps = 0.0`** and `StateUnreachableError` pickle/unpickle `args` doubling (`exceptions.py`).
4. **`_cut_matrices(4, symmetric=True)`** returning asymmetric cut matrices (`partition.py`).
5. **`VALIDATE_SUBSYSTEM_STATES = False` bypassed** by `_backward_tpm` (`subsystem.py` / `tpm.py`).
6. **`NullSystemIrreducibilityAnalysis.to_json()` / `jsonify.dumps(sia)`** serialization bugs (`new_big_phi/__init__.py`, `jsonify.py`).
7. **Dead-code `GENERAL` partition filtering** (`new_big_phi/__init__.py`).
8. **`graphillion` dependency in `pyphi.relations`** and disclosure of the unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub.
