# Pre-Registered Hypotheses: Worker Collective Bargaining & Algorithmic Management (n = 5)

**Study directory:** `org_frontier/studies/collective_bargaining_union_triad_n5/`  
**Date pre-registered:** 2026-12-18 (committed before running any PyPhi experiments)  
**Theoretical engine:** Exact IIT 4.0 (`pyphi.new_big_phi.sia`, PyPhi `1.2.1.dev1470+gb78d0e342`, stub `graphillion` disclosed)

---

## 1. Research Question

In platform-mediated labor, workers (`W1`, `W2`) and customers (`C`) coordinate through an algorithmic management platform (`P`). When workers form a collective representative—a union or worker council (`U`)—does collective representation restore **whole-system integration** (`WHOLE_5 = {W1, W2, U, P, C}`), or does it cleave the organization into competing sub-complexes (e.g., a worker-solidarity coalition `{W1, W2, U}` vs. a platform-customer dyad `{P, C}`)? How do formal bargaining tables (`U <-> P`), customer boycott / solidarity links (`U <-> C`), and algorithmic retaliation (`P` suppressing `W1, W2` when `U` activates) reshape irreducible integration (`Phi_4`) and exclusion?

---

## 2. System Specification (n = 5)

- **Nodes:** `0: W1` (Worker 1), `1: W2` (Worker 2), `2: U` (Union / Worker Council), `3: P` (Platform), `4: C` (Customer).
- **State space:** Binary (`2^5 = 32` states); exact IIT 4.0 `sia()` evaluated on all `26` candidate subsets `|S| >= 2` per state.
- **Noise floor:** Baseline `eps = 0.05` (with robustness check at `eps = 0.15`), mapping deterministic bit `b in {0, 1}` to `noisy(b, eps) = 1 - eps` if `b == 1` else `eps`. All 32 states remain strictly reachable in the main factorial.
- **Logic rules `R in {AND, MAJ, XOR}`:**
  - `AND(inputs) = 1` iff all inputs equal `1`.
  - `XOR(inputs) = sum(inputs) mod 2`.
  - `MAJ(inputs, self)`: for odd `k` inputs, `1` iff `sum(inputs) >= (k + 1) / 2`; for even `k` inputs, `self` breaks ties so `1` iff `sum(inputs) + self >= k / 2 + 1` (unbiased, exact `W1 <-> W2` symmetric, exact bit-flip self-dual).
- **Institutional Regimes & Parameters:**
  1. **`Atomized`** (`U` decoupled):
     - `p_P_base = noisy(R(W1, W2, C), eps)`
     - `p_W1_base = noisy(P, eps)`, `p_W2_base = noisy(P, eps)`, `p_C_base = noisy(P, eps)`
     - `p_U_base = noisy(U, eps)` (sticky self-loop, zero edges to `{W1, W2, P, C}`).
  2. **`Worker_Solidarity_Only`** (`s in {0.25, 0.50, 0.75, 1.0}`, plus `s = 0.0` boundary control):
     - `p_U = (1 - s) * p_U_base + s * noisy(R(W1, W2, U_tiebreak), eps)` (where `AND`/`XOR` take `(W1, W2)` and `MAJ` takes `(W1, W2, U)`).
     - `p_Wi = (1 - s) * p_Wi_base + s * noisy(R(P, U, Wi_tiebreak), eps)` for `i in {1, 2}`.
     - `p_P = p_P_base`, `p_C = p_C_base` (no `U <-> P` table, no `U <-> C` boycott link).
  3. **`Formal_Bargaining`** (`s in {0.25, 0.50, 0.75, 1.0}`, plus `s = 0.0` boundary control):
     - Same `p_W1`, `p_W2`, `p_C` as `Worker_Solidarity_Only`, plus `U <-> P` bargaining table:
     - `p_U = (1 - s) * p_U_base + s * noisy(R(W1, W2, P), eps)`
     - `p_P = (1 - s) * p_P_base + s * noisy(R(W1, W2, U, C, P_tiebreak), eps)`
  4. **`Tripartite_With_Boycott`** (`s in {0.25, 0.50, 0.75, 1.0}`, plus `s = 0.0` boundary control):
     - Same `p_W1`, `p_W2`, `p_P` as `Formal_Bargaining`, plus `U <-> C` customer solidarity / boycott coupling:
     - `p_C = (1 - s) * p_C_base + s * noisy(R(P, U, C_tiebreak), eps)`
     - `p_U = (1 - s) * p_U_base + s * noisy(R(W1, W2, P, C, U_tiebreak), eps)`
  5. **`Retaliation` sweep** (base regime `in {Worker_Solidarity_Only, Formal_Bargaining}`, fixed `s = 0.75`, `r in {0.25, 0.50, 0.75, 1.0}`, compared against `r = 0.0` from the main factorial):
     - When `P = 1` and `U = 1`, platform suppresses workers toward `0` with intensity `r`:
     - `p_Wi_retal = (1 - r * P * U) * p_Wi_regime + (r * P * U) * eps` for `i in {1, 2}`.
- **Configuration grid:**
  - Main factorial: `3` (`Atomized`) + `36` (`3 regimes x 3 rules x 4 solidarity levels`) = `39` configs.
  - Retaliation sweep: `2 base regimes x 3 rules x 4 nonzero r levels` = `24` configs.
  - Noise robustness (`eps = 0.15` at `s = 0.75`): `3 regimes x 3 rules` = `9` configs.
  - **Total:** `72` unique `n = 5` configurations (`72 x 32 x 26 = 59,904` exact `sia()` calls).

---

## 3. Controls (C1–C4)

