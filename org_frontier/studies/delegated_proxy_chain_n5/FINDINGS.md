# Findings: Multi-Hop Principal–Manager–Orchestrator–Worker–Outcome Delegation Chain (n = 5)

- **Study slug:** `delegated_proxy_chain_n5`
- **Branch:** `study/dec18-delegated-proxy-chain-n5`
- **Date:** 2026-12-18
- **Compute scale:** 87 unique `n = 5` networks (27 main-grid cells at `eps = 0.05` + 60 additional corner-noise networks), **68,237** exact `pyphi.new_big_phi.sia()` calls in the main sweep plus **22,464** exact `sia()` calls in the C2 permutation audit (**90,701** total exact `sia()` calls; wall time `290.10 s` with `--jobs 2`).
- **Environment & stub disclosure:** Executed with `/workspace/obgs-venv/bin/python` against PyPhi 4.0 pinned to commit `b78d0e342`. The environment contains a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (raising `RuntimeError` if `graphillion.setset` is invoked). Whole-system `pyphi.new_big_phi.sia()` and `maximal_complex()` never call `graphillion`; the stub remained completely unused throughout the study.

## 1. Executive Summary & Hypothesis Verdicts

| Hypothesis | Pre-Registered Prediction | Verdict | Quantitative Evidence |
|---|---|---|---|
| **H1** | Pure top-down 5-hop chain `(fb=0.0, bp=0.0, eps=0.05)` collapses to `max Φ = 0.0` | **SUPPORTED** | `max Φ = 0.000000` bits across all 26 subsets, 32 states, and all 3 rules `{AND, XOR, MAJ}`. |
| **H2** | Closed 5-hop audit loop `(fb=1.0, bp=0.0, eps=0.05)` integrates all 5 nodes under `XOR` (`mean Φ_5 > 0.05`, `≥50%` 5-node wins) while `AND`/`MAJ` suffer causal dilution (`<50%`) | **SUPPORTED** | `XOR`: `mean Φ_5 = 0.450503` bits, `16/32 (50.00%)` unique 5-node wins; `AND`: `0.044783` bits, `1/32 (3.12%)`; `MAJ`: `0.017732` bits, `3/32 (9.38%)`. |
| **H3** | Direct Principal-to-Worker bypass `(bp=1.0, eps=0.05)` expels `{M, A1}` (`0.00%` inclusion everywhere) and yields `≥50%` unique `{P, A2, O}` wins under `XOR` at `fb=1.0` | **SUPPORTED** | `M = 0.00%` and `A1 = 0.00%` across all 9 `bp=1.0` cells; at `(1.0, 1.0, XOR)`, `{P, A2, O}` wins **`32/32 (100.00%)`** states at `1.587858` bits (**3.52×** the 5-node loop). |
| **H4** | Main-grid grand means strictly order `XOR > AND > MAJ` | **SUPPORTED** | Grand `mean Φ_5`: `XOR (0.066401) > AND (0.008046) > MAJ (0.003209)`; grand `mean Φ*`: `XOR (0.322553) > AND (0.126163) > MAJ (0.088248)` bits. |
| **H5** | All 9 active corner-rule noise curves decay monotonically on `eps ∈ [0.0, 0.50]` to `0.0` | **REFUTED** | `7/9` monotonic on `[0.0, 0.50]` (`9/9` strictly monotonic on `[0.01, 0.50]` to `0.000000`). Both audited `MAJ` corners jump upward from `eps=0.0` to `0.01`: `(1.0, 0.0, MAJ)` rises `0.027160 → 0.032041` bits with **0** unreachable states (stochastic resonance), and `(1.0, 1.0, MAJ)` rises `0.103759 → 0.134893` bits (8 unreachable states). |
| **H6** | Exact `n = 5` audit reproduces `≥6` upstream PyPhi 4.0 defects with `file:line` citations | **SUPPORTED** | **`8/10`** distinct PyPhi 4.0 defects reproduced, including **54/14,976 clamped C2 relabeling asymmetries** (up to `0.431248` bits under `MAJ`). |

## 2. Controls (C1–C3)

- **C1 (Null & Open-Chain Controls) — PASS:** `max Φ = 0.000000` bits across all 18 open-chain `(fb = 0.0, bp = 0.0)` networks (all rules, all `eps`) and all 12 `eps = 0.50` maximum-noise networks (all corners, all rules).
- **C2 (Node-Relabeling Invariance) — DIAGNOSTIC DEFECT FOUND:** Across `14,976` exact subset-state comparisons (3 active corners × 3 rules × 2 permutations: reverse `(4,3,2,1,0)` and cyclic `(1,2,3,4,0)`), `XOR` has `0` raw and `0` clamped asymmetries, `AND` has `25` raw asymmetries (max `1.018010` bits) and `0` clamped asymmetries, and `MAJ` exhibits **`127` raw asymmetries** and **`54` clamped asymmetries** (max `0.431248` bits on `(0.0, 1.0, MAJ)` `{P, A2}` state `(1, 0, 0, 0, 0)`). All 54 clamped asymmetries trace to PyPhi 4.0's deterministic little-endian tie-breaking on `MAJ` 50/50 transitions coupled with negative-cut short-circuiting.
- **C3 (Analytic CM Exactness & PyPhi Immutability) — PASS:** Analytic `CM` matched `ExplicitTPM(tpm).infer_cm()` bit-for-bit on **`87/87`** networks. All **`77/77`** files in `site-packages/pyphi/**/*.py` had identical SHA-256 digests before and after execution.

