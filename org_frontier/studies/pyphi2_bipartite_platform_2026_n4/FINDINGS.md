# Findings — Two-Sided Bipartite Platform under PyPhi 2.0 (IIT 4.0 2023 vs 2026, n = 4)

**Study path:** `org_frontier/studies/pyphi2_bipartite_platform_2026_n4/`
**Date:** 2026-12-28
**Environment:** Python 3.13, `wmayner/pyphi` `main` at `bffcf18ead745db4f426e7589983766f750c9760` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against upstream PR #185 (`review/package-2.0`, `20f48af6b5337cfb85e4a90da89530ff1ab0e550`, `2.0.0rc5.dev1306+g20f48af6b`).
**Run command:** `python -m org_frontier.studies.pyphi2_bipartite_platform_2026_n4.study`

---

## 1. Executive Summary

- **Scale:** 105 unique 4-node networks (45 main-grid cells at `eps = 0.05` + 60 additional corner noise-sweep cells across `eps in {0.0, 0.01, 0.15, 0.30, 0.50}`), 16 states per network, 2 formalisms (`IIT_4_0_2023` and `IIT_4_0_2026`), plus 768 C2 unit-permutation checks and 384 C3 state-relabeling checks. Runtime: **39.81 s** on `bffcf18e` (12.19 s for main grid + full audits on PR #185 `20f48af6`).
- **PyPhi integrity:** Combined SHA-256 across all `pyphi/**/*.py` files matched before and after the run.

## 2. Main-Grid Grand Means (`eps = 0.05`, 45 Networks)

| Formalism / Build | `AND` mean `Phi_4` | `XOR` mean `Phi_4` | `MAJ` mean `Phi_4` | Ordering |
|---|---:|---:|---:|---|
| Legacy `b78d0e342` (archive) | 0.095334 | 0.192101 | 0.039740 | `XOR > AND > MAJ` |
| PyPhi 2.0 `bffcf18e` (`IIT_4_0_2023`) | 0.095334 | 0.183966 | 0.039740 | `XOR > AND > MAJ` |
| PyPhi 2.0 PR #185 `20f48af6` (`IIT_4_0_2023`) | 0.095334 | 0.192101 | 0.039740 | `XOR > AND > MAJ` |
| PyPhi 2.0 `bffcf18e` (`IIT_4_0_2026`) | 0.008087 | 0.071277 | 0.016271 | `XOR > MAJ > AND` |
| PyPhi 2.0 PR #185 `20f48af6` (`IIT_4_0_2026`) | 0.008087 | 0.071277 | 0.016271 | `XOR > MAJ > AND` |

Two major results stand out:
1. **Formalism rank reversal under `IIT_4_0_2026`:** Moving from `IIT_4_0_2023` to `IIT_4_0_2026` compresses `AND` by 91.5% (`0.095334 -> 0.008087`), `XOR` by 61.3% (`0.192101 -> 0.071277`), and `MAJ` by 59.1% (`0.039740 -> 0.016271`). As a result, `MAJ` overtakes `AND` by a factor of 2.01x under `IIT_4_0_2026`.
2. **Upstream `bffcf18e` bug on `XOR` resolved by PR #185:** On `bffcf18e`, `IIT_4_0_2023` `XOR` grand mean drops to `0.183966` (off by `0.008135` from legacy `0.192101`). PR #185 (`20f48af6`) restores exact 6-decimal agreement (`0.192101`) with legacy.

## 3. Hypothesis Verdicts

- **H1 (2023 parity with legacy archive) — PARTIALLY REFUTED on `bffcf18e`, SUPPORTED on PR #185:** Ordering `XOR > AND > MAJ` holds on both, `AND` and `MAJ` match to 6 decimals, and `XOR` diverges by `0.008135` on `bffcf18e` due to the upstream state-tie bug that PR #185 fixes.
- **H2 (2026 deterministic collapse) — SUPPORTED:** Across all 12 corner cells at `eps = 0.0`, max `mean Phi_4` under `IIT_4_0_2026` is `0.000000`.
- **H3 (2026 interior noise peak) — REFUTED (8/12, threshold was 9/12):** 8 of 12 corner curves peak strictly inside `eps in {0.01, 0.05, 0.15, 0.30}`; the remaining 4 are identically `0.0` across all noise levels (e.g. disconnected / non-integrating `d = 1.0, p = 0.0` corners).
- **H4 (2026 compression relative to 2023) — SUPPORTED:** `0/105` violations of `mean Phi_4(2026) <= mean Phi_4(2023) + 1e-9`.
- **H5 (Invariance controls C2 and C3) — SUPPORTED for C2 (0/768 failures on both builds); REFUTED for C3 on `bffcf18e` (5/384 failures), SUPPORTED on PR #185 (0/384 failures):**
  - On `bffcf18e`, 4 of 5 C3 failures are live reproductions of upstream issue #162 (`NONUNIQUE_SYSTEM_STATE`) on `(d=0.0, p=0.0, XOR)` at states `(0,0,1,1)` and `(1,1,1,1)` under both formalisms.
  - The 5th C3 failure on `bffcf18e` is a distinct `phi_s > 0` bug on `(d=0.0, p=1.0, AND, eps=0.05, state=(1,1,1,1))` under `IIT_4_0_2023`, where relabeling Buyer `B` (`0 <-> 1`) halves `phi_s` from `2.913482` to `1.456741` with no null reason on either side. PR #185 eliminates all 5 failures (`0/384`).
