# Findings: Algorithmic Data Commons & Federated Stewardship (n = 5)

**Study directory:** `studies/algorithmic_open_data_commons_governance_n5/`  
**Pre-registration commit:** `5805e983a7408186a3cc9a3f8b97e147121b49fd` (`hypotheses.md` committed prior to any PyPhi execution)  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 (`pyphi.new_big_phi.sia`), PyPhi pinned commit `b78d0e342` (Python 3.13, `/workspace/obgs-venv/bin/python`).  
**Integrity & disclosures:** `site-packages/pyphi/` was not modified; SHA-256 across all 77 `pyphi/**/*.py` files matched before and after (`cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`). An unused `graphillion` stub is present in the environment (never called by whole-system `sia`).

---

## 1. Scale, Runtime, and Controls

- **Networks evaluated:** **87** exact `n = 5` networks (39 main-grid networks at `eps = 0.05` across 13 `(g, f)` points × 3 rules `AND, XOR, MAJ`; 48 additional noise-sweep networks across 4 anchors × 3 rules × `eps ∈ {0.01, 0.15, 0.30, 0.50}`).
- **Exact IIT 4.0 evaluations:** **24,384** exact `pyphi.new_big_phi.sia()` calls (all 32 binary states per network; all 26 subsystems of sizes 2–5 on the 27 core `3 × 3` grid networks).
- **Full runtime:** `256.41 s` (`--jobs 2`).
- **Controls (3/3 PASS):**
  - **C1 (Decoupled node):** At `(g = 1.0, f = 0.0, eps = 0.05)`, `max clamped Φ_5 = 0.0` bits across all 3 rules × 32 states (**PASS**).
  - **C2 (Mirror symmetry `C1 ↔ C2`):** Exact TPM invariance confirmed (`max |TPM - TPM_swapped| = 0.0`) (**PASS**). PyPhi 4.0 itself broke this exact mirror symmetry on `20` state pairs in `sia.phi` (max `|ΔΦ| = 0.338668` bits), logged under `PYPHI-DC5-04`.
  - **C3 (`eps = 0.50` noise collapse):** `max clamped Φ_5 = 0.0` bits across all 4 anchors × 3 rules × 32 states (**PASS**).

---

## 2. Hypothesis Verdicts

| Hypothesis | Verdict | Key Empirical Evidence |
|---|---|---|
| **H1** Centralized gatekeeper excludes commons (`g=1, f=0`) | **SUPPORTED** | `{A, R}` uniquely wins **100.0%** of positive states across `AND`, `XOR`, `MAJ`; `C1`, `C2`, `S` inclusion = **0.0%**; `Φ_5 = 0.0` on all 32 states. |
| **H2** Federation at `g=1, f=1` restores `C1, C2 >= 50%` while `S = 0%` | **REFUTED** | `S` remains **0.0%** and `Φ_5 = 0.0` across all 3 rules, and `C1, C2` recover under `XOR` (**100.0%**) and `AND` (**70.8%**), **but under `MAJ` `C1, C2` reach only 38.5%** (below 50%) while `{A, R}` still uniquely wins **61.5%**. |
| **H3** Whole-system `Φ_5` peaks strictly in hybrid interior (`0 < g < 1, f > 0`) | **SUPPORTED** | Boundary `g ∈ {0, 1}` has `mean Φ_5 = 0.0` for all 3 rules. Interior peaks: `XOR = 0.043899` bits at `(0.5, 1.0)`, `AND = 0.018858` bits at `(0.5, 1.0)`, `MAJ = 0.002402` bits at `(0.75, 0.5)` (2/3 rules `> 0.01` bits). |
| **H4** Main-grid mean clamped `Φ_5` obeys `XOR > AND > MAJ` | **SUPPORTED** | `XOR (0.012524) > AND (0.006396) > MAJ (0.000550)` bits. |
| **H5** Monotonic noise decay to `0.0` at `eps = 0.50` | **SUPPORTED** | All **6/6** noise curves across `(0.5, 0.5)` and `(0.5, 1.0)` × `{AND, XOR, MAJ}` decay monotonically to `0.0` bits at `eps = 0.50`. |
| **H6** Reproduce `>= 5` upstream PyPhi 4.0 issues on `n = 5` | **SUPPORTED** | **6/7** probed upstream PyPhi 4.0 issues empirically reproduced and logged in `results/pyphi_audit.json`. |

---

## 3. Core Grid Results (`eps = 0.05`, All 32 States)

