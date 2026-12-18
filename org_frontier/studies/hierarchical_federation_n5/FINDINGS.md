# Findings: Hierarchical / Federated Two-Tier Platforms (`hierarchical_federation_n5`)

**Date:** 2026-12-17  
**Branch:** `study/dec17-hierarchical-federation-n5`  
**Software & Environment:** Exact IIT 4.0 via PyPhi (`1.2.1.dev1470+gb78d0e342`, Python 3.13, `PRECISION = 13`, `SHORTCIRCUIT_SIA = True`, stub `graphillion` module—not invoked by `sia`).  
**Scale:** 125 configurations × 32 states × 26 non-trivial subsets (`|S| >= 2`) = **4,000** full 5-node state evaluations and **104,000** exact subset `sia` outcomes (**54,756** live PyPhi `sia` calls + exact symmetry expansion verified to `0.0` positive-`Phi` error), completed in **809.37s** with `--jobs 2`.

---

## 1. Executive Summary & Hypothesis Verdicts

We tested how four canonical 5-node two-tier organizational architectures—**`Tree`** (`A1 <-> L1 <-> P <-> L2 <-> A2`), **`Bridged-Managers`** (`Tree + L1 <-> L2`), **`Bridged-Workers`** (`Tree + A1 <-> A2`), and **`Ring-with-Hub`** (`Tree + L1 <-> L2 + A1 <-> A2`)—integrate under exact IIT 4.0 across four coordination rules (`COPY_MAJ`, `AND`, `XOR`, `NOISY_OR`), three cross-tier coupling regimes (`Balanced`, `Top-Down`, `Bottom-Up`), lateral coupling strengths (`beta in {0.4, 0.8}`), coupling ramps (`alpha in {0.3, 0.6, 0.9, 1.0}`), execution noise (`eps in {0.01, 0.05, 0.15, 0.30}`), and the deterministic limit (`eps = 0.0`).

**All 5 Controls Pass (C1–C5 PASS).**  
**Hypothesis Tally: H1 S, H2 R, H3 S, H4 S, H5 R, H6 S (4 Supported, 2 Refuted).**

| ID | Hypothesis | Verdict | Key Empirical Evidence |
|---|---|---|---|
| **H1** | Strict `Tree` fractures locally (`WHOLE_5 < 25%`, ratio `< 0.50`) | **S** | `WHOLE_5` wins in **0 / 384 (0.0%)** positive states; mean `whole/top` ratio = **0.0887**; local dyads `{A1,L1}|{A2,L2}` win **58.9%** of states. |
| **H2** | `Bridged-Managers` collapses onto `{L1,P,L2}` (`+15 pp` over `Tree`, `> Bridged-Workers`) | **R** | On `Balanced, beta=0.8`, `{L1,P,L2}` rises from **4.69%** (`Tree`) to **7.81%** (`+3.12 pp`, below `+15 pp` bar; beats `Bridged-Workers` `0.78%`). Manager bridging lifts `{L1,P,L2}` on `COPY_MAJ` (`0.0% -> 18.8%`) but flips `XOR` onto the 2-node lateral dyad `{L1,L2}` (**43.8%**). |
| **H3** | `Bridged-Workers` beats `Tree` & `Bridged-Managers` on `whole_phi` and `WHOLE_5` dominance | **S** | Mean `whole_phi_pos`: **0.043973** (`Bridged-Workers`) vs **0.029100** (`Tree`, `+51.1%`) and **0.023046** (`Bridged-Managers`, `+90.8%`). `WHOLE_5` occupancy: **5.21%** vs **0.00%** and **1.04%**. On `Balanced XOR`, `WHOLE_5` wins **50.0% (16/32)** of states (mean **0.2741** bits). |
| **H4** | `Ring-with-Hub` beats `Tree` on `whole_phi` yet `WHOLE_5 < 50%` | **S** | Mean `whole_phi_pos`: **0.030072** > **0.029100** (`Tree`), yet `WHOLE_5` wins only **2.86%** of positive states; lateral dyads (**58.9%**), `{L1,P,L2}` (**6.8%**), and `RING_4` (**2.3%**, up to **15.6%** on `Balanced XOR`) steal exclusion dominance. |
| **H5** | `XOR` beats `AND` & `NOISY_OR` by `>= +0.05` bits and higher `whole > 0` share | **R** | `XOR` mean `whole_phi_pos` = **0.071754** vs **0.021758** (`AND`, `NOISY_OR`)—a **3.30×** relative lead and **3.27×** higher `whole > 0` share (**25.5%** vs **7.8%**), but the absolute margin is **+0.049996 bits**, missing `+0.050000` by `4e-6` bits. |
| **H6** | Balanced coupling beats asymmetric hierarchies, and noise decays monotonically (`>= 6/8`, `>= 50%` drop in `8/8`) | **S** | `Balanced` (**0.073756**) beats `Bottom-Up` (**0.012263**, **6.0×**) and `Top-Down` (**0.008624**, **8.6×**). Noise decays strictly monotonically in **8 / 8** series with **73.5%–88.3%** decline from `eps = 0.01` to `0.30`. |

