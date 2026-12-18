# Findings — Regulatory Sandbox & Shadow-Mode Canary Rollout (n = 4)

**Study path:** `org_frontier/studies/regulatory_sandbox_shadow_mode_n4/`  
**Date:** 2026-12-18  
**Environment:** Python 3.13.5 (`/workspace/obgs-venv/bin/python`), PyPhi IIT 4.0 (`b78d0e342`), exact `pyphi.new_big_phi.sia()`, `--jobs 2`.  
**Environment disclosure:** The venv contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`.  
**PyPhi integrity:** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files verified identical before and after the run (`7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

---

## 1. Executive Summary & Scale

- **Scale:** 105 unique 4-node networks (45 main-grid cells at `eps = 0.05` + 60 additional corner noise-sweep cells across `eps in {0.0, 0.01, 0.15, 0.30, 0.50}`), **16,725** sweep exact `sia()` calls, **2,112** C2 relabeling paired `sia()` calls, and **19,053** total exact `sia()` calls in **144.34 s**.
- **Controls (3/3 PASS):**
  - **C1 (TPM & CM structural validity):** PASS. All TPM entries lie in `[0, 1]`, all `cm[i, j] == 0` entries have exact zero causal dependence (`max |delta P| = 0.0`), and all 12 `eps = 0.50` cells have uniform `0.5` TPMs and `mean Phi_max = 0.0`.
  - **C2 (Node-relabeling invariance):** PASS on clamped `Phi` (`0/2,112` clamped asymmetries, `max |delta clamped Phi| = 0.0`). Exposed **44/2,112** raw `sia.phi` relabeling asymmetries up to `0.819283` bits (logged under H6).
  - **C3 (PyPhi SHA-256 & determinism):** PASS. Combined SHA-256 across all 77 `pyphi/**/*.py` files unchanged; deterministic re-run of `(1.0, 1.0, XOR, 0.05)` gave `max |delta Phi| = 0.0`.
- **Hypothesis Verdicts (3/6 supported, 3/6 refuted):**
  - **H1 — SUPPORTED:** Pure shadow mode `(p = 0.0, k = 0.0, eps = 0.05)` yields unique `{U, H}` on 16/16 states across `AND`, `XOR`, and `MAJ` (`A = 0.0%`, `R = 0.0%`, `mean Phi_max = 1.671429` bits).
  - **H2 — SUPPORTED:** Without kill-switch feedback (`k = 0.0, eps = 0.05`), `R = 0.0%` everywhere, while `A` remains `0.0%` at `p = 0.25`, enters at `p = 0.50`, crosses `> 50%` at canary threshold `p* = 0.75` across all three rules (`XOR 100.0%`, `AND 66.7%`, `MAJ 66.7%`), and reaches `100.0%` at `p = 1.0`.
  - **H3 — REFUTED (rule-dependent shadow-mode capture):** At pure shadow mode with full kill-switch feedback `(p = 0.0, k = 1.0, eps = 0.05)`, `R` pulls the shadow algorithm `A` into the winning complex under `XOR` (`A = 100.0%`, `R = 100.0%`, unique 4-node `{U, H, A, R}` on 8/8 positive-`Phi` states) and `MAJ` (`A = 53.85%`, `R = 61.54%`), **but not under `AND`** (`A = 27.27%`, `R = 45.45%`, where `{U, H}` still wins 6/11 positive-`Phi` states).
  - **H4 — REFUTED (regulator–algorithm `{A, R}` takeover):** Although main-grid `mean Phi_4` strictly orders `XOR (0.206293) > AND (0.031198) > MAJ (0.019866)` bits and `(1.0, 1.0, XOR)` has the highest `mean Phi_4 = 0.754232` bits (vs `MAJ 0.081539`, `AND 0.055981`), `{U, H, A, R}` wins **0/16 (0.0%)** at `(1.0, 1.0, XOR)` because the tightly coupled **Algorithm–Regulator dyad `{A, R}`** (`mean Phi_max = 1.180736` bits) uniquely wins **16/16** states and completely expels both User `U` (`0.0%`) and Human Operator `H` (`0.0%`).
  - **H5 — REFUTED (0/12 monotonic from `eps = 0.0` due to deterministic unreachable-state collapse):** At `eps = 0.0`, 12–15 of 16 states are unreachable (`167` live `StateUnreachableError` states across the 12 cells), depressing 16-state `mean Phi_max` (`0.000`–`0.500` bits) below `eps = 0.01` (`0.305`–`1.932` bits) on all 12/12 curves. For `eps >= 0.01` (`0.01 -> 0.05 -> 0.15 -> 0.30 -> 0.50`), all **12/12** curves decay strictly monotonically to `0.0`.
  - **H6 — SUPPORTED (8/9 PyPhi 4.0 upstream probes reproduced):** Reproduced 8 distinct PyPhi 4.0 defects with verified `file:line` locations and zero on-disk changes to `site-packages/pyphi/`.