| `g` | `f` | Rule | `cm` edges | Mean `Φ_5` (bits) | Max `Φ_5` (bits) | Unique `{A,R}` | Unique 5-node | Any-Winner Inclusion `(C1, C2, S, A, R)` |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 0.0 | 0.0 | AND | 8 | 0.000000 | 0.000000 | 0.000 | 0.000 | (0.500, 0.500, 1.000, 0.000, 0.500) |
| 0.0 | 0.0 | XOR | 8 | 0.000000 | 0.000000 | 0.000 | 0.000 | (1.000, 1.000, 1.000, 0.000, 1.000) |
| 0.0 | 0.0 | MAJ | 8 | 0.000000 | 0.000000 | 0.000 | 0.000 | (0.667, 0.667, 1.000, 0.000, 0.667) |
| 0.0 | 1.0 | AND | 14 | 0.000000 | 0.000000 | 0.000 | 0.000 | (0.636, 0.636, 0.591, 0.000, 0.636) |
| 0.0 | 1.0 | XOR | 14 | 0.000000 | 0.000000 | 0.000 | 0.000 | (1.000, 1.000, 1.000, 0.000, 1.000) |
| 0.0 | 1.0 | MAJ | 14 | 0.000000 | 0.000000 | 0.000 | 0.000 | (0.714, 0.714, 0.643, 0.000, 0.714) |
| 0.5 | 0.0 | AND | 13 | 0.008333 | 0.266654 | 0.969 | 0.000 | (0.031, 0.031, 0.031, 0.969, 1.000) |
| 0.5 | 0.0 | XOR | 13 | 0.003642 | 0.116551 | 1.000 | 0.000 | (0.000, 0.000, 0.000, 1.000, 1.000) |
| 0.5 | 0.0 | MAJ | 13 | 0.000000 | 0.000000 | 0.750 | 0.000 | (0.156, 0.156, 0.250, 0.750, 0.938) |
| 0.5 | 0.5 | AND | 22 | 0.011817 | 0.378142 | 0.433 | 0.000 | (0.433, 0.433, 0.267, 0.467, 0.633) |
| 0.5 | 0.5 | XOR | 22 | 0.025609 | 0.634606 | 0.458 | 0.042 | (0.458, 0.458, 0.292, 0.542, 0.625) |
| 0.5 | 0.5 | MAJ | 22 | 0.001426 | 0.045637 | 0.063 | 0.000 | (0.656, 0.656, 0.688, 0.125, 0.125) |
| 0.5 | 1.0 | AND | 19 | 0.018858 | 0.603466 | 0.000 | 0.000 | (0.692, 0.692, 0.115, 0.000, 0.615) |
| 0.5 | 1.0 | XOR | 19 | 0.043899 | 0.702380 | 0.000 | 0.063 | (0.313, 0.313, 0.813, 0.313, 0.688) |
| 0.5 | 1.0 | MAJ | 19 | 0.000000 | 0.000000 | 0.000 | 0.000 | (0.667, 0.667, 0.400, 0.067, 0.467) |
| 1.0 | 0.0 | AND | 5 | 0.000000 | 0.000000 | 1.000 | 0.000 | (0.000, 0.000, 0.000, 1.000, 1.000) |
| 1.0 | 0.0 | XOR | 5 | 0.000000 | 0.000000 | 1.000 | 0.000 | (0.000, 0.000, 0.000, 1.000, 1.000) |
| 1.0 | 0.0 | MAJ | 5 | 0.000000 | 0.000000 | 1.000 | 0.000 | (0.000, 0.000, 0.000, 1.000, 1.000) |
| 1.0 | 1.0 | AND | 13 | 0.000000 | 0.000000 | 0.167 | 0.000 | (0.708, 0.708, 0.000, 0.167, 0.500) |
| 1.0 | 1.0 | XOR | 13 | 0.000000 | 0.000000 | 0.000 | 0.000 | (1.000, 1.000, 0.000, 1.000, 1.000) |
| 1.0 | 1.0 | MAJ | 13 | 0.000000 | 0.000000 | 0.615 | 0.000 | (0.385, 0.385, 0.000, 0.615, 0.692) |

Full 87-row data are in `results/grid_results.csv`. Notice also that even at the hybrid interior peak `(g = 0.5, f = 1.0)`, a unique 5-node complex occurs on only **6.3%** of positive states under `XOR` (**4.2%** at `(0.5, 0.5)`) and **0.0%** under `AND` and `MAJ`: sub-coalitions out-integrate the full 5-node commons on `>93%` of states.

---

## 4. Upstream PyPhi 4.0 Audit (`results/pyphi_audit.json`)

Six of seven probed PyPhi 4.0 issues reproduced cleanly on pinned commit `b78d0e342`:

1. **`PYPHI-DC5-01` (`pyphi/network.py:58`) — `cm=None` `45.62×` slowdown:** Defaulting to an all-ones `5 × 5` CM (25 edges vs 5 minimal edges on `(g=1, f=0, AND)`) slowed a single `sia()` call from `0.000865 s` to `0.039452 s` (`45.62×`).
2. **`PYPHI-DC5-02` (`pyphi/new_big_phi/__init__.py:297`) — `3,771` negative raw `sia.phi` calls:** Exact IIT 4.0 `sia()` returned negative values on `3,771` of `24,384` calls (minimum `-1.663327` bits on `(g=0, f=0, AND)` subsystem `{C1, C2, S, R}`).
3. **`PYPHI-DC5-03` (`pyphi/tpm.py:478`) — `sbn2sbs → sbs2sbn` drift corrupting `infer_cm()`:** Floating-point round-trip drift (`max = 2.220446e-16`) mutated **all 39/39** main-grid networks, injecting **299 false edges** into `ExplicitTPM.infer_cm()`.
4. **`PYPHI-DC5-04` (`pyphi/new_big_phi/__init__.py:578`) — `C2` mirror-symmetry (`C1 ↔ C2`) breaks on `n = 5`:** Despite exact TPM invariance (`max_diff = 0.0`), PyPhi `sia.phi` differed across `C1 ↔ C2` mirrored states on **20** state pairs (max `|ΔΦ| = 0.338668` bits).
5. **`PYPHI-DC5-05` (`pyphi/new_big_phi/__init__.py:519`) — `NullPhiStructure` omits `.node_indices` & singleton complexes:** `maximal_complex()` returned `NullPhiStructure` without `.node_indices` on zero-`Φ` states, and returned **24** 1-node singletons across 12 `C2` state pairs.
6. **`PYPHI-DC5-07` (`pyphi/partition.py:721`) — `_cut_matrices(5, symmetric=True)` asymmetric:** `992 / 1,023` (**96.97%**) of matrices yielded with `symmetric=True` at `n = 5` are asymmetric.

(`PYPHI-DC5-06` `ExplicitTPM.conditionally_independent()` did not raise on the already-multidimensional `net.tpm` object and is recorded as `NOT REPRODUCED`.)