- **C1 (Boundary Reduction at `s = 0` and `r = 0`):** At `s = 0.0`, `Worker_Solidarity_Only`, `Formal_Bargaining`, and `Tripartite_With_Boycott` produce TPMs bit-for-bit identical (`max_abs_diff == 0.0`) to `Atomized` for all 3 rules. At `r = 0.0`, `Retaliation` produces TPMs bit-for-bit identical (`max_abs_diff == 0.0`) to the unretaliated base regime at `s = 0.75`.
- **C2 (Decoupled Union Exclusion in `Atomized`):** Across all `3 x 32 = 96` state evaluations in `Atomized`, `WHOLE_5` has `Phi_4 <= 0` on `100%` (`96 / 96`) of states, and `U` is included in the winning maximal complex on `0 / 96` (`0.0%`) of states.
- **C3 (Exact `W1 <-> W2` Worker-Swap Symmetry Audit):** Every TPM across all 72 configurations has `max_tpm_sym_err == 0.0` under swapping `W1 <-> W2`. We audit PyPhi 4.0's exact `sia()` output under `W1 <-> W2` swap on both `Phi_4 > 0` (expected `0` breaks; any break logged as Critical upstream PyPhi bug) and `Phi_4 <= 0` (logged in `results/pyphi_audit.json`).
- **C4 (Noise Monotonicity):** Raising baseline noise from `eps = 0.05` to `eps = 0.15` at `s = 0.75` strictly reduces `mean_whole_phi_pos` in at least `8 / 9` `(regime, rule)` pairs.

---

## 4. Pre-Registered Falsifiable Hypotheses (H1–H6)

For each configuration, let `mean_whole_phi_pos` be the mean of `max(0, Phi_4(WHOLE_5))` over all 32 states, and let exclusion winners be computed over all 26 subsets `|S| >= 2` using tie-aware maximal-complex sets (recording both unique winners and exact ties within `1e-12`, and flagging any `pyphi.new_big_phi.maximal_complex()` silent tie drops).

- **H1 (Worker Solidarity Alone Splits Rather Than Integrates `WHOLE_5`):**  
  In `Worker_Solidarity_Only` (pooled across `s in {0.25, 0.50, 0.75, 1.0}` and `AND, MAJ, XOR`), `WHOLE_5` wins exclusion on **`< 10.0%`** of positive states, and worker-union coalitions (`{W1, W2, U}` plus `{W1, U}`/`{W2, U}`) capture a strictly higher share of positive-state exclusion wins than `WHOLE_5`.

- **H2 (Formal Bargaining `U <-> P` Restores Whole-System Integration Over Solidarity-Only):**  
  Relative to `Worker_Solidarity_Only` (pooled across `s in {0.25, 0.50, 0.75, 1.0}` and all 3 rules), `Formal_Bargaining` increases pooled `mean_whole_phi_pos` by at least **`+25.0%`** and increases `WHOLE_5` exclusion win rate by at least **`+5.0` percentage points**.

- **H3 (Customer Boycott / Solidarity `U <-> C` Maximizes `WHOLE_5` Integration and Customer Inclusion):**  
  `Tripartite_With_Boycott` achieves the highest pooled `mean_whole_phi_pos` and highest `WHOLE_5` exclusion win rate among all 4 institutional regimes, AND raises customer `C` inclusion in the maximal complex by at least **`+10.0` percentage points** relative to `Formal_Bargaining`.

- **H4 (Solidarity Dose-Response):**  
  Across `Formal_Bargaining` and `Tripartite_With_Boycott`, `mean_whole_phi_pos` increases monotonically across `s in {0.25, 0.50, 0.75, 1.0}` in at least **`5 / 6`** `(regime, rule)` curves, with average gain `mean_whole_phi_pos(s=1.0) - mean_whole_phi_pos(s=0.25) >= +0.02` bits.

- **H5 (Rule Hierarchy: `XOR` Dominates Monotone `AND` and `MAJ`):**  
  Pooled across the 3 union-active regimes (`Worker_Solidarity_Only`, `Formal_Bargaining`, `Tripartite_With_Boycott`) and `s in {0.25, 0.50, 0.75, 1.0}`, `XOR` yields strictly higher `mean_whole_phi_pos` than both `AND` and `MAJ`, exceeding `max(mean_AND, mean_MAJ)` by at least **`2.0x`**.

- **H6 (Algorithmic Retaliation Destroys Whole-System Integration and Expels Workers):**  
  In the `Retaliation` sweep at `s = 0.75` (pooled across `Worker_Solidarity_Only` and `Formal_Bargaining` and all 3 rules), escalating retaliation from `r = 0.0` to `r = 1.0` reduces pooled `mean_whole_phi_pos` by at least **`30.0%`** and reduces worker (`W1` or `W2`) inclusion in the maximal complex by at least **`10.0` percentage points**.

---

## 5. Mandatory PyPhi 4.0 Upstream Audit Plan

Following the standing rule for PyPhi experiments, every run will automatically inspect and log into `results/pyphi_audit.json`:
1. `W1 <-> W2` worker-swap symmetry breaks on both `Phi_4 > 0` and `Phi_4 <= 0`.
2. Negative `sia.phi < -1e-12` prevalence and worst-case magnitude.
3. Silent tie-dropping and relabeling sensitivity in `pyphi.new_big_phi.maximal_complex()`.
4. `system_state` tie prevalence and `sia.phi` divergence across tied `(cause, effect)` pairs.
5. `cm=None` (default all-ones CM) slowdown factor vs. exact minimal CM on `Atomized` and sparse regimes at `n = 5`.
6. `infer_cm()` spurious edges, `n = 5` subset-size runtime scaling, and `StateUnreachableError` / `multiprocessing` ergonomics.
