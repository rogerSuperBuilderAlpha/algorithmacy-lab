# Findings: Hierarchical Two-Tier Governance & Middle-Management Bypass (n = 5)

**Study directory:** `org_frontier/studies/hierarchical_two_tier_governance_n5/`  
**Branch:** `study/dec18-hierarchical-board-n5`  
**Date:** 2026-12-18  
**PyPhi pin:** `b78d0e342` (IIT 4.0 `pyphi.new_big_phi.sia()`)  
**Environment disclosure:** The Python environment (`/workspace/obgs-venv/bin/python`) contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; no code in this study invokes `graphillion`. No files under `site-packages/pyphi/` were modified (combined SHA-256 across all 77 `.py` files verified identical before and after execution: `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).

---

## 1. Scale & Execution Summary

- **Unique `n = 5` networks evaluated:** `87` (`27` main-grid networks at `eps = 0.05` + `60` additional corner noise-sweep networks across `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)
- **Exact `sia()` calls:** `78,052` total (`68,068` in the 87-network sweep + `9,984` in the Control C2 12-network node-relabeling audit; `4,316` deterministic `eps = 0.0` subset-state evaluations skipped upon catching `StateUnreachableError`)
- **Wall-clock runtime:** `346.53 s` (`--jobs 2`)
- **Quick CI runtime:** `17.18 s` (`--quick --jobs 2`)

---

## 2. Controls (C1–C3)

| Control | Description | Result | Key Metrics |
|---|---|---|---|
| **C1** | Maximal noise floor (`eps = 0.50`, 12 corner-rule networks × 26 subsets × 32 states) | **PASS** | `max clamped Φ = 0.000000` bits |
| **C2** | Node-relabeling invariance (`(W1,W2,A,M,B) → (B,M,A,W2,W1)`, 12 corner-rule networks, `9,984` subset-state pairs) | **CLAMPED PASS / RAW FAIL (PyPhi defect)** | `0/9,984` clamped asymmetries (`max |Δ| = 0.0`); `356/9,984` raw asymmetries (`max |Δ| = 2.109045` bits) |
| **C3** | Analytic CM exactness & PyPhi 77-file SHA-256 disk integrity | **PASS** | `0` CM mismatches across 87 networks; `77/77` files unchanged (`cefe174c...b52`) |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

**Summary:** `2 SUPPORTED` (`H5`, `H6`), `4 REFUTED` (`H1`, `H2`, `H3`, `H4`).

| ID | Pre-Registered Claim | Verdict | Exact Numbers |
|---|---|---|---|
| **H1** | At `(b=1.0, e=0.0, eps=0.05)`, `M=0%`, `B=0%` across all rules, and `{W1,W2,A}` uniquely wins `>= 80%` under `XOR` | **REFUTED** | Expulsion confirmed (`M = 0.0%`, `B = 0.0%` across `AND`, `XOR`, `MAJ`), but under `XOR` the peer dyad `{W1,W2}` uniquely wins `32/32` (`100.0%`) while `{W1,W2,A}` wins `0/32` (`0.0%`). |
| **H2** | At `(b=1.0, e=1.0, eps=0.05)`, `M=0%` all rules, `B >= 50%` all rules, and `{W1,W2,A,B}` uniquely wins `>= 80%` under `XOR` | **REFUTED** | `M = 0.0%` confirmed across all rules, but `B` stays below 50% everywhere: `AND = 22.22%`, `MAJ = 42.86%`, `XOR = 0.0%` (under `XOR`, `{W1,A}` and `{W2,A}` tie `32/32` states; `{W1,W2,A,B}` wins `0/32`). |
| **H3** | At `(b=0.0, e=1.0, eps=0.05)`, `XOR` achieves `>= 50%` unique 5-node wins and highest `mean Φ_5`, while `AND`/`MAJ` `< 50%` | **REFUTED** | `mean Φ_5` strictly orders `XOR (0.432655) > AND (0.022391) > MAJ (0.000000)` bits, but unique 5-node `{W1,W2,A,M,B}` wins are `0/32` (`0.0%`) across all three rules (`XOR` loses to `{W1,W2}` `32/32`; `AND` loses to `{M,B}` `14/20`; `MAJ` loses to `{M,B}` `20/32` and `{W1,W2}` `12/32`). |
| **H4** | Main-grid `mean Φ_5` orders `XOR > AND > MAJ` and at `(b=0.5, e=1.0, XOR)`, `M >= 25%` | **REFUTED** | Main-grid `mean Φ_5` strictly orders `XOR (0.078204) > AND (0.008392) > MAJ (0.000915)` bits, but at `(0.5, 1.0, XOR)` `M` drops to `0.0%` (`{W1,W2}` wins `32/32`), whereas `AND` retains `M = 43.48%` and `MAJ` retains `M = 20.00%`. |
| **H5** | All 12 corner-rule noise curves decay monotonically to `0.0` at `eps = 0.50` | **SUPPORTED** | `12/12` monotonic to `0.0`. Non-zero curves: `(0,1,XOR)`: `0.500000 → 0.487524 → 0.432655 → 0.273907 → 0.079549 → 0.0`; `(0,1,AND)`: `0.031250 → 0.029288 → 0.022391 → 0.010615 → 0.002550 → 0.0`. |
| **H6** | Reproduce `>= 8` PyPhi 4.0 (`b78d0e342`) upstream defects with exact `file:line` references | **SUPPORTED** | `9/10` probed upstream defects reproduced (detailed in Section 6). |

