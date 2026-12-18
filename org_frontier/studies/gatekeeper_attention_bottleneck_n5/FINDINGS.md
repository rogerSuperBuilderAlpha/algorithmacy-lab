# Findings: Attention Bottlenecks & Algorithmic Feed Curation (`gatekeeper_attention_bottleneck_n5`)

## Summary

We evaluated exact IIT-4.0 integrated information (`Φ_4`, `pyphi.new_big_phi.sia`) across a 5-node creator–feed–user ecosystem `(C1, C2, C3, F, U)` under four algorithmic curation regimes (`WinnerTakeAll_Top1`, `Trending_Majority`, `Diversity_Parity`, and `Softmax_Exploration`), two creator-feedback modes (`user_only` vs. `user_and_feed`), a deterministic (`ε = 0.0`) anchor block, and three controls (`C1–C3`).

- **Scale**: **32 configurations**, **928 state evaluations**, **24,128 exact IIT-4.0 `sia` calls** (all 26 non-trivial subsets `|S| >= 2` per state) in **471.45 s** (`--jobs 2`).
- **Software disclosure**: PyPhi 4.0 pinned at `1.2.1.dev1470+gb78d0e342` (`/workspace/obgs-venv/bin/python`), with the local `graphillion` stub (which does not affect `sia()` or subset `Φ_4` computations under default `partition_scheme="BI"`).
- **Controls**: **3 / 3 PASS** (`C1`, `C2`, `C3`).
- **Hypothesis verdicts**: **H1 SUPPORTED, H2 SUPPORTED, H3 REFUTED, H4 REFUTED, H5 REFUTED, H6 SUPPORTED** (3 Supported, 3 Refuted).

---

## Controls

| Control | Check | Result | Evidence |
| :--- | :--- | :--- | :--- |
| **C1** | Decoupled User (`P(U'=1) = 0.5`) across all 4 regimes (128 states) | **PASS** | `max Φ_4(full) = 0.000000`, `U` in `0 / 128` maximal complexes |
| **C2** | Symmetric `C1/C2/C3` permutation invariance (`cyclic_120`, `swap_102`) on `Φ_4 > 0` | **PASS** | `pos_checked = 32`, `max |ΔΦ_4| = 7.63e-17 < 1e-12` |
| **C3** | Analytical `α = 1.0` starvation (`C2, C3` zero causal effect on `F`) | **PASS** | `max Φ_4(full) = 0.000000`, `C2/C3` in `0 / 64` maximal complexes |

---

## Hypothesis Verdicts

| ID | Preregistered Claim | Verdict | Exact Numbers |
| :--- | :--- | :--- | :--- |
| **H1** | Winner-take-all `α: 1/3 -> 1.0` monotonically drops `Φ_4(full)` (`ρ <= -0.90`) and collapses to unique `{C1, F, U}` on `>= 50%` of states by `α >= 0.75` (100% at `α = 1.0`) | **SUPPORTED** | Spearman `ρ = -1.0000`; `{C1, F, U}` is unique maximal complex on **32 / 32 (100%)** states for every `α >= 0.45` (not just `>= 0.75`); `Φ_4(full) = 0.0` at `α = 1.0` with `0%` `C2/C3` inclusion |
| **H2** | `Diversity_Parity` beats `Trending_Majority` by `>= 2.0×` in mean `Φ_4(full)` and sustains unique 5-node complex on `>= 25%` vs `<= 10%` of states | **SUPPORTED** | `Diversity_Parity` mean `Φ_4(full) = 0.052225` (max `0.208898`), unique 5-node complex on **8 / 32 (25.0%)** states; `Trending_Majority` has **`0.000000`** on all 32 / 32 states (**0.0%** unique 5-node complex), collapsing to tied `{Ci, F, U}` triads (24/32) or `NONE` (8/32) |
| **H3** | Direct `F -> C_i` feedback (`user_and_feed`) drops mean `Φ_4(full)` across all 3 symmetric regimes and raises `|S| <= 3` subcore share | **REFUTED** | Refuted strictly because `Trending_Majority` was already `0.000000` (`0.0 < 0.0` is False). On the two regimes with positive `Φ_4(full)`, `user_and_feed` cut mean `Φ_4(full)` by **-77.18%** (`Diversity_Parity`: `0.052225 -> 0.011916`; `WTA 1/3`: `0.013983 -> 0.003191`) and **expelled User `U` from 100% of maximal complexes** (`{C1,F,U} -> {C1,F}`, `{C1,C2,C3,F,U} -> {C1,C2,C3,F}`) |
| **H4** | `Softmax_Exploration` has an interior optimum `T* ∈ (0.15, 3.00)` exceeding both endpoints by `>= 10%` | **REFUTED** | Strictly monotonic in `T`: `0.000000 (T=0.05) -> 0.013230 (T=10.0)`, peaking at the highest temperature `T = 10.0` (approaching uniform `α = 1/3` at `0.013983`). No interior `T*`; `{C1, F, U}` captures **32 / 32 (100%)** states at every finite `T <= 10.0` |
| **H5** | Deterministic `ε = 0.0` preserves strict ranking `XOR > MAJ > WTA(1.0) = 0` and `{C1, F, U}`-only collapse at `WTA(1.0)` | **REFUTED** | Refuted strictly on `MAJ > WTA(1.0)` because `Trending_Majority` has **`max Φ_4(full) = 0.000000`** on all 8/8 reachable states under `ε = 0.0` (and all 32/32 under `ε = 0.05`), tying `WTA(1.0) = 0.0`. `Diversity_Parity` reaches `0.250000` on **8 / 8 (100%)** reachable states, and `WTA(1.0)` collapses 100% to `{C1, F, U}` |
| **H6** | PyPhi 4.0 exhibits `>= 2` of 3 probed upstream issues on `n = 5` bottleneck TPMs | **SUPPORTED** | **3 / 3 probes triggered**: `116` negative-`sia.phi` permutation breaks, `3` `maximal_complex()` tie-breaking permutation breaks, and `58.43×` `cm=None` slowdown on `WTA(1.0)` |