---

## 2. Main-Grid Results (`eps = 0.05`, 45 Cells)

### 2.1 Canary Rollout Without Kill-Switch (`k = 0.0`)

| Rule | `p` | Pos states | `mean Phi_4` | `mean Phi_max` | `U` % | `H` % | `A` % | `R` % | Top winning complex(es) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| AND | 0.00 | 16 | 0.000000 | 1.671429 | 100.0 | 100.0 | 0.0 | 0.0 | `UH: 16.0` |
| AND | 0.25 | 16 | 0.000000 | 0.545774 | 100.0 | 100.0 | 0.0 | 0.0 | `UH: 16.0` |
| AND | 0.50 | 16 | 0.000000 | 0.320637 | 100.0 | 90.6 | 40.6 | 0.0 | `UH: 9.5, UHA: 5.0, UA: 1.5` |
| AND | 0.75 | 12 | 0.000000 | 0.251366 | 100.0 | 58.3 | 66.7 | 0.0 | `UA: 5.0, UH: 4.0, UHA: 3.0` |
| AND | 1.00 | 8 | 0.000000 | 0.347133 | 100.0 | 50.0 | 100.0 | 0.0 | `UA: 4.0, UHA: 4.0` |
| XOR | 0.00 | 16 | 0.000000 | 1.671429 | 100.0 | 100.0 | 0.0 | 0.0 | `UH: 16.0` |
| XOR | 0.25 | 16 | 0.000000 | 0.539067 | 100.0 | 100.0 | 0.0 | 0.0 | `UH: 16.0` |
| XOR | 0.50 | 16 | 0.000000 | 0.342123 | 100.0 | 75.0 | 25.0 | 0.0 | `UH: 12.0, UA: 4.0` |
| XOR | 0.75 | 16 | 0.000000 | 0.473122 | 100.0 | 50.0 | 100.0 | 0.0 | `UA: 8.0, UHA: 8.0` |
| XOR | 1.00 | 16 | 0.000000 | 1.587858 | 100.0 | 100.0 | 100.0 | 0.0 | `UHA: 16.0` |
| MAJ | 0.00 | 16 | 0.000000 | 1.671429 | 100.0 | 100.0 | 0.0 | 0.0 | `UH: 16.0` |
| MAJ | 0.25 | 16 | 0.000000 | 0.548791 | 100.0 | 100.0 | 0.0 | 0.0 | `UH: 16.0` |
| MAJ | 0.50 | 16 | 0.000000 | 0.329551 | 100.0 | 87.5 | 37.5 | 0.0 | `UH: 10.0, UHA: 4.0, UA: 2.0` |
| MAJ | 0.75 | 12 | 0.000000 | 0.252616 | 100.0 | 58.3 | 66.7 | 0.0 | `UA: 5.0, UH: 4.0, UHA: 3.0` |
| MAJ | 1.00 | 8 | 0.000000 | 0.348163 | 100.0 | 50.0 | 100.0 | 0.0 | `UA: 4.0, UHA: 4.0` |