---

## 4. Core Empirical Discovery: Partial Escalation Binds the 5-Node Hierarchy Where Full Escalation Fractures It

The four refutations (`H1–H4`) expose a striking structural phenomenon specific to the 3-layer `n = 5` hierarchy:

1. **Full 5-node hierarchical winning complexes emerge *only* at partial board escalation (`b = 0.0, e = 0.50, XOR`):**
   - At `(b = 0.0, e = 1.0, XOR)`, the full 5-node system has the highest `mean Φ_5` in the entire main grid (`0.432655` bits; `0.500000` at `eps = 0.0`), yet it wins **`0/32` states** because the frontline peer dyad `{W1, W2}` operates as a pure deterministic XOR pair and out-integrates the 5-node system on all `32/32` states.
   - Lowering board escalation to `e = 0.50` (`b = 0.0, e = 0.50, XOR`) introduces convex mixing at `W1, W2, M` that weakens the `{W1, W2}` dyad just enough for the **full 5-node complex `{W1, W2, A, M, B}` to uniquely win `8/32` states (`25.0%`)**, alongside `{W1, W2, A, M}` (`8/32`) and `{M, B}` (`16/32`). This lifts Middle Manager `M` to **`100.0%`** inclusion and Oversight Board `B` to **`75.0%`** inclusion (`mean Φ_5 = 0.248482` bits).
2. **Governance vs. Frontline Inversion across Aggregation Rules:**
   - At `(b = 0.0, e = 1.0, eps = 0.05)`, `XOR` concentrates `100%` of winning complexes on the frontline peer dyad `{W1, W2}` (`M = B = 0.0%`), whereas `AND` (`M = 80.0%`, `B = 70.0%`, `{M, B}` wins `14/20`) and `MAJ` (`M = 62.5%`, `B = 62.5%`, `{M, B}` wins `20/32`) invert dominance to the upper governance dyad `{M, B}`.
3. **Middle-Management Bypass Expels `M` Completely at `b = 1.0`, Without Guaranteeing Board Fusion:**
   - At `b = 1.0`, `M` has `0.0%` inclusion in all 9 `(b = 1.0, e, rule)` cells. Yet even at `e = 1.0`, Board `B` reaches only `22.22%` (`AND`), `42.86%` (`MAJ`), and `0.0%` (`XOR`); the highest bypass-regime Board inclusion occurs at **partial** escalation `(b = 1.0, e = 0.50, XOR)` (`B = 50.0%`, via `{A, B}` winning `16/32` states).

---

## 5. Full 27-Cell Main Grid (`eps = 0.05`)