---

## Key Empirical Tables

### 1. Winner-Take-All Concentration Sweep (`user_only`, `ε = 0.05`, 32 states)

| `α` | Mean `max(0, Φ_4(full))` | Max `Φ_4(full)` | Unique `{C1,F,U}` MC | Dominant Complex(es) |
| ---: | ---: | ---: | ---: | :--- |
| `0.3333` | `0.013983` | `0.055930` | `0.0%` | Symmetric ties among `{C1,F,U}`, `{C2,F,U}`, `{C3,F,U}` (32/32) |
| `0.4500` | `0.011356` | `0.045423` | **`100.0%`** | `{C1,F,U}` unique (32/32) |
| `0.5500` | `0.009170` | `0.036679` | **`100.0%`** | `{C1,F,U}` unique (32/32) |
| `0.6500` | `0.007041` | `0.028163` | **`100.0%`** | `{C1,F,U}` unique (32/32) |
| `0.7500` | `0.004966` | `0.019865` | **`100.0%`** | `{C1,F,U}` unique (32/32) |
| `0.8500` | `0.002943` | `0.011773` | **`100.0%`** | `{C1,F,U}` unique (32/32) |
| `0.9500` | `0.000969` | `0.003877` | **`100.0%`** | `{C1,F,U}` unique (32/32) |
| `1.0000` | `0.000000` | `0.000000` | **`100.0%`** | `{C1,F,U}` unique (32/32); `C2, C3` excluded 100% |

Any slight bias above exact symmetry (`α = 0.45` vs `0.333`) immediately breaks the 3-way creator symmetry and hands **100%** of maximal complexes to the single favored triad `{C1, F, U}`.

### 2. Curation Regimes & Creator-Feedback Comparison (`ε = 0.05`, 32 states)

| Regime | Feedback Mode | Mean `Φ_4(full)` | Max `Φ_4(full)` | Unique 5-Node MC | Maximal Complex Distribution |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `Diversity_Parity` | `user_only` | `0.052225` | `0.208898` | **`25.0%` (8/32)** | `C1C2C3FU`: 8, `NONE`: 24 |
| `Diversity_Parity` | `user_and_feed` | `0.011916` | `0.190663` | `0.0%` (0/32) | **`C1C2C3F`**: 8, `NONE`: 24 (**User `U` expelled**) |
| `Trending_Majority` | `user_only` | `0.000000` | `0.000000` | `0.0%` (0/32) | Tied `{Ci,F,U}` pairs: 24, `NONE`: 8 |
| `Trending_Majority` | `user_and_feed` | `0.000000` | `0.000000` | `0.0%` (0/32) | Tied **`{Ci,F}`** pairs: 24, `NONE`: 8 (**User `U` expelled**) |
| `WTA (α = 0.65)` | `user_only` | `0.007041` | `0.028163` | `0.0%` (0/32) | `C1FU`: 32 |
| `WTA (α = 0.65)` | `user_and_feed` | `0.001607` | `0.025705` | `0.0%` (0/32) | **`C1F`**: 32 (**User `U` expelled**) |

**Core structural finding on feedback**: When creators chase the feed's trending signal directly (`user_and_feed`), the direct `C_i <-> F` feedback loop outscores every loop routed through the user `U`, expelling `U` from **100%** of positive maximal complexes across all regimes—even under `Diversity_Parity`, where the winning complex shrinks from `{C1, C2, C3, F, U}` to `{C1, C2, C3, F}`.

