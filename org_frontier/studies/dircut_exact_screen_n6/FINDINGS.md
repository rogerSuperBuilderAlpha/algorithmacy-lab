# Findings — O06 Follow-Up: Exact Directional-Cut Necessity Screen & Zero-Retraining Scaling to n = 6

**Study:** `org_frontier/studies/dircut_exact_screen_n6/`
**Oracle:** Exact IIT-4.0 `pyphi.new_big_phi.sia` (PyPhi pinned at `b78d0e342`, Python 3.13.5 with single-file stub `graphillion`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PHI_EPS = 1e-9`).
**Rebuild wall time:** 202.85s (`--jobs 2`, peak RSS 207.33 MB, 0 PyPhi warnings).

## Headline Verdict (`H1=S, H2=R, H3=S, H4=R, H5=S, H6=R`)

| Hypothesis | Verdict | Key Numbers |
|---|---|---|
| **H1** (Deterministic exact necessity) | **SUPPORTED** | **0 / 154 (0.0% FN)** across adversarial `A1_adv_det_n345` (0 / 81) and fresh `P6_n6_k2` (0 / 73). Combined with Wave 1: **0 / 1,683** across `n = 3, 4, 5, 6`. |
| **H2** (Stochastic necessity & Wave-1 breakdown) | **REFUTED** (H2a ✓, H2b ✓, H2c ✗) | Wave-1 formula screened **0 / 80** noisy forms (H2a ✓); stochastic-exact `tv_exact <= 1e-12` had **0 / 44 (0.0% FN)** (H2b ✓, with 16/20 positive controls triadic); **0** `det_tv == 0` forms woke up to `Φ > 0` under `ε ∈ {0.01, 0.05}` (H2c ✗). |
| **H3** (Single-feature scaling to `n = 6`) | **SUPPORTED** | `max_state_min_dircut_tv` alone hit **AUC = 0.9955** (`>= 0.950`) on `P6_n6_k2` and screened **73 / 80 (91.25%)** forms with **0** triadic FNs. |
| **H4** (Zero-retraining `n = 4 -> n = 6`) | **REFUTED** (upward ceiling on ΔAUC) | `BASE + CUT` reached **AUC = 0.9932** vs `BASE` **0.9831** (`ΔAUC = +0.0101`, short of `+0.025` because `BASE` left only `0.0169` headroom); `cascade@10%` miss dropped **5.0% -> 0.0%**. |
| **H5** (Zero-retraining `n = 4 + 5 -> n = 6`) | **SUPPORTED** | `BASE + CUT` hit **AUC = 0.9910** (`>= 0.960`), **miss = 2.5%** (`<= 5.0%`), and **cascade@10% miss = 0.0%** (`<= 2.5%`), beating `BASE` (0.9786 / 5.0% / 1.25%). |
| **H6** (Exact PyPhi runtime savings at `n = 6`) | **REFUTED** (narrowly on SC-reducible bar) | Pre-screening saved **38.45s / 164.90s (23.32%)** of total PyPhi time (passed `>= 15%`) with 0 FNs, and **37.51s / 47.77s (78.52%)** of SC-reducible time (1.48 pp below `80.0%` because 1 of 4 SC-reducible forms had `tv = 0.25`). |

## Instrument Controls

- **C1 (Positive control — canonical 3-node conjunctive mediator triad `W'=S, S'=W∧C, C'=S`):** PASS — `max_phi = 2.000000`, `triadic = 1`, `tv_det = tv_exact = 0.500000`.
- **C2 (Negative control — canonical 3-node factorized dyad + isolate `A'=B, B'=A, C'=C`):** PASS — `max_phi = 0.000000`, `triadic = 0`, `tv_det = tv_exact = 0.000000`.
- **C3 (Deterministic formula equivalence):** PASS — `max |tv_det - tv_exact| = 0.00e+00` across all 92 forms in `A1_adv_det_n345` and all 80 forms in `P6_n6_k2`.

## Part A — Necessity & Counterexample Hunt

### Mathematical Mechanism
In exact IIT-4.0 (`pyphi/new_big_phi/__init__.py:239-269`), `evaluate_partition` sets `phi = min(phi_cause, phi_effect)`. Every unidirectional bipartition cut `A -/-> B` is included in `SET_UNI/BI`. Under that cut, PyPhi marginalizes `A`'s inputs to `B` uniformly over `A`, giving `P_cut(S' | s) = P(A' | s) * P_cut(B' | s_B)`. Whenever the exact total variation `TV(P(B' | s), P_cut(B' | s_B)) = 0`, we have `P_cut(S' | s) == P(S' | s)` identically for every next state `S'`, forcing `phi_effect(A -/-> B) = 0` and therefore `sia.phi <= min(phi_cause, 0) <= 0`.

### Empirical Results
1. **Panel A1 (`A1_adv_det_n345`, N = 92):** 80 mined strongly connected zero-TV forms (30 `n=3`, 30 `n=4`, 20 `n=5`) plus 12 hand-crafted edge cases (inhibitory rings, parity absorbers, canalizing hubs). **81 / 92** had `max_state_min_dircut_tv == 0.0`, and **0 / 81** were triadic (every form evaluated across 100% of reachable states). All **11 / 11** hand-crafted forms with `tv > 0` were triadic.
2. **Panel A2 (`A2_noisy_n34`, N = 80 = 40 base forms × `ε ∈ {0.01, 0.05}`):**
   - Wave 1's deterministic formula `1 - prod p_j` is strictly positive whenever `ε > 0` (**0 / 80** screened, H2a supported).
   - The stochastic-exact generalization `max_state_min_dircut_tv_exact <= 1e-12` screened **44 / 80** noisy forms (including strongly connected noisy forms `n4_sczero_02` and `n4_sczero_03`, which have state-dependent zero-TV cuts across all 16 states!) with **0 / 44 (0.0%)** false negatives (H2b supported). Meanwhile **16 / 20** positive controls remained triadic under noise.
   - **Why H2c was refuted:** Even though 16 / 20 `det_sc_zero_tv` noisy evaluations gained `noisy_tv_exact ∈ [0.225, 0.49]` on formerly unreachable states, **0 / 20** woke up to `exact Φ > 0` (every one stayed `max_phi_noisy = 0.000000`, with 3–10 negative-Φ states per form down to `-4.388365`).