| `b` | `e` | Rule | `mean Φ_5` | Pos / Tie | `W1%` | `W2%` | `A%` | `M%` | `B%` | Top Unique Winners |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 0.0 | 0.0 | AND | 0.000000 | 24 / 0 | 75.00 | 75.00 | 41.67 | 16.67 | 0.00 | `{W1,W2}`:14, `{A,M}`:4, `{W1,W2,A}`:2 |
| 0.0 | 0.0 | MAJ | 0.000000 | 32 / 0 | 56.25 | 56.25 | 50.00 | 37.50 | 0.00 | `{W1,W2}`:16, `{A,M}`:12, `{W1,A}`:2, `{W2,A}`:2 |
| 0.0 | 0.0 | XOR | 0.000000 | 32 / 0 | 100.00 | 100.00 | 0.00 | 0.00 | 0.00 | `{W1,W2}`:32 |
| 0.0 | 0.5 | AND | 0.022391 | 24 / 1 | 52.08 | 52.08 | 41.67 | 37.50 | 25.00 | `{W1,W2}`:8, `{M,B}`:6, `{A,M}`:3 |
| 0.0 | 0.5 | MAJ | 0.008233 | 32 / 2 | 65.62 | 65.62 | 50.00 | 25.00 | 0.00 | `{W1,W2}`:16, `{A,M}`:8, `{W1,W2,A}`:2 |
| 0.0 | 0.5 | XOR | 0.248482 | 32 / 0 | 50.00 | 50.00 | 50.00 | 100.00 | 75.00 | `{M,B}`:16, `{W1,W2,A,M,B}`:8, `{W1,W2,A,M}`:8 |
| 0.0 | 1.0 | AND | 0.022391 | 20 / 0 | 15.00 | 15.00 | 25.00 | 80.00 | 70.00 | `{M,B}`:14, `{A,M}`:2 |
| 0.0 | 1.0 | MAJ | 0.000000 | 32 / 0 | 37.50 | 37.50 | 0.00 | 62.50 | 62.50 | `{M,B}`:20, `{W1,W2}`:12 |
| 0.0 | 1.0 | XOR | 0.432655 | 32 / 0 | 100.00 | 100.00 | 0.00 | 0.00 | 0.00 | `{W1,W2}`:32 |
| 0.5 | 0.0 | AND | 0.000000 | 28 / 4 | 75.00 | 75.00 | 57.14 | 0.00 | 0.00 | `{W1,W2}`:12, `{W1,A}`:5, `{W2,A}`:5 |
| 0.5 | 0.0 | MAJ | 0.000000 | 32 / 0 | 75.00 | 75.00 | 50.00 | 12.50 | 0.00 | `{W1,W2}`:16, `{A,M}`:4, `{W1,W2,A}`:4 |
| 0.5 | 0.0 | XOR | 0.000000 | 32 / 0 | 100.00 | 100.00 | 12.50 | 6.25 | 0.00 | `{W1,W2}`:28, `{W1,W2,A,M}`:2, `{W1,W2,A}`:2 |
| 0.5 | 0.5 | AND | 0.011891 | 28 / 3 | 73.21 | 73.21 | 57.14 | 3.57 | 0.00 | `{W1,W2}`:12, `{W1,A}`:5, `{W2,A}`:5 |
| 0.5 | 0.5 | MAJ | 0.000000 | 32 / 4 | 68.75 | 68.75 | 50.00 | 12.50 | 0.00 | `{W1,W2}`:16, `{A,M}`:4, `{W1,A}`:4, `{W2,A}`:4 |
| 0.5 | 0.5 | XOR | 0.010940 | 28 / 0 | 57.14 | 57.14 | 50.00 | 7.14 | 42.86 | `{W1,W2}`:12, `{A,B}`:10, `{W1,W2,A}`:4, `{M,B}`:2 |
| 0.5 | 1.0 | AND | 0.018858 | 23 / 4 | 30.43 | 30.43 | 43.48 | 43.48 | 56.52 | `{M,B}`:9, `{W1,W2}`:3, `{A,B}`:2 |
| 0.5 | 1.0 | MAJ | 0.000000 | 30 / 2 | 56.67 | 56.67 | 66.67 | 20.00 | 46.67 | `{W1,W2}`:8, `{A,M,B}`:4, `{W1,W2,A,B}`:4, `{A,B}`:4 |
| 0.5 | 1.0 | XOR | 0.011754 | 32 / 0 | 100.00 | 100.00 | 0.00 | 0.00 | 0.00 | `{W1,W2}`:32 |
| 1.0 | 0.0 | AND | 0.000000 | 28 / 4 | 71.43 | 71.43 | 71.43 | 0.00 | 0.00 | `{W1,W2}`:8, `{W1,A}`:6, `{W2,A}`:6, `{W1,W2,A}`:4 |
| 1.0 | 0.0 | MAJ | 0.000000 | 32 / 0 | 75.00 | 75.00 | 62.50 | 0.00 | 0.00 | `{W1,W2}`:12, `{W1,A}`:8, `{W2,A}`:8, `{W1,W2,A}`:4 |
| 1.0 | 0.0 | XOR | 0.000000 | 32 / 0 | 100.00 | 100.00 | 0.00 | 0.00 | 0.00 | `{W1,W2}`:32 |
| 1.0 | 0.5 | AND | 0.000000 | 28 / 4 | 71.43 | 71.43 | 71.43 | 0.00 | 0.00 | `{W1,W2}`:8, `{W1,A}`:6, `{W2,A}`:6, `{W1,W2,A}`:4 |
| 1.0 | 0.5 | MAJ | 0.000000 | 32 / 8 | 62.50 | 62.50 | 75.00 | 0.00 | 0.00 | `{W1,W2}`:8, `{W1,A}`:8, `{W2,A}`:8 |
| 1.0 | 0.5 | XOR | 0.000000 | 32 / 0 | 50.00 | 50.00 | 75.00 | 0.00 | 50.00 | `{A,B}`:16, `{W1,W2,A}`:8, `{W1,W2}`:8 |
| 1.0 | 1.0 | AND | 0.000000 | 18 / 2 | 61.11 | 61.11 | 66.67 | 0.00 | 22.22 | `{W1,W2}`:6, `{A,B}`:4, `{W1,W2,A}`:2 |
| 1.0 | 1.0 | MAJ | 0.000000 | 28 / 8 | 64.29 | 64.29 | 71.43 | 0.00 | 42.86 | `{A,B}`:8, `{W1,W2,A}`:4, `{W1,W2,A,B}`:4, `{W1,W2}`:4 |
| 1.0 | 1.0 | XOR | 0.000000 | 32 / 32 | 50.00 | 50.00 | 100.00 | 0.00 | 0.00 | 32/32 ties (`{W1,A}` vs `{W2,A}`) |

