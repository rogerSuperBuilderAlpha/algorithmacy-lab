# Findings: Node Self-Loop Memory & Institutional Inertia in Human–Algorithm Governance (n = 4)

**Study:** `org_frontier/studies/self_loop_inertia_stickiness_n4/`  
**Branch:** `study/dec18-self-loop-inertia-n4`  
**Date:** 2026-12-18  
**Environment:** `/workspace/obgs-venv/bin/python` (PyPhi 4.0 pinned `b78d0e342`; `--jobs 2`).  
**Environment disclosure:** An unused `graphillion` stub is present in the environment at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`. All 77 `site-packages/pyphi/**/*.py` files were verified unmodified before and after execution (combined SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

Pre-registration: `hypotheses.md` was pushed alone as Commit 1 (`64789c0c4`) before any PyPhi computation.

---

## 1. Executive Summary

We tested how **node self-loop stickiness** — the degree to which a node's next state copies its own previous state instead of responding to its inputs — shapes the IIT 4.0 winning complex of a human–algorithm governance loop `(H, A, O, R)` (Human, Algorithm, Outcome, Regulator) on a strongly connected cycle + feedback graph. Human/institutional nodes `(H, R)` carry stickiness `s_H`; algorithmic/operational nodes `(A, O)` carry `s_A`.

Across **105 unique 4-node networks** and **19,888 exact `pyphi.new_big_phi.sia()` calls** (18,480 sweep + 1,408 C2; full runtime **49.46 s**; `--quick --jobs 2`: **17.13 s**), all **3/3 controls passed** (`C1`, `C2`, `C3`), **3 hypotheses were supported** (`H1`, `H3`, `H6`), and **3 were refuted** (`H2`, `H4`, `H5`):

1. **Frozen bureaucracy expels the institutions (H1 supported).** At `(s_H = 1.0, s_A = 0.0, eps = 0.05)`, `mean clamped Φ_4 = 0.000000` bits, `H = R = 0.0%` inclusion, and the algorithmic–operational dyad `{A, O}` is the unique winning complex on **100%** of positive-Φ states under all three rules (`AND` 4/4, `XOR` 16/16, `MAJ` 8/8).
2. **The mirror image: frozen algorithms expel the algorithm.** At `(s_H = 0.0, s_A = 1.0)`, the human–regulator dyad `{H, R}` uniquely wins 100% of positive-Φ states under all three rules (`AND` 4/4, `XOR` 16/16, `MAJ` 8/8), with `A = O = 0.0%` and `Φ_4 = 0.000000`. When both sides are frozen (`s_H = s_A = 1.0`), there are **0** positive-Φ states.
3. **Moderate institutional memory degrades, not stabilizes, Φ_4 (H2 refuted).** At `s_A = 0.0`, `mean clamped Φ_4` at `s_H = 0.0` vs the average over `s_H ∈ {0.25, 0.50}`: `AND` `0.182093 → 0.052086`, `XOR` `0.115111 → 0.071490`, `MAJ` `0.476421 → 0.117676` bits. One exception inside the average: `XOR` at `s_H = 0.25` rises slightly to `0.122868` bits.
4. **Fast stateless AI plus sticky institutions fractures 4-node integration (H3 supported).** At `(s_H = 0.50, s_A = 0.0)`, unique `{H, A, O, R}` wins are `0/9` (`AND`), `1/16` (`XOR`), `0/14` (`MAJ`); at `(s_H = 0.75, s_A = 0.0)` they are `0/7`, `0/16`, `0/12`. `{A, O}` is the most frequent unique winner in all six cells.
5. **Rule ordering reverses (H4 refuted).** Grand-mean `Φ_4` over the 45-cell grid orders **`MAJ (0.054514) > AND (0.028989) > XOR (0.023424)`** bits, not `XOR > AND > MAJ`. The second half of H4 holds: mean `{A, O}` inclusion at `s_A = 0.0` vs `s_A = 1.0` is `AND 0.721 vs 0.000`, `XOR 0.950 vs 0.000`, `MAJ 0.705 vs 0.000`.
6. **Noise decay is not monotone from `eps = 0.0` (H5 refuted).** **10/12** winning-Φ curves and **12/12** `Φ_4` curves are monotone non-increasing; the `AND` and `MAJ` baseline `(0.0, 0.0)` winning-Φ curves rise from `eps = 0.0` to `0.01` (`0.250000 → 0.392974`, `0.750000 → 0.904506`) where deterministic `StateUnreachableError`s depress the `eps = 0.0` mean.

---

## 2. Main Grid (eps = 0.05): mean clamped Φ_4 (bits)

| s_H \ s_A | AND 0.0 | AND 0.5 | AND 1.0 | XOR 0.0 | XOR 0.5 | XOR 1.0 | MAJ 0.0 | MAJ 0.5 | MAJ 1.0 |
|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.182093 | 0.039702 | 0.000000 | 0.115111 | 0.020112 | 0.000000 | 0.476421 | 0.063480 | 0.000000 |
| 0.25 | 0.064470 | 0.032123 | 0.000000 | 0.122868 | 0.027021 | 0.000000 | 0.182242 | 0.036719 | 0.000000 |
| 0.50 | 0.039702 | 0.045489 | 0.000000 | 0.020112 | 0.021929 | 0.000000 | 0.053109 | 0.005746 | 0.000000 |
| 0.75 | 0.018514 | 0.012750 | 0.000000 | 0.012803 | 0.011408 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| 1.00 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

Unique winners at baseline `(s_H = 0.0, s_A = 0.0)`: `XOR` — `{H, A, O, R}` 4/4 positive-Φ states; `AND` — four dyads `{H, A}`, `{A, O}`, `{O, R}`, `{H, R}` (2 states each) plus `{H, A, O, R}` once (1/9; all four nodes at 55.6% inclusion); `MAJ` — no unique winner, six dyads tied (`Φ_4 = 0.476421` below the winning `0.772237`).

Mean `{H, R}` inclusion by `s_H` (averaged over `s_A`): `AND` `0.741, 0.667, 0.644, 0.562, 0.000`; `XOR` `1.000, 0.896, 0.576, 0.481, 0.000`; `MAJ` `0.714, 0.690, 0.712, 0.611, 0.000` for `s_H = 0.0 … 1.0`.

---

## 3. Hypothesis Verdicts

| Hypothesis | Verdict | Evidence |
|---|---|---|
| H1 frozen bureaucracy expels `{H, R}` | **SUPPORTED** | `Φ_4 = 0`; `H = R = 0%`; `{A, O}` unique 4/4, 16/16, 8/8 |
| H2 moderate memory stabilizes `Φ_4` | **REFUTED** | moderate average below `s_H = 0` for all 3 rules |
| H3 sticky humans + fast AI fracture 4 nodes | **SUPPORTED** | unique `{H,A,O,R}` ≤ 1/16 in all 6 cells |
| H4 `XOR > AND > MAJ`; `{A,O}` inclusion falls at `s_A = 1` | **REFUTED** | `MAJ > AND > XOR`; inclusion clause holds |
| H5 monotonic noise decay | **REFUTED** | 2/12 winning-Φ curves rise from `eps = 0.0` to `0.01` |
| H6 ≥ 7 PyPhi defects reproduced | **SUPPORTED** | 9/10 reproduced; SHA-256 unchanged |

---

## 4. Controls

- **C1 (TPM/CM integrity & eps = 0.50 null): PASS.** All 105 TPMs match the analytical formulas within `1e-12` and all `cm` matrices match the pre-registered specification; across the 12 null networks at `eps = 0.50`, `max clamped Φ = 0.000000`.
- **C2 (node-relabeling invariance): PASS on clamped values.** Reversal `(H, A, O, R) → (R, O, A, H)` on 4 networks × 11 subsets × 16 states = 704 paired comparisons: **46/704 raw** asymmetries (max `0.190166` bits, all between negative raw values), **0/704 clamped**.
- **C3 (PyPhi SHA-256 immutability): PASS.** 77 files, `7bf48781…94a011` before and after.

---

## 5. PyPhi 4.0 Upstream Audit (9/10 reproduced)

| ID | Location | Reproduced | Evidence in this run |
|---|---|---|---|
| PYPHI-01 | `new_big_phi/__init__.py:297` | YES | **3,060** negative raw `sia.phi` values in the sweep, min `-0.675149` bits |
| PYPHI-02 | `new_big_phi/__init__.py:297` | YES | 46/704 raw relabeling asymmetries (max `0.190166` bits), 0 clamped |
| PYPHI-03 | `tpm.py:478` | NO | `ExplicitTPM.infer_cm()` matched the structural `cm` on all 45 main-grid networks |
| PYPHI-04 | `network.py:58` | YES | `Network(tpm, cm=None)`: **17.17×** slowdown (0.5908 s vs 0.0344 s), no Φ drift |
| PYPHI-05 | `tpm.py:478` | YES | `1e-9` perturbation of one TPM entry adds **2** false edges in `infer_cm()` |
| PYPHI-06 | `new_big_phi/__init__.py:578` | YES | `maximal_complex()`: 38/48 singleton returns and **38/48** reversal relabeling flips |
| PYPHI-07 | `new_big_phi/__init__.py:519` | YES | `NullPhiStructure().node_indices` raises `AttributeError` (direct probe; 0 live occurrences) |
| PYPHI-08 | `tpm.py:329` | YES | `conditionally_independent()` raises `ValueError` (shapes `(16,4)` vs `(2,2,2,2,4)`) on a 2D state-by-node TPM |
| PYPHI-09 | `exceptions.py:13` | YES | **641** live `StateUnreachableError`s at `eps = 0.0`; 641/641 pickle round-trips doubled the message (58 → 104 chars) |
| PYPHI-10 | `partition.py:721` | YES | `_cut_matrices(4, symmetric=True)` returns 32/63 asymmetric matrices |

---

## 6. Reproducibility

```bash
# Fast CI check (< 30 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.self_loop_inertia_stickiness_n4.study --quick --jobs 2

# Full study (~50 s, writes results/summary.json and results/pyphi_audit.json)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.self_loop_inertia_stickiness_n4.study --jobs 2
```