Even at 25% live canary traffic (`p = 0.25, k = 0.0`), `{U, H}` still uniquely wins 16/16 states across all three rules (`A = 0.0%`). The canary algorithm only crosses into the majority of positive-`Phi` states at `p* = 0.75`.

### 2.2 Shadow-Mode Regulatory Capture & Full Kill-Switch Feedback (`k = 1.0`)

| Rule | `p` | Pos states | `mean Phi_4` | `mean Phi_max` | `U` % | `H` % | `A` % | `R` % | Top winning complex(es) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| AND | 0.00 | 11 | 0.056396 | 0.374786 | 54.5 | 72.7 | 27.3 | 45.5 | `UH: 6.0, AR: 3.0, HR: 2.0` |
| AND | 0.25 | 11 | 0.074507 | 0.326140 | 45.5 | 63.6 | 45.5 | 63.6 | `AR: 4.0, UH: 4.0, HR: 2.0` |
| AND | 0.50 | 11 | 0.055989 | 0.284804 | 45.5 | 59.1 | 50.0 | 63.6 | `AR: 4.0, UH: 3.5, HR: 2.0` |
| AND | 0.75 | 10 | 0.055985 | 0.259190 | 40.0 | 40.0 | 70.0 | 70.0 | `AR: 4.0, HR: 2.0, UA: 2.0` |
| AND | 1.00 | 9 | 0.055981 | 0.252509 | 33.3 | 44.4 | 66.7 | 77.8 | `AR: 3.0, HR: 3.0, UA: 2.0` |
| XOR | 0.00 | 8 | 0.436225 | 0.436225 | 100.0 | 100.0 | 100.0 | 100.0 | `UHAR: 8.0` |
| XOR | 0.25 | 16 | 0.351053 | 0.590685 | 50.0 | 50.0 | 100.0 | 100.0 | `AR: 8.0, UHAR: 8.0` |
| XOR | 0.50 | 16 | 0.414565 | 0.887984 | 25.0 | 25.0 | 100.0 | 100.0 | `AR: 12.0, UHAR: 4.0` |
| XOR | 0.75 | 16 | 0.778264 | 1.170545 | 25.0 | 25.0 | 100.0 | 100.0 | `AR: 12.0, UHAR: 4.0` |
| XOR | 1.00 | 16 | 0.754232 | 1.180736 | 0.0 | 0.0 | 100.0 | 100.0 | `AR: 16.0` |
| MAJ | 0.00 | 13 | 0.000000 | 0.465137 | 38.5 | 46.2 | 53.8 | 61.5 | `AR: 7.0, UH: 5.0, HR: 1.0` |
| MAJ | 0.25 | 14 | 0.034942 | 0.356695 | 42.9 | 35.7 | 64.3 | 57.1 | `AR: 7.0, UH: 4.0, UA: 2.0` |
| MAJ | 0.50 | 14 | 0.044822 | 0.315710 | 53.6 | 32.1 | 67.9 | 60.7 | `AR: 6.0, UA: 3.5, UH: 2.0` |
| MAJ | 0.75 | 14 | 0.044466 | 0.286994 | 28.6 | 21.4 | 78.6 | 78.6 | `AR: 8.0, UA: 3.0, HR: 2.0` |
| MAJ | 1.00 | 13 | 0.081539 | 0.290858 | 30.8 | 23.1 | 84.6 | 76.9 | `AR: 7.0, UA: 3.0, HR: 2.0` |

