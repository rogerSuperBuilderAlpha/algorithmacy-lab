# Findings — Formal vs. Informal Channels: Shadow Work & Backchannel Coordination (n = 4)

**Study:** `org_frontier/studies/shadow_work_informal_channels_n4/`  
**Run date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via `pyphi` `1.2.1.dev1470+gb78d0e342` (`PRECISION = 13`, stub `graphillion` disclosed; all 16 states × 11 subsets with `|S| >= 2`).  
**Scale:** **158 cells × 16 states × 11 subsets = 27,808 exact IIT-4.0 `sia` evaluations** in **167.38 s** (`--jobs 2`), with baseline noise `ε = 0.05`.  
**Source artifacts:** `results/summary.json`, `results/pyphi_audit.json`, `study.py`.

---

## 1. Executive Summary & Verdicts

| Check | Verdict | Key Empirical Result |
|---|---|---|
| **C1** (`β = 0` formal-only boundary) | **PASS** | `Φ_4(W1W2PB) = 0` on **96 / 96** states; `B` in **0 / 96** maximal complexes; `W1W2P` positive in **6 / 6** pairs. |
| **C2** (`β = 1` shadow-only boundary) | **PASS** | `Φ_4(W1W2PB) = 0` on **96 / 96** states; `P` in **0 / 96** maximal complexes; `W1W2B` positive in **6 / 6** pairs. |
| **C3** (`W1 <-> W2` positive-`Φ` symmetry) | **PASS** | Max positive-`Φ` discrepancy across all 158 cells: **`2.637e-16`**. |
| **C4** (`P <-> B` `β = 0.5` positive-`Φ` symmetry) | **PASS** | Max positive-`Φ` discrepancy across `Aligned_Backup` `β = 0.5` (48 states): **`1.110e-15`**. |
| **H1** (Formal→shadow migration & `>= 80%` wins) | **Refuted (R)** | Exact `β* = 0.50` mean-`Φ` crossover holds in **3 / 3** rules (`XOR` hits **100%** wins at `β <= 0.45` and `β >= 0.55`), but monotone `AND`/`OR` only win **16.7% (2 / 12)** states as 3-node triads because bilateral worker-channel dyads (`W1P`, `W2P`) capture **83.3% (10 / 12)** states. |
| **H2** (Redundant backup splits 4-node hybrid at `β = 0.5`) | **Refuted (R)** | Under `Aligned_Backup (XOR)` at `β = 0.5`, the 4-node hybrid `W1W2PB` is the unique maximal complex on **50.0% (4 / 8)** of positive states (`max Φ = 0.5932`, `mean = 0.1483 > 0.1383`), beating the `< 25%` ceiling. On `AND`/`OR`, `W1W2PB` spikes **2.69×** to `1.1798` bits (`8.3%` unique wins). |
| **H3** (`Override_Workaround` forges 4-node hybrid at `β = 0.5`) | **Refuted (R)** | Clashing rules *crush* 4-node hybrid integration: at `β = 0.5`, `AND_vs_XOR` reaches only `max Φ = 0.2163` (**5.45×** below `Aligned_Backup(AND)`'s `1.1798`) with **0.0% (0 / 16)** unique wins; `AND_vs_OR` reaches `0.2261` with **12.5% (2 / 16)** unique wins. |
| **H4** (Parity workaround lowers `β* <= 0.45`) | **Refuted (R)** | In `AND_vs_XOR`, mean positive `Φ` crosses at **`β* = 0.50`** (`0.0753 vs 0.0698` at `β = 0.45`; `0.0635 vs 0.1383` at `β = 0.50`). However, *state-level* shadow wins start immediately at `β = 0.10` (**21.4%** `W1W2B` vs **14.3%** `W1W2P`). |
| **H5** (Two-way enforcement triggers `{P, B}` governance dyad) | **Supported (S)** | Both `TwoWay_Inhibit` and `TwoWay_Align` lock into a worker-excluding `{P, B}` governance-only dyad on **100.0% (192 / 192)** of positive states at `μ >= 0.75` (and **75%–100%** already at `μ = 0.50`), whereas `OneWay` surveillance produces **0.0% (0 / 144)** `{P, B}` capture everywhere. |
| **H6** (PyPhi 4.0 upstream stress on `β = 0.5` & full grid) | **Supported (S)** | All three sub-checks confirmed: **4 / 4 (100%)** silent tie drops + relabel flips on `β = 0.5`, negative `sia.phi` in **146 / 158 (92.41%)** cells causing **2,842** `W1 <-> W2` and **28** `P <-> B` symmetry breaks, and `system_state` ties on **6,149 / 27,808 (22.11%)** evaluations. |

**Tally:** `H1 R, H2 R, H3 R, H4 R, H5 S, H6 S` (4 / 4 controls PASS).

---

## 2. Mode 1 — `Aligned_Backup`: Redundant Resonance vs. Monotone Dyadic Fragmentation

When formal platform `P` and informal backchannel `B` run the **same** coordination rule (`f_P = f_B`):

| Rule | `β = 0.0` `W1W2P` mean / win | `β = 0.3` `W1W2P` mean / win | `β = 0.5` `W1W2PB` max / win | `β = 0.5` `W1W2P`=`W1W2B` mean | `β = 0.7` `W1W2B` mean / win | `β = 1.0` `W1W2B` mean / win |
|---|---:|---:|---:|---:|---:|---:|
| **AND** | 0.1917 / 16.7% | 0.1114 / 16.7% | **1.1798** / 8.3% | 0.0635 | 0.1114 / 16.7% | 0.1917 / 16.7% |
| **OR** | 0.1917 / 16.7% | 0.1114 / 16.7% | **1.1798** / 8.3% | 0.0635 | 0.1114 / 16.7% | 0.1917 / 16.7% |
| **XOR** | 0.2193 / **100.0%** | 0.2041 / **100.0%** | **0.5932** / **50.0%** | 0.1383 | 0.2041 / **100.0%** | 0.2193 / **100.0%** |

Key findings:
1. **Exact `β* = 0.50` mean-`Φ` crossover** holds for all three rules (`AND`, `OR`, `XOR`): `W1W2P` leads for every `β < 0.5`, ties exactly at `β = 0.5`, and cedes to `W1W2B` for every `β > 0.5`.
2. **Monotone dyadic fragmentation (`H1` refuted):** Even at `β = 0` (zero backchannel), `AND` and `OR` only integrate the 3-node triad `W1W2P` as the unique maximal complex on **2 / 12 (16.7%)** positive states (the congruent activation states). On the remaining **10 / 12 (83.3%)** positive states, bilateral dyads `W1P` (4 unique), `W2P` (4 unique), and `{W1P, W2P}` ties (2) outscore the triad. By contrast, parity (`XOR`) keeps `W1W2P` at **100% (8 / 8)** for all `β <= 0.45` and flips cleanly to `W1W2B` at **100% (8 / 8)** for all `β >= 0.55`.
3. **Aligned-channel resonance at `β = 0.5` (`H2` refuted):** Rather than splitting integration, balanced reliance on two *aligned* channels triggers a sharp spike in 4-node `Φ_4(W1W2PB)` right at `β = 0.5`: jumping from `0.4394` (`β = 0.45`) to **`1.1798` bits** (`β = 0.50`) on `AND`/`OR` (**2.69×**), and from `0.2209` (`β = 0.45`) to **`0.5932` bits** on `XOR`, where `W1W2PB` captures **4 / 8 (50.0%)** positive states as the unique maximal complex (the other 4 / 8 are exact `{W1W2P, W1W2B}` ties at `0.2199` bits).

---

## 3. Mode 2 — `Override_Workaround`: Rule Clash Destroys the 4-Node Hybrid

When the informal backchannel `B` runs a different rule from the formal platform `P`:

| Pair (`P` vs `B`) | `β*` (mean-`Φ` crossover) | `β = 0.5` `W1W2PB` max / win | Peak `W1W2PB` max (at `β`) | `β = 0.1` `W1W2B` vs `W1W2P` unique wins | `β = 0.5` `W1W2B` vs `W1W2P` mean `Φ` |
|---|---:|---:|---:|---:|---:|
| **`AND_vs_XOR`** | **0.50** | 0.2163 / **0.0%** | 0.2646 (`β = 0.60`) | **21.4%** vs 14.3% | **0.1383** vs 0.0635 (2.18×) |
| **`AND_vs_OR`** | **0.55** | 0.2261 / 12.5% | 0.2765 (`β = 0.40, 0.60`) | 7.1% vs 14.3% | 0.0635 vs 0.0635 (tie) |
| **`OR_vs_XOR`** | **0.50** | 1.1242 / 6.3% | 1.1242 (`β = 0.50`) | 7.1% vs 14.3% | **0.1383** vs 0.0635 (2.18×) |

Key findings:
1. **Workaround fragmentation (`H3` refuted):** Pairing rigid bureaucracy (`P = AND`) with a parity workaround (`B = XOR`) yields **0.0% (0 / 16)** unique 4-node hybrid wins across **every single one of the 17 tested `β` values** (`max Φ_4(W1W2PB) = 0.2163` at `β = 0.5`, **5.45× lower** than `Aligned_Backup(AND)`). Pairing `AND` with `OR` reaches only `0.2261` (`12.5%` unique wins). Incompatible channel logics prevent workers from fusing `P` and `B` into a unified 4-node core.
2. **Early state-level shadow capture despite `β* = 0.50` mean crossover (`H4` refuted):** In `AND_vs_XOR`, mean positive `Φ_4` does not cross until `β* = 0.50` (at `β = 0.45`, `W1W2P = 0.0753` narrowly beats `W1W2B = 0.0698`). Yet because `XOR` integrates on worker-disagreement states where `AND` is inert, `W1W2B` already beats `W1W2P` in *unique state wins* at `β = 0.10` (**21.4%** vs **14.3%**), jumping to **31.3%** vs **12.5%** at `β = 0.50`.

---

## 4. Mode 3 — `Formal_Enforcement`: Two-Way Crackdown Expels the Workers

Sweeping surveillance/enforcement coupling `μ ∈ {0.25, 0.50, 0.75, 1.00}` across `β ∈ {0.3, 0.5, 0.8}` on `Aligned_AND` and `Workaround_AND_XOR`:

| Enforcement Regime | `PB` unique win % (`μ = 0.25`) | `PB` unique win % (`μ = 0.50`) | `PB` unique win % (`μ >= 0.75`) | `W1W2PB` unique win % (`μ = 1.00`) | Causal Outcome |
|---|---:|---:|---:|---:|---|
| **`OneWay`** (`B -> P` only) | 0.0% | 0.0% | **0.0%** (0 / 144) | 0%–100% (state/β-dependent) | No `{P, B}` dyad; at `β = 0.3, μ = 1.0` (`AND_vs_XOR`), relay loop `W->B->P->W` reaches **100%** 4-node `W1W2PB`; at `β >= 0.5, μ = 1.0`, collapses to **100%** shadow `W1W2B`. |
| **`TwoWay_Inhibit`** (`B -> P` + crackdown `1 - P`) | 0%–25% | **75%–88%** | **100.0%** (192 / 192) | **0.0%** (`max Φ = 0.00`) | Complete **`{P, B}` governance-only dyad**; both workers `W1, W2` expelled from the maximal complex. |
| **`TwoWay_Align`** (`B -> P` + co-optation `P`) | 0%–44% | **75%–100%** | **100.0%** (192 / 192) | **0.0%** (`max Φ = 0.00`) | Identical **100% `{P, B}` governance-only dyad** capture at `μ >= 0.75`, whether enforcement suppresses or co-opts `B`. |

**Organizational punchline (`H5` supported):** Active two-way formal enforcement against shadow channels—whether punitive crackdown (`TwoWay_Inhibit`) or co-optive alignment (`TwoWay_Align`)—does **not** restore a unified 4-node organization. Instead, once enforcement coupling reaches `μ >= 0.50`, the platform and backchannel lock into a self-referential **`{P, B}` governance-only dyad** that captures **75%–100%** of states at `μ = 0.50` and **100.0% (384 / 384 states across both two-way regimes)** at `μ >= 0.75`, rendering the actual workers `W1, W2` causally peripheral.

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Per our standing PyPhi audit rule, we audited `pyphi` `1.2.1.dev1470+gb78d0e342` across all 27,808 evaluations and the `β = 0.5` `P <-> B` symmetry plane:

1. **`PYPHI-SW-01` (High) — `maximal_complex()` silent tie-dropping & node-order bias (`pyphi/new_big_phi/__init__.py:578-582`):**  
   On `AB_XOR_b0.50`, **4 / 4 (100%)** states with an exact `{W1W2P, W1W2B}` tie (`Φ = 0.219925`, states `(0,0,1,0)`, `(1,1,1,0)`, `(0,0,0,1)`, `(1,1,0,1)`) have their tie silently dropped by Python's `max()`, returning `W1W2B`. Relabeling nodes `(W1, W2, P, B) -> (W1, W2, B, P)` **flips the returned complex on 4 / 4 (100%) states** from `W1W2B` to `W1W2P`.
2. **`PYPHI-SW-02` (High) — Negative `sia.phi` breaks exact permutation invariance (`pyphi/new_big_phi/__init__.py:297-413`):**  
   Negative `sia.phi < -1e-12` occurred in **146 / 158 (92.41%)** cells (**5,558 / 27,808 = 19.99%** of all calls; worst **`-1.034606` bits** on `AB_OR_b1.00`, state `(1,0,1,0)`, `W1W2B`). While positive `Φ > 0` preserved `W1 <-> W2` and `P <-> B` symmetry to `<= 1.11e-15`, negative `sia.phi` broke exact `W1 <-> W2` symmetry **2,842 times** (up to **`1.034606` bits**) and `P <-> B` symmetry at `β = 0.5` **28 times** (up to **`0.372442` bits**).
3. **`PYPHI-SW-03` (Medium) — `system_state` tie multiplicity & `sia.phi` divergence (`pyphi/new_big_phi/__init__.py:140-260`):**  
   Cause or effect `system_state` ties (`>= 2`) appeared on **6,149 / 27,808 (22.11%)** evaluations (`5,549` cause ties, `1,258` effect ties). On `AB_AND_b0.50`, **8 / 16** states had tied `(cause, effect)` pairs returning different `sia.phi` values (`0.0` vs `-0.236052` or `-0.251673`, max spread **`0.251673` bits**).
4. **`PYPHI-SW-04` (Medium) — `Network(tpm, cm=None)` all-ones CM slowdown (`pyphi/network.py:93-105`):**  
   At `β = 0` (`AB_AND_b0.00`, where `B` is a read-only sink), omitting `cm` builds an all-ones CM that defeats `connectivity.is_strong()`, causing an **18.87× slowdown** (**459.75 ms** vs **24.36 ms** across 16 states). (`PRECISION = 6` vs `13` had **0** divergences on the `β = 0.5` plane, and `ExplicitTPM.infer_cm()` matched the analytical CM on **158 / 158** cells.)

---

## 6. Reproducibility

- **Full run (158 cells, ~167 s):**  
  `PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.shadow_work_informal_channels_n4.study --jobs 2`
- **Fast CI gate (39 cells, ~25 s):**  
  `/workspace/obgs-venv/bin/python ci/reproduce.py shadow-work-informal-channels-n4-quick`