## 3. Main-Grid Results (27 Networks, `eps = 0.05`)

| `fb` | `bp` | Rule | `mean Φ_5` | `mean Φ*` | 5-node wins | `{P,A2,O}` wins | `{P,A2}` wins | Inclusion `(P, M, A1, A2, O)` % |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 0.0 | 0.0 | AND / XOR / MAJ | 0.000000 | 0.000000 | 0/32 | 0/32 | 0/32 | (0, 0, 0, 0, 0) |
| 0.0 | 0.5 | AND | 0.000000 | 0.057862 | 0/32 | 0/32 | 8/32 | (100, 0, 0, 100, 0) |
| 0.0 | 0.5 | XOR | 0.000000 | 0.117157 | 0/32 | 0/32 | 8/32 | (100, 0, 0, 100, 0) |
| 0.0 | 0.5 | MAJ | 0.000000 | 0.053350 | 0/32 | 0/32 | 16/32 | (100, 0, 0, 100, 0) |
| 0.0 | 1.0 | AND | 0.000000 | 0.417857 | 0/32 | 0/32 | 8/32 | (100, 0, 0, 100, 0) |
| 0.0 | 1.0 | XOR | 0.000000 | 0.461721 | 0/32 | 0/32 | 16/32 | (100, 0, 0, 100, 0) |
| 0.0 | 1.0 | MAJ | 0.000000 | 0.358294 | 0/32 | 0/32 | 24/32 | (100, 0, 0, 100, 0) |
| 0.5 | 0.0 | AND | 0.009892 | 0.009892 | 1/32 | 0/32 | 0/32 | (100, 100, 100, 100, 100) |
| 0.5 | 0.0 | XOR | 0.122196 | 0.122196 | 16/32 | 0/32 | 0/32 | (100, 100, 100, 100, 100) |
| 0.5 | 0.0 | MAJ | 0.005888 | 0.005888 | 3/32 | 0/32 | 0/32 | (100, 100, 100, 100, 100) |
| 0.5 | 0.5 | AND | 0.008313 | 0.031204 | 0/32 | 0/32 | 4/32 | (100, 0, 0, 100, 0) |
| 0.5 | 0.5 | XOR | 0.010730 | 0.035661 | 1/32 | 5/32 | 1/32 | (100, 25, 25, 100, 75) |
| 0.5 | 0.5 | MAJ | 0.001832 | 0.046657 | 0/32 | 0/32 | 16/32 | (100, 0, 0, 100, 0) |
| 0.5 | 1.0 | AND | 0.000000 | 0.260139 | 0/32 | 0/32 | 8/32 | (100, 0, 0, 100, 0) |
| 0.5 | 1.0 | XOR | 0.000000 | 0.081319 | 0/32 | 0/32 | 8/32 | (100, 0, 0, 100, 0) |
| 0.5 | 1.0 | MAJ | 0.000000 | 0.147670 | 0/32 | 0/32 | 20/32 | (100, 0, 0, 100, 0) |
| 1.0 | 0.0 | AND | 0.044783 | 0.044783 | 1/32 | 0/32 | 0/32 | (100, 100, 100, 100, 100) |
| 1.0 | 0.0 | XOR | 0.450503 | 0.450503 | 16/32 | 0/32 | 0/32 | (100, 100, 100, 100, 100) |
| 1.0 | 0.0 | MAJ | 0.017732 | 0.017732 | 3/32 | 0/32 | 0/32 | (100, 100, 100, 100, 100) |
| 1.0 | 0.5 | AND | 0.009429 | 0.104803 | 0/32 | 2/32 | 2/32 | (100, 0, 0, 100, 50) |
| 1.0 | 0.5 | XOR | 0.014181 | 0.046562 | 0/32 | 4/32 | 2/32 | (100, 25, 25, 100, 50) |
| 1.0 | 0.5 | MAJ | 0.003432 | 0.050001 | 0/32 | 8/32 | 8/32 | (100, 0, 0, 100, 50) |
| 1.0 | 1.0 | AND | 0.000000 | 0.208929 | 0/32 | 0/32 | 4/32 | (100, 0, 0, 100, 0) |
| 1.0 | 1.0 | XOR | 0.000000 | 1.587858 | 0/32 | 32/32 | 0/32 | (100, 0, 0, 100, 100) |
| 1.0 | 1.0 | MAJ | 0.000000 | 0.114639 | 0/32 | 0/32 | 12/32 | (100, 0, 0, 100, 0) |