---

## 2. Core Architectural Findings

### 2.1 Pooled Main Factorial by Architecture (`4 rules × 3 regimes`, `beta = 0.8` on bridged/ring, 384 states each)

| Architecture | Mean `whole_phi_pos` | `whole > 0` | `WHOLE_5` Top | `MGMT_TRIAD` Top | `LOCAL_DYAD` Top | `BRANCH_TRIAD` Top | `RING_4` Top | `LATERAL_DYAD` Top |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Tree` | 0.029100 | 16.1% | 0.0% | 2.3% | **58.9%** | 4.7% | 0.0% | 0.0% |
| `Bridged-Managers` | 0.023046 | 12.5% | 1.0% | 5.7% | **43.2%** | 4.2% | 1.0% | 20.8% |
| `Bridged-Workers` | **0.043973** | 10.2% | **5.2%** | 0.5% | 14.1% | 0.0% | 3.1% | **43.2%** |
| `Ring-with-Hub` | 0.030072 | 11.2% | 2.9% | 6.8% | 10.4% | 0.0% | 2.3% | **58.9%** |

**Three structural laws emerge:**
1. **Strict hierarchies (`Tree`) never integrate at the organizational scale:** Even when `whole_phi > 0` (16.1% of states, up to `1.0891` bits on unanimous `AND`/`NOISY_OR`), a 2-node local dyad (`{A1,L1}` or `{A2,L2}`) or 3-/4-node branch subset strictly outscores the 5-node whole in **100% (384/384)** of Main Factorial states.
2. **Bridging managers (`L1 <-> L2`) *reduces* whole-federation integration by 20.8%:** Adding a horizontal link at the middle tier leaves workers `A1, A2` as pendant leaves while creating a tight lateral shortcut `{L1, L2}` (20.8% main-complex occupancy). Instead of unifying the 5-node federation, middle-tier bridging pulls integration inward onto `{L1, L2}` or `{L1, P, L2}`.
3. **Bridging workers (`A1 <-> A2`) is the only lateral link that unifies the 5-node whole:** Closing the outer 5-cycle eliminates all pendant leaves without introducing a 3-cycle shortcut. `Bridged-Workers` achieves the highest mean `whole_phi_pos` (**0.043973**), the highest peak `whole_phi` (**2.2188** bits on unanimous `AND`/`NOISY_OR`), and **50.0%** `WHOLE_5` dominance on `Balanced XOR`. Adding `L1 <-> L2` on top (`Ring-with-Hub`) *hurts* `whole_phi_pos` by **-31.6%** relative to `Bridged-Workers`—and under `COPY_MAJ`, collapses `Ring-with-Hub` `whole_phi_pos` by **10.8×** (`0.0325 -> 0.0030` bits, and exact `0.0000` at `eps = 0`) because 3-input majority at `L1, L2` renders HQ `P` causally redundant whenever `A1` and `L2` agree.

### 2.2 Balanced Slice (`alpha_up = alpha_down = 0.9, beta = 0.8, eps = 0.05`)

| Architecture | Rule | Mean `whole` | Max `whole` | Mean `top` | `WHOLE_5` | `MGMT` | `LOCAL` | `BRANCH` | `RING_4` | `LATERAL` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Tree` | `COPY_MAJ` | 0.0325 | 0.2601 | 0.3150 | 0.0% | 0.0% | 50.0% | 0.0% | 0.0% | 0.0% |
| `Tree` | `AND`/`OR` | 0.0368 | 1.0891 | 0.3029 | 0.0% | 0.0% | 71.9% | 0.0% | 0.0% | 0.0% |
| `Tree` | `XOR` | 0.1544 | 0.3928 | 0.2379 | 0.0% | 18.8% | 31.2% | 50.0% | 0.0% | 0.0% |
| `Bridged-Managers` | `COPY_MAJ` | 0.0242 | 0.3467 | 0.3307 | 0.0% | 18.8% | 68.8% | 0.0% | 0.0% | 6.2% |
| `Bridged-Managers` | `AND`/`OR` | 0.0351 | 1.1198 | 0.2691 | 0.0% | 6.2% | 46.9% | 6.2% | 0.0% | 6.2% |
| `Bridged-Managers` | `XOR` | 0.0964 | 0.3929 | 0.1854 | 0.0% | 0.0% | 6.2% | 37.5% | 0.0% | 43.8% |
| `Bridged-Workers` | `COPY_MAJ` | 0.0313 | 0.5007 | 0.3266 | 6.2% | 0.0% | 37.5% | 0.0% | 0.0% | 18.8% |
| `Bridged-Workers` | `AND`/`OR` | 0.0702 | **2.2188** | 0.2444 | 3.1% | 0.0% | 50.0% | 0.0% | 0.0% | 12.5% |
| `Bridged-Workers` | `XOR` | **0.2741** | 1.0706 | 0.3031 | **50.0%** | 3.1% | 0.0% | 0.0% | 9.4% | 25.0% |
| `Ring-with-Hub` | `COPY_MAJ` | 0.0030 | 0.0478 | 0.3084 | 0.0% | 18.8% | 25.0% | 0.0% | 12.5% | 43.8% |
| `Ring-with-Hub` | `AND`/`OR` | 0.0379 | 1.2107 | 0.2313 | 0.0% | 9.4% | 43.8% | 0.0% | 0.0% | 25.0% |
| `Ring-with-Hub` | `XOR` | 0.2043 | 1.0164 | 0.2584 | 34.4% | 0.0% | 6.2% | 0.0% | 15.6% | 6.2% |