Two key structural phenomena emerge at `k = 1.0`:
1. **Shadow-mode regulatory capture at `p = 0.0`:** Under `XOR` (divergence monitoring), even though `A` never actuates `U` or `H` directly, the loop `A -> R -> H -> U -> A` integrates all four parties into a unique 4-node complex `{U, H, A, R}` on 8/8 positive-`Phi` states (`A = 100.0%`, `mean Phi_4 = 0.436225` bits). Under `MAJ`, `{A, R}` already wins 7/13 positive-`Phi` states (`A = 53.85%`). Only under `AND` does `{U, H}` remain dominant (`A = 27.27%`).
2. **Algorithm–Regulator `{A, R}` bubble at `p = 1.0, k = 1.0`:** As canary actuation `p` ramps to `1.0` under `k = 1.0, XOR`, the closed audit/kill-switch dyad `{A, R}` out-integrates the full 4-node system (`1.180736` vs `0.754232` bits), winning 16/16 states and reducing both `U` and `H` to `0.0%` inclusion.

---

## 3. Noise Sweep (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

Across all 12 corner curves, `eps = 0.0` produces 12–15 unreachable states per network (`167` unreachable states total; only 1–4 reachable states out of 16), which lowers the 16-state average `mean Phi_max` at `eps = 0.0` below `eps = 0.01`. Once `eps >= 0.01` restores full 16/16 state reachability, every curve decays strictly monotonically to `0.0` at `eps = 0.50`.

---

## 4. PyPhi 4.0 Upstream Software-Engineering Audit (H6: 8/9 Reproduced)

All probes ran against unmodified PyPhi `b78d0e342` (77 files, SHA-256 unchanged).

| # | Defect | Verified Location | Result |
|---:|---|---|---|
| 1 | Negative raw `sia.phi` | `pyphi/new_big_phi/__init__.py:297-413` | **Reproduced:** `976 / 16,725` sweep calls negative, min `-2.606495` bits. |
| 2 | Node-relabeling raw `sia.phi` asymmetry | `pyphi/new_big_phi/__init__.py:297-413` | **Reproduced:** `44 / 2,112` C2 paired calls asymmetric up to `0.819283` bits (`0` clamped asymmetries). |
| 3 | `ExplicitTPM.infer_cm()` clean round-trip false edges | `pyphi/tpm.py:478-488` | **Not reproduced** on exact TPMs (`0/45` mutated) because zero-dependence edges have exact `0.0` floating-point diff. |
| 4 | `Network(tpm, cm=None)` slowdown & drift | `pyphi/network.py:58-75` | **Reproduced:** `22.12x` slowdown (`0.0093 s -> 0.2066 s`, 7 edges -> 16 all-to-all edges) and `0.086043`-bit raw `sia.phi` drift. |
| 5 | `1e-9` ghost-edge sensitivity in `infer_cm()` | `pyphi/tpm.py:478-488` | **Reproduced:** adding `1e-9` to `tpm[0, 0]` added `+3` false edges (`7 -> 10`) and slowed 4-state `sia()` by `8.47x`. |
| 6 | `maximal_complex()` `NullPhiStructure` type mismatch | `pyphi/new_big_phi/__init__.py:519-526,578-582` | **Reproduced:** `10/48` states returned `NullPhiStructure` instead of `SystemIrreducibilityAnalysis`, raising `AttributeError` on `.node_indices` in `10/10` cases (`0` singletons, `0` relabel flips). |
| 7 | `ExplicitTPM.conditionally_independent()` crash on 2D SBN TPM | `pyphi/tpm.py:341` | **Reproduced:** raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 16x4 state-by-node TPMs (whereas `sbn2sbs()` succeeds and returns `True`). |
| 8 | `StateUnreachableError` pickle-doubling across `ProcessPoolExecutor` | `pyphi/exceptions.py:13-19` | **Reproduced live:** `58 -> 104` chars (`"The state The state (1, 1, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`), with `167` live unreachable states across `eps = 0.0` cells. |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | `pyphi/partition.py:721-745` | **Reproduced:** `32 / 63` returned matrices satisfy `M != M.T`. |

---

## 5. Reproduction

```bash
# Fast CI check (~9 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.regulatory_sandbox_shadow_mode_n4.study --quick --jobs 2

# Full study (~144 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.regulatory_sandbox_shadow_mode_n4.study --jobs 2
```
