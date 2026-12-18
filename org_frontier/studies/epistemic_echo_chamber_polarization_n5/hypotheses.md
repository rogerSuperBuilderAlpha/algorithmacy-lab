# Pre-Registered Hypotheses: Algorithmic Polarization & Epistemic Echo Chambers (n = 5)

**Study path:** `org_frontier/studies/epistemic_echo_chamber_polarization_n5/`  
**Branch:** `study/dec18-echo-chamber-n5`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (`b78d0e342`) on `/workspace/obgs-venv/bin/python` (stub `graphillion` disclosed; not used on exact `sia` path).

---

## 1. Research Question

When an algorithmic feed `F` mediates two symmetric epistemic blocs—Left (`L1, L2`) and Right (`R1, R2`)—under varying homophily `h ∈ [0, 1]` and feed mediation weight `f ∈ [0, 1]`, when does the 5-node public sphere (`WHOLE_5 = {L1, L2, R1, R2, F}`) remain an irreducible integrated whole, and when does it fracture into disjoint echo-chamber dyads (`{L1, L2}`, `{R1, R2}`) or partisan bloc-plus-feed complexes (`{L1, L2, F}`, `{R1, R2, F}`)?

---

## 2. Exact Mathematical Model (`n = 5`)

- **Nodes (little-endian state index `s = L1 + 2·L2 + 4·R1 + 8·R2 + 16·F`):**
  - `0: L1`, `1: L2` (Left-bloc users)
  - `2: R1`, `3: R2` (Right-bloc users)
  - `4: F` (Algorithmic Feed)
- **Baseline epistemic noise:** `η = 0.05` (all 32 states strictly reachable, probabilities in `[0.05, 0.95]`).
- **User update rule** for user `u` in bloc `B ∈ {L, R}` with intra-bloc peer `peer(u)` and cross-bloc peers `opp1(u), opp2(u)`:
  - Social channel: `s_social(u) = h · peer(u) + (1 - h) · 0.5 · (opp1(u) + opp2(u))`
  - Combined drive: `raw_p(u) = (1 - f) · s_social(u) + f · F`
  - Transition probability: `P(u_{t+1} = 1 | x_t) = η + (1 - 2η) · raw_p(u)`
- **Feed update rule** `P(F_{t+1} = 1 | x_t) = η + (1 - 2η) · g(L1, L2, R1, R2)`, with `L_sum = L1 + L2`, `R_sum = R1 + R2`, `S = L_sum + R_sum`:
  1. **`Engagement_Amplifier`**: `g = 1` iff `(L_sum == 2 and R_sum < 2) or (R_sum == 2 and L_sum < 2)`, else `0` (6/16 user states; amplifies unilateral partisan unanimity / mobilization without firing on bland cross-bloc unanimity).
  2. **`Consensus_Bridge`**: `g = 1` iff `L_sum >= 1 and R_sum >= 1`, else `0` (9/16 user states; `AND(OR(L1, L2), OR(R1, R2))` — Community-Notes style bridging requiring cross-bloc endorsement).
  3. **`Majority_Feed`**: `g = 1` if `S >= 3`, `0.5` if `S == 2`, `0` if `S <= 1` (global majority across all 4 users with unbiased tie).
  4. **`Contrarian_XOR_Feed`**: `g = L1 XOR L2 XOR R1 XOR R2` (8/16 user states; cross-cutting parity provocation where every user is pivotal in every state).

All 4 feed rules and user updates are strictly invariant under intra-bloc swaps (`L1 ↔ L2`, `R1 ↔ R2`) and inter-bloc swap (`(L1, L2) ↔ (R1, R2)`).

---

## 3. Experimental Grid