---

## 3. Coupling Regimes, Noise Sweep, and Deterministic Limit

- **Asymmetric hierarchies collapse integration:** Pooling all 4 architectures × 4 rules (`beta = 0.8`), `Balanced (0.9, 0.9)` averages **0.073756** bits, whereas `Bottom-Up (0.9, 0.4)` drops **6.0×** to **0.012263** and `Top-Down (0.4, 0.9)` drops **8.6×** to **0.008624**.
- **Coupling ramp (`alpha in {0.3, 0.6, 0.9, 1.0}`):** `Bridged-Workers XOR` exhibits a sharp superlinear onset: `0.0035 -> 0.0226 -> 0.2741 -> 0.4144` bits (with `WHOLE_5` dominance jumping `0% -> 3% -> 50% -> 50%`). By contrast, `Ring-with-Hub COPY_MAJ` peaks at `alpha = 0.6` (**0.0043**) and *declines* to **0.0023** at `alpha = 1.0`.
- **Noise sweep (`eps in {0.01, 0.05, 0.15, 0.30}`):** Strictly monotonic decay across **8 / 8** `(architecture, rule)` series, losing **73.5%–88.3%** of `whole_phi_pos` by `eps = 0.30`.
- **Deterministic limit (`eps = 0.0, alpha = 1.0, beta = 1.0`):** Under `XOR`, `Tree`, `Bridged-Workers`, and `Ring-with-Hub` all achieve **100.0%** `WHOLE_5` dominance on reachable positive states (`0.2500`, `0.5000`, `0.5000` mean `whole_phi`, peak `1.0000`), whereas `Bridged-Managers XOR` remains at **0.0%** `WHOLE_5` dominance. Under `COPY_MAJ`, `Ring-with-Hub` collapses to **0.0000** identically across all 32 states.

---

## 4. Controls Verification (C1–C5)