### 3. Softmax Exploration Temperature Sweep (`user_only`, `ε = 0.05`, `s = (1.0, 0.5, 0.0)`)

| `T` | Weights `(w1, w2, w3)` | Mean `Φ_4(full)` | Max `Φ_4(full)` | Unique `{C1,F,U}` MC |
| ---: | :--- | ---: | ---: | ---: |
| `0.05` | `(0.99995, 0.00005, 0.00000)` | `0.000000` | `0.000000` | `100.0%` |
| `0.15` | `(0.96443, 0.03437, 0.00120)` | `0.000047` | `0.000189` | `100.0%` |
| `0.30` | `(0.81757, 0.15447, 0.02796)` | `0.001131` | `0.004522` | `100.0%` |
| `0.50` | `(0.66524, 0.24473, 0.09003)` | `0.003546` | `0.014184` | `100.0%` |
| `0.80` | `(0.54358, 0.29098, 0.16544)` | `0.006299` | `0.025196` | `100.0%` |
| `1.50` | `(0.44907, 0.32177, 0.22916)` | `0.009396` | `0.037584` | `100.0%` |
| `3.00` | `(0.39007, 0.33022, 0.27971)` | `0.011558` | `0.046233` | `100.0%` |
| `10.00` | `(0.35015, 0.33307, 0.31678)` | `0.013230` | `0.052920` | `100.0%` |

---

## PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`)

We inspected PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`) on our `n = 5` winner-take-all, majority, parity, and softmax TPMs and logged five concrete findings in `results/pyphi_audit.json`:

1. **`PYPHI-BOTTLENECK-01` (High) — `cm=None` all-ones CM defeats `connectivity.is_strong()` (`pyphi/network.py:94–106; pyphi/new_big_phi/__init__.py:297–413`):**
   - On starved `WinnerTakeAll_Top1(α = 1.0)` (5 true edges), `Network(tpm, cm=None)` builds a 25-edge all-ones CM and runs a **58.43× slowdown** (`0.17552s` vs `0.00300s` on 4 states) to return `0.0`; on float-underflowed `Softmax(T = 0.01)` (5 true edges), the slowdown is **23.53×**.
   - Relatedly, on `Softmax(T = 0.05)` (`w = (0.999955, 4.54e-5, 2.06e-9)`), exact `!=` in `infer_cm()` retains all 7 edges, causing `sia()` to spend **6.296s** across 4 states (**2,099× slower** than `α = 1.0`) to return `Φ_4 = 3.18e-10` bits.
2. **`PYPHI-BOTTLENECK-02` (High) — Negative `sia.phi` short-circuiting breaks permutation & partition-order invariance (`pyphi/new_big_phi/__init__.py:297–413`):**
   - Negative `sia.phi` occurred on **404 / 928** full-system evaluations and **2,086** subset evaluations (worst `-0.712035` bits).
   - Under `C2` symmetric `C1/C2/C3` permutations, negative `sia.phi` broke exact permutation invariance on **116** evaluations by up to **`0.712035` bits** (e.g., `Trending_Majority` state `10000`: `-0.712035` vs `0.0` under cyclic permutation `(1, 2, 0, 3, 4)`).
   - Reversing the 1,061-partition list on `Trending_Majority` state `10000` changed `sia.phi` from `-0.712035` to `-0.116588` (**`0.595447` bits**).
3. **`PYPHI-BOTTLENECK-03` (Medium) — `maximal_complex()` silent tie-dropping breaks `C1/C2/C3` permutation invariance (`pyphi/new_big_phi/__init__.py:578–582`):**
   - Across **108** tied states, `maximal_complex()` silently returns one arbitrary tied complex. On `WTA (α = 1/3)` state `00000` (exact 3-way tie at `0.184966` bits), it returns `C3FU` on the base network vs `C1FU` after cyclic permutation (`3 / 24` probed states broke invariance).
4. **`PYPHI-BOTTLENECK-04` (Medium) — `NullPhiStructure` `AttributeError` on decoupled states (`pyphi/new_big_phi/__init__.py:578–582`):**
   - On **8 / 8 (100%)** probed decoupled-user states, `maximal_complex()` returned `NullPhiStructure`, raising `AttributeError` on `.node_indices`.
5. **`PYPHI-BOTTLENECK-05` (Low/Info) — `system_intrinsic_information()` ties (`pyphi/new_big_phi/__init__.py:32–62`):**
   - Cause/effect `system_state` ties appeared on **392 / 928 (42.2%)** state evaluations, though across all 12 probed symmetric states `sia.phi` showed `0.0` spread across tied `system_state` choices.

## Reproduction

```bash
python -m org_frontier.studies.gatekeeper_attention_bottleneck_n5.study --jobs 2
python ci/reproduce.py gatekeeper-attention-bottleneck-n5-quick
```