### Key Structural Findings

1. **Closing the 5-hop audit loop integrates the full chain only under sensitive (XOR) coordination:** With `bp = 0.0`, adding bottom-up audit feedback `O → P` (`fb = 0.5` or `1.0`) makes `{P, M, A1, A2, O}` the sole winning complex whenever `Φ > 0`. Under `XOR`, `16/32` states integrate cleanly (`0.450503` bits at `fb = 1.0`). Under `AND` and `MAJ`, causal dilution crushes 5-hop integration to `1/32` (`0.044783` bits) and `3/32` (`0.017732` bits).
2. **Even partial executive bypass (`bp = 0.5`) collapses the 5-node hierarchy:** At `(fb = 1.0, bp = 0.5)`, `mean Φ_5` drops by **-96.9%** under `XOR` (`0.450503 → 0.014181` bits, `0/32` 5-node wins) and `{M, A1}` drop to `25%` inclusion under `XOR` and `0%` under `AND` and `MAJ`.
3. **Full bypass + audit (`fb = 1.0, bp = 1.0`) creates a hyper-integrated 3-node triad under `XOR` but an outcome-blind dyad under `AND`/`MAJ`:** Under `XOR`, `{P, A2, O}` wins `32/32` states at `1.587858` bits (**3.52×** the 5-node loop). Under `AND` and `MAJ`, however, the Principal–Worker dyad `{P, A2}` captures all positive states and expels Institutional Outcome `O` (`0.00%` inclusion).

## 4. PyPhi 4.0 `n = 5` Upstream Defect Audit (`8/10` Reproduced)

Full structured output is in `results/pyphi_audit.json`.

| ID | Status | Location (`file:line`) | Finding |
|---|---|---|---|
| `PYPHI-DPC-01` | **Reproduced** | `pyphi/new_big_phi/__init__.py:297-413` | `1,092 / 68,237` (`1.60%`) negative raw `sia.phi` values; minimum `-2.271696` bits on `(1.0, 1.0, AND, 0.01)` `{P, A2, O}` state `(1, 0, 0, 1, 0)`. |
| `PYPHI-DPC-02` | **Reproduced** | `pyphi/subsystem.py:977-1056`; `pyphi/new_big_phi/__init__.py:369-409` | `152 / 14,976` raw relabeling asymmetries (max `1.018010` bits) and **`54 / 14,976` clamped asymmetries** (max `0.431248` bits under `MAJ`). |
| `PYPHI-DPC-03` | Not reproduced | `pyphi/network.py:58-75` | `Network(tpm, cm=None)` inflated CM from `10 → 25` edges on `(1.0, 0.0, XOR, 0.05)` with modest `1.03×` slowdown and `2.78e-17` drift on the 8-state 5-node probe. |
| `PYPHI-DPC-04` | **Reproduced** | `pyphi/tpm.py:478-488` | Adding `±1e-9` noise inflated `ExplicitTPM.infer_cm()` from `10 → 25` edges (`1.07×` slowdown, `2.58e-9` drift). |
| `PYPHI-DPC-05` | **Reproduced** | `pyphi/partition.py:721-745` | `_cut_matrices(5, symmetric=True)` emitted **`992 / 1,023` (`96.97%`)** asymmetric matrices. |
| `PYPHI-DPC-06` | **Reproduced** | `pyphi/tpm.py:329-347` | `ExplicitTPM(tpm).conditionally_independent()` crashed with `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)`. |
| `PYPHI-DPC-07` | **Reproduced** | `pyphi/new_big_phi/__init__.py:578-582`, `:519` | `maximal_complex()` returned `NullPhiStructure` on open-chain `(0.0, 0.0, XOR, 0.05)`, raising `AttributeError: 'NullPhiStructure' object has no attribute 'subsystem'`. |
| `PYPHI-DPC-08` | **Reproduced** | `pyphi/exceptions.py:13-19` | `165` live `eps = 0.0` `StateUnreachableError`s; pickle round-trip doubled the error message string. |
| `PYPHI-DPC-09` | Not reproduced | `pyphi/new_big_phi/__init__.py:578-582` | `0/32` `maximal_complex()` flips on the 8-state reverse-relabeling probe. |
| `PYPHI-DPC-10` | **Reproduced** | `pyphi/subsystem.py:113`; `pyphi/tpm.py:675-709` (line `699`) | `backward_tpm()` raised `StateUnreachableError` on `(1, 0, 1, 0, 0)` even when `config.VALIDATE_SUBSYSTEM_STATES = False`. |