- **C1 (Decoupled Upward, `alpha_up = 0.0`): PASS.** `Tree` has `top_phi = 0.0` across all 32 states; `P` appears in **0** positive-`Phi` subsets in any architecture; `Bridged-Managers` activates only `{L1,L2}` and `Bridged-Workers` activates only `{A1,A2}`.
- **C2 (Decoupled Downward, `alpha_down = 0.0`): PASS.** `Tree` has `top_phi = 0.0` across all 32 states; `P` appears in **0** positive-`Phi` subsets in any architecture.
- **C3 (Pure Product Noise): PASS.** `max_top_phi = 0.0` and `min_neg_phi = 0.0` across all 32 × 26 evaluations.
- **C4 (`beta = 0` Algebraic Reduction): PASS.** `max |Delta TPM| = 0.0` across all 4 rules and all 3 lateral architectures vs `Tree`.
- **C5 (Mirror-Symmetry TPM Invariance): PASS.** `max |Delta TPM| = 0.0` across all 125 configs; **0** positive-`Phi` mirror breaks in PyPhi across all 6 full-32-state audited configs (313 negative-`Phi` breaks logged below).

---

## 5. Mandatory PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

All structured findings, file/line references, and minimal reproducers are recorded in `results/pyphi_audit.json`:

1. **`PYPHI-HF5-01` (NEW, Medium) — Exact `0 <-> 1` bit-flip duality breaks `sia.phi` on negative-`Phi` states even with identical node ordering** (`pyphi/new_big_phi/__init__.py:297–413`): On `Bridged-Managers` (`alpha_up=alpha_down=0.9, beta=0.8, eps=0.05`), `AND` at state `(0,1,0,1,0)` and its exact bit-flip dual `NOISY_OR` at `(1,0,1,0,1)` on subset `(1,2,3)` (`L1+P+L2`) produce `sia.phi = -0.213547` vs `-0.151389` (**`diff = 0.062157` bits**, 2/832 pairs; **0** breaks on `Phi > 0`). Root cause: bit-flipping reverses the lexicographical order of the two tied maximal cause states (`(1,1,0),(0,1,1)` vs `(1,0,0),(0,0,1)`), so `sia()` selects non-dual cause states first and `SHORTCIRCUIT_SIA` exits on opposite directional cuts (`L1 <- PL2` vs `L1 -> PL2`).
2. **`PYPHI-HF5-02` (Confirmed, Medium) — Left-right node-permutation symmetry breaks on negative-`Phi` states** (`pyphi/new_big_phi/__init__.py:297–413`): **313** negative-`Phi` breaks across 6 full-32-state configs (max diff **0.882900** bits; **0** positive-`Phi` breaks). Overall, **24,007** negative-`Phi` events occurred across 112/125 configs (min `-0.945735` bits).
3. **`PYPHI-HF5-03` (Confirmed, Medium) — `maximal_complex()` silently drops exact ties** (`pyphi/new_big_phi/__init__.py:578–582`): On `Tree COPY_MAJ Balanced` state `(0,0,0,0,0)`, `A1+L1+P+L2` and `L1+P+L2+A2` tie exactly at `0.27214954` bits, yet `maximal_complex()` silently returns only `L1+P+L2+A2`.
4. **`PYPHI-HF5-04` (Low-Medium) — Default `Network(tpm, cm=None)` all-ones `cm` causes 9.73× slowdown on decoupled `n = 5` DAGs** (`pyphi/network.py`): On C1 `Tree`, `sia(whole)` takes `52.93 ms` with `cm=None` vs `5.44 ms` with exact TPM-inferred `cm`.
5. **`PYPHI-HF5-05` (Confirmed, Low) — `StateUnreachableError` lacks `__reduce__`, doubling message text across multiprocessing workers** (`pyphi/exceptions.py:13–19`); 3,700 `StateUnreachableError` events logged in deterministic limit configs.
6. **`PYPHI-HF5-06` (Low) — Missing `pyphi.__version__` attribute & `n = 5` partition scaling bottleneck:** `n = 5` has **1,061** system partitions averaging **405.4 ms/call** (`853.7s` = **53.5%** of all `sia` CPU time across 26 subsets, vs `52.4 ms` at `k=4`, `6.9 ms` at `k=3`, `2.1 ms` at `k=2`), with **2,335** cause-tie and **483** effect-tie events (up to 8 tied cause states).
