# Findings: Algorithmic Fisheries Quota Enforcement & Satellite Vessel-Monitoring Governance (n = 5)

**Study directory:** `org_frontier/studies/algorithmic_fisheries_quota_enforcement_n5/`  
**Branch:** `study/dec18-fisheries-quota-n5`  
**Date:** 2026-12-18  
**Scale:** 63 unique 5-node networks, **45,793** exact `pyphi.new_big_phi.sia()` calls (plus 832 C1 null calls and 2,496 C2 node-reversal paired comparisons), runtime **279.11 s** (`--jobs 2`).  
**Verdicts:** **4 supported (`H1, H3, H4, H6`), 2 refuted (`H2, H5`)**.

---

## 1. Environment Integrity & Disclosure

- **Pinned PyPhi 4.0 (`b78d0e342`):** Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files matched identically before and after all runs (`7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`; 0 files modified on disk).
- **Unused `graphillion` stub disclosure:** The box virtual environment (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`, 401 bytes) contains a minimal stub for `graphillion.setset` that raises `RuntimeError` if invoked. Whole-system `pyphi.new_big_phi.sia()` never calls `graphillion`, so this stub had zero effect on any calculation in this study.

---

## 2. Controls (C1–C3)

| Control | Check | Result |
|---|---|---|
| **C1 (Decoupled Null)** | 5-node diagonal `cm = I_5`, `eps = 0.05`, 32 states × 26 subsystems (832 `sia()` calls) | **PASS** — `mean max Φ = 0.000000` bits, `0/32` positive-`Φ` states |
| **C2 (Exact `n = 5` Node-Relabeling)** | Reverse `(F,I,A,P,C) -> (C,P,A,I,F)` on `(1.0, 1.0, eps = 0.05)` × `{AND, XOR, MAJ}` (2,496 paired `sia()` calls) | **TPM Isomorphism PASS (`max |ΔTPM| = 0.0`)** — exposed **233/2,496 raw `sia.phi` asymmetries** (max `1.176582` bits) and **8 clamped `Φ` invariance breaks on `MAJ`** (max `0.436754` bits), logged under `PYPHI-FISH-02` |
| **C3 (`eps = 0.50` Collapse)** | 6 maximum-noise networks (`(1.0, 0.0)` and `(1.0, 1.0)` × 3 rules) | **PASS** — `max mean Φ = 0.000000` bits across all 6 networks |

---

## 3. Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Quantitative Evidence |
|---|---|---|
| **H1 (Automation Expulsion)** | **SUPPORTED** | At `(a = 1.0, g = 0.0, eps = 0.05)`, `{A, P}` uniquely wins **32/32 (100.0%)** states across `AND`, `XOR`, and `MAJ` (`mean max Φ = 1.671429` bits, `mean Φ_5 = 0.000000` bits), expelling `F`, `I`, and `C` to **0.0%** inclusion. |
| **H2 (Co-Management Recovery)** | **REFUTED** | At `(a = 1.0, g = 1.0, eps = 0.05)`, `F` (`XOR 100.0%`, `AND 81.25%`, `MAJ 77.78%`) and `C` (`XOR 100.0%`, `AND 50.0%`, `MAJ 50.0%`) recover `>= 50%`, but **Industrial Fleet `I` fails under `AND` (25.00%, 4/16 positive states) and `MAJ` (33.33%, 6/18 positive states)**, reaching `50.00%` (16/32) only under `XOR`. |
| **H3 (5-Node Rule Separation)** | **SUPPORTED** | At `(a = 1.0, g = 1.0, eps = 0.05)`, full 5-node `{F, I, A, P, C}` uniquely wins **16/32 (50.00%)** positive states under `XOR` (`mean Φ_5 = 0.593802` bits; 16/16 = 100% of reachable states at `eps = 0.0`, `1.500000` bits) vs **0/16 (0.00%)** under `AND` (`0.049180` bits) and **0/18 (0.00%)** under `MAJ` (`0.038471` bits). |
| **H4 (Global Rule Ordering & Manual Containment)** | **SUPPORTED** | Main-grid (27 cells, `eps = 0.05`) mean clamped `Φ_5` strictly orders **`XOR (0.069269) > AND (0.012739) > MAJ (0.006012)`** bits (`11.52×` `XOR/MAJ`, `5.44×` `XOR/AND`). At `(0.0, 0.0, eps = 0.05)`, `A = 0.0%` and `C = 0.0%` across all three rules. |
| **H5 (Monotonic Noise Decay)** | **REFUTED** | 5/6 noise curves decay monotonically to `0.000000` at `eps = 0.50`, but **`(1.0, 1.0, MAJ)` shows small-noise stochastic resonance**: `mean max Φ` rises from **`0.283007` bits (`eps = 0.0`)** to **`0.304711` bits (`eps = 0.01`)** before decaying through `0.227119` (`0.05`), `0.130328` (`0.15`), `0.057718` (`0.30`), and `0.000000` (`0.50`). |
| **H6 (PyPhi 4.0 `n = 5` Audit)** | **SUPPORTED** | Reproduced **8/9** targeted PyPhi 4.0 upstream defects with exact `file:line` provenance (`results/pyphi_audit.json`). |

---

## 4. Main Regime Grid Results (27 Networks, `eps = 0.05`)

| `(a, g)` | Rule | Edges | Pos States | Mean Max `Φ` | Mean `Φ_5` | `F%` | `I%` | `A%` | `P%` | `C%` | Dominant Unique Winners |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `(0.0, 0.0)` | AND | 8 | 28/32 | 0.711553 | 0.000000 | 85.7 | 85.7 | 0.0 | 85.7 | 0.0 | `FI:4, FP:4, IP:4, FIP:4` (12 ties) |
| `(0.0, 0.0)` | XOR | 8 | 16/32 | 0.688776 | 0.000000 | 100.0 | 100.0 | 0.0 | 100.0 | 0.0 | `FIP:16` |
| `(0.0, 0.0)` | MAJ | 11 | 24/32 | 0.144067 | 0.000000 | 66.7 | 66.7 | 0.0 | 66.7 | 0.0 | `FI:8, FP:8, IP:8` |
| `(0.0, 1.0)` | AND | 10 | 24/32 | 0.576373 | 0.000000 | 83.3 | 83.3 | 0.0 | 83.3 | 41.7 | `FIP:14, FIPC:2, FC:2, IC:2, PC:2` (2 ties) |
| `(0.0, 1.0)` | XOR | 10 | 32/32 | 2.262697 | 0.000000 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | `FIPC:32` |
| `(0.0, 1.0)` | MAJ | 13 | 28/32 | 0.322423 | 0.000000 | 85.7 | 85.7 | 0.0 | 85.7 | 85.7 | `FIPC:12, FIP:4, FIC:4, FPC:4, IPC:4` |
| `(0.5, 0.0)` | AND | 11 | 32/32 | 0.236334 | 0.000000 | 12.5 | 18.8 | 87.5 | 100.0 | 0.0 | `AP:26, IP:2, FIP:2` (2 ties) |
| `(0.5, 0.0)` | XOR | 11 | 32/32 | 0.216891 | 0.000000 | 18.8 | 18.8 | 81.3 | 100.0 | 0.0 | `AP:26, FIP:6` |
| `(0.5, 0.0)` | MAJ | 14 | 32/32 | 0.225755 | 0.000000 | 6.3 | 6.3 | 87.5 | 100.0 | 0.0 | `AP:28, FP:2, IP:2` |
| `(1.0, 0.0)` | AND | 5 | 32/32 | 1.671429 | 0.000000 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | `AP:32` |
| `(1.0, 0.0)` | XOR | 5 | 32/32 | 1.671429 | 0.000000 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | `AP:32` |
| `(1.0, 0.0)` | MAJ | 5 | 32/32 | 1.671429 | 0.000000 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | `AP:32` |
| `(1.0, 0.5)` | AND | 13 | 32/32 | 0.323272 | 0.033428 | 9.4 | 3.1 | 96.9 | 100.0 | 3.1 | `AP:29, FP:1, FIAPC:1` (1 tie) |
| `(1.0, 0.5)` | XOR | 13 | 28/32 | 0.110144 | 0.005188 | 75.0 | 32.1 | 32.1 | 35.7 | 64.3 | `FC:12, AP:4, IA:3, FIPC:3, FP:2, FIC:2` |
| `(1.0, 0.5)` | MAJ | 16 | 32/32 | 0.382107 | 0.012201 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | `AP:32` |
| `(1.0, 1.0)` | AND | 12 | 16/32 | 0.211962 | 0.049180 | 81.3 | 25.0 | 31.3 | 50.0 | 50.0 | `FP:5, FC:5, AP:2, IA:1, FIAC:1, FIC:1` (1 tie) |
| `(1.0, 1.0)` | XOR | 12 | 32/32 | 0.943233 | 0.593802 | 100.0 | 50.0 | 100.0 | 100.0 | 100.0 | `FIAPC:16, FAPC:16` |
| `(1.0, 1.0)` | MAJ | 15 | 18/32 | 0.227119 | 0.038471 | 77.8 | 33.3 | 27.8 | 66.7 | 50.0 | `FP:5, FC:4, FIC:2, AP:2, FIPC:2, IAP:2, FAPC:1` |

*(Full 27-cell main grid and all 36 noise/deterministic cells are stored in `results/summary.json`.)*

### Key Structural Takeaways

1. **Half-strength Council override (`g = 0.5`) fails against full automation (`a = 1.0`):** Under `MAJ`, `{A, P}` still wins **32/32 (100.0%)** states at `(1.0, 0.5)`; under `AND`, `{A, P}` still wins **29/32 (90.6%)** states. Only under `XOR` does `g = 0.5` break the `{A, P}` lock-in.
2. **Why H2 failed — asymmetric fleet re-integration:** At `(1.0, 1.0)`, Small-Scale Fisher `F` directly receives both Port Inspector `P` and Council `C` (`F <- R(P, C)`), while Industrial Fleet `I` receives only `(F, A)`. Consequently, `F` and `C` re-enter the maximal complex across all three rules, whereas `I` drops out on 50% of `XOR` states (where `{F, A, P, C}` beats `{F, I, A, P, C}`), 75% of `AND` states, and 66.7% of `MAJ` states.
3. **Why H5 failed — `MAJ` stochastic resonance:** At `(1.0, 1.0, MAJ, eps = 0.0)`, 12/32 global states are unreachable and only 6/20 reachable states have `Φ > 0` (`mean max Φ = 0.283007` bits). Adding 1% noise (`eps = 0.01`) unlocks all 32 states and raises `mean max Φ` to `0.304711` bits before higher noise degrades integration to `0.0` at `eps = 0.50`.

---

## 5. PyPhi 4.0 Upstream Audit (`H6`: 8/9 Reproduced)

All 9 targeted probes are logged in `results/pyphi_audit.json`:

1. **`PYPHI-FISH-01` (Reproduced — `pyphi/new_big_phi/__init__.py:375-387`):** **3,251 / 22,464** main-grid `sia()` calls returned negative raw `sia.phi` values (minimum **`-1.176582` bits**) because `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first non-positive partition in iteration order.
2. **`PYPHI-FISH-02` (Reproduced — `pyphi/new_big_phi/__init__.py:297-413`):** Under exact `n = 5` node reversal `(0,1,2,3,4) -> (4,3,2,1,0)` (`max |ΔTPM| = 0.0`), **233 / 2,496** paired `sia()` evaluations broke raw `sia.phi` invariance (up to **`1.176582` bits** on `AND`, `0.643953` on `MAJ`, `0.396964` on `XOR`), and **8 paired evaluations on `MAJ` broke even clamped `max(0, Φ)` invariance** by up to **`0.436754` bits** (e.g., `{F, P}` on state `(0,1,0,1,1)` flipped from `+0.436754` to `-0.021347` bits, and `(1,0,1,0,0)` flipped from `-0.021347` to `+0.436754` bits).
3. **`PYPHI-FISH-03` (Reproduced — `pyphi/new_big_phi/__init__.py:354-364`):** Unreachable dead code: `if partitions == "GENERAL":` is nested directly inside `if partitions is None:`. It should check `partition_scheme == "GENERAL"`; as written, `is_disconnecting_partition` is never passed as `filter_func`.
4. **`PYPHI-FISH-04` (Reproduced — `pyphi/tpm.py:478; pyphi/convert.py`):** Round-tripping `sbn2sbs -> sbs2sbn` introduced `2.22e-16` float drift that mutated `ExplicitTPM.infer_cm()` on **27/27 (100%)** main-grid `n = 5` networks, injecting **287 false edges**.
5. **`PYPHI-FISH-05` (Reproduced — `pyphi/network.py:98-106`):** Passing `cm=None` on sparse `(1.0, 0.0, XOR, eps = 0.05)` inflated edges from 5 to 25 and slowed single-state evaluation by **`8.13×`** (`0.0222 s -> 0.1806 s`).
6. **`PYPHI-FISH-06` (Reproduced — `pyphi/partition.py:721`):** `_cut_matrices(5, symmetric=True)` emitted **992 / 1,023 (96.97%)** non-symmetric cut matrices (`M != M.T`).
7. **`PYPHI-FISH-07` (Reproduced — `pyphi/exceptions.py:13-19`):** `StateUnreachableError` pickle round-trip wrapped and doubled the message (`61 -> 107` chars); also observed live inside `ProcessPoolExecutor` on `eps = 0.0` runs when a globally reachable state became unreachable in a conditioned proper subsystem.
8. **`PYPHI-FISH-09` (Reproduced — `pyphi/new_big_phi/__init__.py`):** `NullPhiStructure()` lacks the `.node_indices` attribute present on `PhiStructure`.
9. **`PYPHI-FISH-08` (Not reproduced — `pyphi/tpm.py:329`):** `ExplicitTPM.conditionally_independent()` did not raise `ValueError` on the 6D `(2,2,2,2,2,5)` multidimensional state-by-node TPM.