---

## 6. PyPhi 4.0 (`b78d0e342`) `n = 5` Upstream Software-Engineering Audit (`9/10` Reproduced)

| ID | Defect | `file:line` | Status | Empirical Measurement (`n = 5`) |
|---|---|---|---|---|
| **D1** | Negative raw `sia.phi` values | `pyphi/new_big_phi/__init__.py:297-413` | **Reproduced** | `2,942 / 68,068` calls (`4.3221%`) returned `sia.phi < 0`; min `-3.347738` bits on `(0.0, 0.0, AND, eps=0.01)`, `{W1,W2,A,M}`, state `(1,0,1,0,1)`. |
| **D2** | Node-relabeling asymmetry in `sia()` | `pyphi/new_big_phi/__init__.py:297-413` | **Reproduced** | `356 / 9,984` raw asymmetries up to `2.109045` bits (`0.0 → -2.109045` on `(0.0,0.0,AND)`, `{W1,W2,A,M}`, state `(1,1,1,0,0)`); `0 / 9,984` clamped asymmetries. |
| **D3** | `ExplicitTPM.infer_cm()` mutations on exact analytic TPMs | `pyphi/tpm.py:478-488` | Not triggered on exact TPMs | `0 / 27` mutations on exact analytic state-by-node TPMs (clean baseline contrasting with D5). |
| **D4** | `Network(tpm, cm=None)` slowdown & `Φ` drift | `pyphi/network.py:58-75` | **Reproduced** | Default all-ones `cm` (`25` vs `8` true edges on `(1.0,0.0,XOR)`) slows `sia()` by `30.481×` (`0.0146 s → 0.4463 s`) and introduces `0.220898`-bit `Φ` drift. |
| **D5** | `1e-9` ghost-edge injection in `infer_cm()` | `pyphi/tpm.py:478-488` | **Reproduced** | A `1e-9` perturbation on isolated node `M` adds `1` false edge because `infer_edge` lacks floating-point tolerance. |
| **D6** | `maximal_complex()` singleton returns | `pyphi/new_big_phi/__init__.py:578-582` | **Reproduced** | `8 / 24` probed `n = 5` states returned 1-node singletons (`0` relabeling flips, `0` `NullPhiStructure` on the 24 probed states). |
| **D7** | `conditionally_independent()` raises instead of returning `False` | `pyphi/tpm.py:329-347` | **Reproduced** | Raises `ConditionallyDependentError` on non-CI state-by-state TPM rather than returning `False`. |
| **D8** | `StateUnreachableError` pickle doubling & ignoring `VALIDATE_SUBSYSTEM_STATES=False` | `pyphi/exceptions.py:13-19`, `pyphi/tpm.py:699`, `pyphi/subsystem.py:113` | **Reproduced** | `166` live unreachable states across `11/12` `eps=0.0` networks; `11/11` pickle-doubled; live `ProcessPoolExecutor` propagation doubled message to `"The state The state (1, 0, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`. Also `backward_tpm` raises `StateUnreachableError` even when `VALIDATE_SUBSYSTEM_STATES = False`. |
| **D9** | `_cut_matrices(5, symmetric=True)` asymmetry | `pyphi/partition.py:721-745` | **Reproduced** | `992 / 1,023` (`96.97%`) returned cut matrices are non-symmetric (`M != M.T`) despite `symmetric=True`. |
| **D10** | `NullPhiStructure` missing attributes | `pyphi/new_big_phi/__init__.py:519-526` | **Reproduced** | `NullPhiStructure()` raises `AttributeError` on `.subsystem`. |

---

## 7. Reproduction

```bash
# Fast CI check (~17 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.hierarchical_two_tier_governance_n5.study --quick --jobs 2

# Full 87-network sweep + C1-C3 + PyPhi audit (~347 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.hierarchical_two_tier_governance_n5.study --jobs 2
```
