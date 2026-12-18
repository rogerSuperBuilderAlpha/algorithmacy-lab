# Findings: Algorithmic Wildfire Evacuation & Emergency Routing Triad (n = 4)

**Study ID:** `algorithmic_wildfire_evacuation_routing_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-wildfire-routing-n4`  
**Scale:** 135 unique exact `n = 4` networks (75 main-grid cells at `eps = 0.05`, 48 additional noise-sweep cells across `eps ∈ {0.01, 0.15, 0.30, 0.50}`, 12 deterministic `eps = 0.0` corners), **22,704 exact sweep `pyphi.new_big_phi.sia()` calls** (plus 4,400 control `sia` calls), runtime **84.34 s** (`--jobs 2`).  
**Instrument & Integrity:** Pinned PyPhi (`b78d0e342`) under `/workspace/obgs-venv/bin/python`. All **77** `site-packages/pyphi/**/*.py` files were hashed before and after execution and remained byte-for-byte identical:  
- `sha256_before`: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`  
- `sha256_after`:  `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`  
- **Unused `graphillion` stub disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub raising `RuntimeError("graphillion stub: setset is not available")` if `setset` is invoked (which only occurs in PyPhi's relations/combinatorics paths). Whole-system `pyphi.new_big_phi.sia()` and all sweep/control/audit routines in `study.py` never invoke `graphillion` or `compute_relations()`.

---

## 1. Pre-Registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Quantitative Summary |
|---|---|---|
| **H1** (Algorithmic enclosure at `a=1.0, v=0.0, eps=0.05`) | **REFUTED** | Field expulsion held 100% (`R = 0.0%`, `I = 0.0%`, `mean Φ_4 = 0.0` across all 3 rules), but `{A, D}` uniquely won only **4/16** states under `AND`, **8/16** under `XOR`, and **0/16** under `MAJ` (below the pre-registered `16/16` bar). Under `MAJ`, 2-input `g(A, D; self=A)` collapses to self-copy `A(t+1)=A(t)`, yielding zero cross-node coupling and `0` positive-`Φ` states. |
| **H2** (Commander local override recovery at `a=1.0, v=1.0, eps=0.05`) | **SUPPORTED** | Both Resident `R` and Incident Commander `I` recovered above `50%` across all 3 rules: `XOR` **100.0%/100.0%** (`RIAD` unique **100.0%**, `4/4` positive states, `mean Φ_4 = 0.115111` bits), `MAJ` **66.67%/66.67%** (`RIAD` unique **33.33%**, `2/6`, `mean Φ_4 = 0.364185` bits), `AND` **55.56%/55.56%** (`RIAD` unique **11.11%**, `1/9`, `mean Φ_4 = 0.182093` bits). |
| **H3** (Pure field baseline at `a=0.0`, 15 cells) | **REFUTED** | `A` and `D` inclusion remained identically **0.0%** in all 15 cells and `{R, I}` was the sole winner whenever `Φ > 0`, but it uniquely won only **4/16** (`AND`), **8/16** (`XOR`), and **0/16** (`MAJ`) states (0/15 cells reached the pre-registered `16/16` bar). |
| **H4** (Main-grid `mean Φ_4` ordering `XOR > AND > MAJ`) | **REFUTED** | Main-grid mean clamped `Φ_4` ordered **`MAJ (0.028764) > XOR (0.022849) > AND (0.019589)` bits** — reversing the usual ordering. At high `(a, v)`, `MAJ` transitions from degenerate self-copy to genuine 3-distinct-input majority gates (`q_R = MAJ(R, I, D)`, etc.), peaking at `0.364185` bits at `(1.0, 1.0)` (more than 3× `XOR`). |
| **H5** (Monotonic noise decay & collapse at `eps=0.50`) | **SUPPORTED** | **12/12** noise-sweep trajectories (`4 anchors × 3 rules`, `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`) decayed monotonically in both `mean Φ_4` and `mean winning Φ`, collapsing identically to **0.0** at `eps = 0.50`. |
| **H6** (Standing PyPhi 4.0 upstream audit) | **SUPPORTED** | Reproduced **8/10** distinct upstream PyPhi 4.0 defects (exceeding the `>= 6` bar), logged with exact `file:line` references and minimal reproducers in `results/pyphi_audit.json`, with PyPhi SHA-256 unchanged. |

---

## 2. Main Grid Results (`eps = 0.05`, 75 Cells)

### Mean Clamped 4-Node Integration `Φ_4` (bits) across `a × v`

| Rule | `a` | `v = 0.00` | `v = 0.25` | `v = 0.50` | `v = 0.75` | `v = 1.00` |
|---|---:|---:|---:|---:|---:|---:|
| **AND** | 0.00 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| **AND** | 0.25 | 0.000000 | 0.002600 | 0.005500 | 0.006600 | 0.007700 |
| **AND** | 0.50 | 0.000000 | 0.005700 | 0.015784 | 0.021100 | 0.023100 |
| **AND** | 0.75 | 0.000000 | 0.008900 | 0.023600 | 0.040200 | 0.050100 |
| **AND** | 1.00 | 0.000000 | 0.009600 | 0.030300 | 0.056800 | **0.182093** |
| **XOR** | 0.00 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| **XOR** | 0.25 | 0.000000 | 0.001700 | 0.005300 | 0.009400 | 0.009900 |
| **XOR** | 0.50 | 0.000000 | 0.004200 | 0.013383 | 0.038800 | 0.038600 |
| **XOR** | 0.75 | 0.000000 | 0.006400 | 0.022200 | 0.076100 | 0.098300 |
| **XOR** | 1.00 | 0.000000 | 0.007700 | 0.012600 | 0.111700 | **0.115111** |
| **MAJ** | 0.00 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| **MAJ** | 0.25 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| **MAJ** | 0.50 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.017600 |
| **MAJ** | 0.75 | 0.000000 | 0.000000 | 0.023900 | 0.065100 | 0.068600 |
| **MAJ** | 1.00 | 0.000000 | 0.000000 | 0.019500 | 0.160300 | **0.364185** |

*(Full 16-digit values for all 135 cells are stored in `results/cells.json`.)*

### Deterministic Corners (`eps = 0.0`, 12 Cells)
At `eps = 0.0`, PyPhi's reachability validator excludes unreachable states (4–16 reachable states per corner):
- `(1.0, 1.0)` `AND`: 4 reachable states, `mean Φ_4 = 1.0` bit, `RIAD` wins 1/1 positive state.
- `(1.0, 1.0)` `XOR`: 4 reachable states, `mean Φ_4 = 0.5` bits, `RIAD` wins 4/4 positive states.
- `(1.0, 1.0)` `MAJ`: 8 reachable states, `mean Φ_4 = 1.0` bit (`mean winning Φ = 2.0` bits), `RIAD` wins 2/6 positive states.
- `(1.0, 0.0)` `AND`/`XOR`/`MAJ`: `{A, D}` wins 2/2 (`AND`, 6 reachable) and 8/8 (`XOR`, 8 reachable), with `R = I = 0.0%` and `Φ_4 = 0.0`; `MAJ` yields 0 positive states.

---

## 3. Controls (C1–C3)

- **C1 (Decoupled / Null Control): PASS** — `176/176` exact `sia` calls returned clamped `Φ = 0.0` (`0` positive states).
- **C2 (Node-Relabeling Invariance under `(0,1,2,3) -> (3,2,1,0)`): CAUGHT UPSTREAM PYPHI 4.0 DEFECT (`PYPHI-WILDFIRE-10`)** — Across `96` states (`2,112` `sia` calls), winning `max Φ` and winning complex matched on **96/96 (100%)** states, and the permuted TPM/CM isomorphism error was identically **0.0**. However, on `MAJ (a = 1.0, v = 1.0, eps = 0.05)`, PyPhi's deterministic index-order tie-breaker over tied `II_c` / `II_e` states flipped **8** individual 2-node subsystem evaluations from clamped **`0.0`** (`raw = -0.012264`) to **`+0.876872` bits** (`|ΔΦ_clamped| = 0.876872` bits; `201` raw asymmetries up to `0.889137` bits).
- **C3 (`eps = 0.50` Maximum-Entropy Collapse): PASS** — Across all `12` anchor networks (`2,112` `sia` calls), every subsystem yielded clamped `Φ = 0.0` (`0` positive states).

---

## 4. Standing PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

**8 of 10** probes reproduced concrete upstream PyPhi 4.0 defects (all strictly read-only):

1. **`PYPHI-WILDFIRE-01` [REPRODUCED]** (`pyphi/new_big_phi/__init__.py:297-413`): `sia()` returned **3,804** negative `phi` values out of 22,704 sweep calls (min **`-0.778237`** bits), with **201** raw relabeling asymmetries up to `0.889137` bits.
2. **`PYPHI-WILDFIRE-02` [REPRODUCED]** (`pyphi/convert.py:278-391`, `218-275`; `pyphi/tpm.py:478-488`): `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `ExplicitTPM.infer_cm()` on **60/75** main-grid networks, injecting **221** false causal edges.
3. **`PYPHI-WILDFIRE-03` [REPRODUCED]** (`pyphi/network.py:58-75`): `Network(..., cm=None)` defaulted to all-ones CM on `(1.0, 0.0, XOR, eps=0.05)`, causing a **19.52×** slowdown (`0.217977 s` vs `0.011167 s`).
4. **`PYPHI-WILDFIRE-04` [NOT REPRODUCED at `> 2×` threshold]** (`pyphi/tpm.py:478-488`): A `1e-9` perturbation on decoupled node `I` still injected **4** false ghost edges (`5 -> 9` edges), though runtime slowdown on this sparse anchor was `1.29×`.
5. **`PYPHI-WILDFIRE-05` [NOT REPRODUCED on tested anchors]** (`pyphi/new_big_phi/__init__.py:578-582`): `0/96` singletons and `0/96` winner flips on `(1.0, 1.0)` and `(0.5, 0.5)`.
6. **`PYPHI-WILDFIRE-06` [REPRODUCED]** (`pyphi/new_big_phi/__init__.py:519-526`): `NullPhiStructure()` lacks `.node_indices` (`False`), and `maximal_complex()` returned `NullSIA` with `node_indices = None` on `16/16` zero-`Φ` states.
7. **`PYPHI-WILDFIRE-07` [REPRODUCED]** (`pyphi/tpm.py:329-347`): `ExplicitTPM(tpm_16x4).conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.
8. **`PYPHI-WILDFIRE-08` [REPRODUCED]** (`pyphi/exceptions.py:13-19`): `StateUnreachableError` doubled its error message upon pickle round-trip (`58 -> 104` chars; also observed live across `ProcessPoolExecutor` workers on deterministic `eps = 0.0` corners).
9. **`PYPHI-WILDFIRE-09` [REPRODUCED]** (`pyphi/partition.py:721-745`): `pyphi.partition._cut_matrices(4, symmetric=True)` yielded **32/63** asymmetric matrices.
10. **`PYPHI-WILDFIRE-10` [REPRODUCED]** (`pyphi/new_big_phi/__init__.py:297-413`): Exact node-relabeling isomorphism (`max error = 0.0`) on `MAJ (1.0, 1.0, eps=0.05)` flipped clamped `sia.phi` from **`0.0`** (`raw = -0.012264`) to **`+0.876872` bits** across **8** subsystem-state evaluations due to PyPhi's index-order tie-breaker over tied `II_c` / `II_e` states.

---

## 5. Reproduction

```bash
# Full 135-cell study + controls + PyPhi audit (~84 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_wildfire_evacuation_routing_n4.study --full --jobs 2

# Quick CI gate (~11.5 s)
/workspace/obgs-venv/bin/python ci/reproduce.py wildfire-evacuation-routing-n4-quick
```