- **4 feed rules** × **5 homophily levels** `h ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × **4 non-star feed weights** `f ∈ {0.0, 0.25, 0.50, 0.75}` = **80 configs**
- Plus **4 pure-star configs** at `f = 1.0` (1 per feed rule; `h` has zero effect when `1 - f = 0`) = **84 unique `n = 5` configurations**
- Per configuration: all **32 states** × all **26 non-trivial subsets** (`|M| ≥ 2`) = **832 exact `sia()` evaluations per config** (**69,888 exact `sia()` evaluations** total).
- Exact analytical connectivity matrix (`cm`) is passed to `pyphi.Network` based on nonzero structural weights (so decoupled edges at `f = 0`, `f = 1`, `h = 0`, `h = 1` are exact zeros in `cm`).

---

## 4. Controls (Must Pass Before Interpreting Hypotheses)

- **C1 (Decoupled Feed Sink Boundary, `f = 0.0, h = 1.0`):** `F` has zero outgoing edges and `L ↔ R` has zero cross-bloc edges. `WHOLE_5` must have `max_whole_phi_pos == 0.0` on all 32 states across all 4 rules, and only `{L1, L2}` / `{R1, R2}` may win positive exclusion (100% symmetric tie).
- **C2 (Pure Algorithmic Star Boundary, `f = 1.0`):** All direct peer-to-peer edges vanish. Every non-feed subset (`F ∉ M`) must have `Φ_4 ≤ 0` on all 32 states across all 4 rules.
- **C3 (Exact Inter-Bloc Symmetry, `(L1, L2) ↔ (R1, R2)`):** Maximum TPM symmetry error must be `0.0` across all 84 configs. Audit exact `sia.phi` invariance on `Φ > 0` (flag any violation `> 1e-12` as a Critical PyPhi upstream bug) and log all `Φ ≤ 0` breaks in `results/pyphi_audit.json`.
- **C4 (Exact Intra-Bloc Symmetry, `L1 ↔ L2` and `R1 ↔ R2`):** Maximum TPM symmetry error must be `0.0` across all 84 configs. Audit exact `sia.phi` invariance on `Φ > 0` and `Φ ≤ 0` separately.

---

## 5. Falsifiable Pre-Registered Hypotheses

- **H1 (Homophily Echo-Chamber Split under Engagement Amplification):** At `h = 1.0` and `f ∈ {0.25, 0.50}`, `Engagement_Amplifier` will split the public sphere so that disjoint echo-chamber dyads (`{L1, L2}` / `{R1, R2}`) or 3-node bloc+feed complexes (`{L1, L2, F}` / `{R1, R2, F}`) win exclusion (counting symmetric ties) on `≥ 60%` of positive states, while `WHOLE_5` wins `< 25%` of positive states.
- **H2 (Contrarian Parity Feed Maximizes Whole-Sphere Integration):** Pooled across all mediated configs (`f ∈ {0.25, 0.50, 0.75, 1.0}`), `Contrarian_XOR_Feed` will achieve the highest `mean_whole_phi_pos` of all 4 feed rules, exceeding both `Majority_Feed` and `Consensus_Bridge` by at least `1.5×`.
- **H3 (Bridge-Building Outperforms Engagement Amplification under High Homophily):** Pooled across mediated high-homophily configs (`h ∈ {0.75, 1.0}`, `f ∈ {0.25, 0.50, 0.75}`), `Consensus_Bridge` will achieve strictly higher `mean_whole_phi_pos` and a strictly higher `WHOLE_5` exclusion win rate than `Engagement_Amplifier`.
- **H4 (Non-Monotonic Feed Mediation Peak — Pure Star Weakens `WHOLE_5`):** For at least 3 of the 4 feed rules, `WHOLE_5` integration (`mean_whole_phi_pos` averaged over `h`) will peak at an intermediate feed weight `f ∈ {0.25, 0.50, 0.75}` rather than at pure algorithmic mediation `f = 1.0`.
- **H5 (Cross-Bloc Exposure Suppresses Echo-Chamber Dyads):** Lowering homophily from `h = 1.0` to `h = 0.0` at `f = 0.50` will reduce the combined echo-chamber dyad (`{L1, L2}` + `{R1, R2}`) exclusion win share by at least `25 percentage points` (or to `0.0%`) across all 4 feed rules.
- **H6 (Partisan Bloc-Plus-Feed Capture under Engagement Amplification):** Under `Engagement_Amplifier` at `h = 1.0` and `f ∈ {0.50, 0.75}`, 3-node bloc+feed complexes (`{L1, L2, F}` / `{R1, R2, F}`) will attain `Φ_4 > 0` on at least `25%` of states and achieve higher `mean_phi_pos` than `WHOLE_5`.

---

## 6. Mandatory PyPhi 4.0 Upstream Audit Plan

We will record in `results/pyphi_audit.json` with exact file/line references and minimal reproducers:
1. Exact `(L1, L2) ↔ (R1, R2)` and `L1 ↔ L2` / `R1 ↔ R2` permutation-invariance breaks on both `Φ > 0` and `Φ ≤ 0`.
2. `maximal_complex()` silent tie drops on symmetric `{L1, L2}` vs `{R1, R2}` and `{L1, L2, F}` vs `{R1, R2, F}` ties, plus relabeling winner flips.
3. `system_state` tie incidence and `sia.phi` spread across tied `(cause, effect)` pairs on representative `n = 5` configs.
4. `n = 5` wall-clock hotspots (`sia`, `evaluate_partition`, `apply_cut`).
5. `cm=None` (default all-ones CM) slowdown vs exact `cm` on sparse `n = 5` configs (`f = 0.0, h = 1.0`, `f = 1.0`, `f = 0.50, h = 1.0`) and `infer_cm()` spurious edge audit.