3. **Panel B (`P6_n6_k2`, N = 80, seed `601`):** 10 / 80 strongly connected, 6 / 80 triadic, **73 / 80 (91.25%)** screened with `max_state_min_dircut_tv == 0.0` and **0 / 73** false negatives. Of the 7 forms with `tv > 0`, **6 / 7 (85.7%)** were truly triadic.

## Part B — Zero-Retraining Scaling to `n = 6`

| Train Panel | Model | AUC | Miss | FN (of 6) | FP | `FN|tri` | `cascade@10%` Miss |
|---|---|---:|---:|---:|---:|---:|---:|
| None | `max_state_min_dircut_tv` alone | **0.9955** | — | — | — | — | — |
| `P1 (n=4)` | `BASE` (10 features) | 0.9831 | 0.0500 | 0 | 4 | 0.0000 | 0.0500 (4 FP) |
| `P1 (n=4)` | `BASE + CUT` (18 features) | **0.9932** | **0.0250** | 1 | 1 | 0.1667 | **0.0000** (0 err) |
| `P1 (n=4)` | `HYBRID` (hard screen + `BASE+CUT`) | **0.9932** | **0.0250** | 1 | 1 | 0.1667 | **0.0000** (0 err) |
| `P1+P2 (n=4+5)` | `BASE` (10 features) | 0.9786 | 0.0500 | 0 | 4 | 0.0000 | 0.0125 (1 FP) |
| `P1+P2 (n=4+5)` | `BASE + CUT` (18 features) | **0.9910** | **0.0250** | 1 | 1 | 0.1667 | **0.0000** (0 err) |
| `P1+P2 (n=4+5)` | `HYBRID` (hard screen + `BASE+CUT`) | **0.9910** | **0.0250** | 1 | 1 | 0.1667 | **0.0000** (0 err) |

- **Exact PyPhi runtime saved on `P6_n6_k2`:** Pre-screening `max_state_min_dircut_tv == 0.0` eliminated **73 / 80** PyPhi calls and saved **38.45s / 164.90s (23.32%)** of exact PyPhi wall-clock time (including **37.51s** across just 3 strongly connected zero-TV forms, one of which—`idx=66`—burned **26.84s** across 28 states). Note that because `n=6` triadic forms used exact descending-TV state early stopping (finding the first irreducible state on state #1 for 4/6 triadic forms), the runtime share of zero-TV forms would be even larger if full-state `max_phi` were not early-stopped on reducible forms.

## PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

Exact IIT-4.0 PyPhi `b78d0e342` on Python 3.13.5 (with single-file `graphillion` stub; 0 runtime warnings; 207.33 MB max RSS):

1. **`PYPHI-1` — Silent wrong answer at `n = 6` from dead-code typo (`pyphi/new_big_phi/__init__.py:350-360`):**
   Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. The `is_disconnecting_partition` filter never runs, so the all-zeros no-op cut leaks into `shortcircuit_func=utils.is_falsy`. Verified live on `P6_n6_k2` form `idx=0`, state `(0,1,0,0,0,0)`: default `SET_UNI/BI` gives `phi = 0.415037`, while `new_big_phi.sia(sub, partition_scheme="GENERAL")` silently returns **`phi = 0.0`** in `0.0046s`.
2. **`PYPHI-2` — Exact zero-TV directional-cut short-circuit before 7,896-partition enumeration (`pyphi/new_big_phi/__init__.py:372-394`):**
   `SET_UNI/BI` scales as `n=3: 22`, `n=4: 150`, `n=5: 1,061`, `n=6: 7,896` system partitions. Strongly connected subsystems with an exact zero-TV directional cut bypass `connectivity.is_strong`, build `Subsystem`, compute `system_intrinsic_information`, generate partitions, and evaluate partitions until `utils.is_falsy` fires (partition #3 on `P6 idx=61`, state `(0,0,0,0,0,0)`). Across just 3 SC zero-TV `n=6` forms this burned **37.51s** (and **45.63s** across `A1`). A zero-approximation check over the `2^n - 2` directional bipartition cuts eliminates this cost completely (0 / 1,683 FN deterministic; 0 / 44 FN noisy).
3. **`PYPHI-3` — Negative `sia.phi` short-circuit is stochastic-specific (`pyphi/new_big_phi/__init__.py:381-394`):**
   Observed **188** negative-`phi` states in noisy `A2_noisy_n34` (down to `-4.388365`) vs **0** in deterministic `A1` and `P6`. Because `shortcircuit_func=utils.is_falsy` stops at the first partition with `phi <= 0` in generator order, negative `sia.phi` values depend on node ordering and break relabeling symmetry.
4. **`PYPHI-4` — Eager `graphillion` import blocks Python 3.13 (`pyphi/combinatorics.py:9`, `pyphi/relations.py:9`):**
   `new_big_phi.sia` never calls `graphillion`, yet top-level `from graphillion import setset` prevents importing PyPhi on Python 3.13 without a stub. Making it lazy/optional unblocks Python 3.13 cleanly.
