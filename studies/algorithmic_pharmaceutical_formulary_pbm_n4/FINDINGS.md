# Findings: Algorithmic Prior-Authorization & PBM Formulary Triad (n = 4)

- **Study path**: `studies/algorithmic_pharmaceutical_formulary_pbm_n4/`
- **Pre-registration commit**: `cec288d8a7d56bc393ecac44c0ee8c54d1ad89df` (`hypotheses.md` committed before any PyPhi run)
- **Scale**: 132 grid rows (75 main-grid cells + 45 noise-sweep cells + 12 deterministic `eps = 0.0` anchor cells), 123 unique 4-node systems, 21,648 unique exact IIT 4.0 `sia()` calls (23,232 row-level calls) plus 336 control `sia()` calls, completed in 115.20 s (`--jobs 2`).
- **Environment**: Python 3.13 (`/workspace/obgs-venv/bin/python`), pinned PyPhi `b78d0e342`. Pre- and post-run SHA-256 of all 77 `pyphi/**/*.py` files matched identically (`452919a51cbba61310537ca451e77fc6ad8561589ba8340f784747f75d70bc20`). An unused minimal `graphillion` stub is present on the box; whole-system `sia()` never invokes `graphillion.setset`.

## Executive Summary

When a pharmacy benefit manager (PBM) delegates prior authorization to an automated AI system (`A`) without a peer-to-peer physician appeal (`a = 1.0, r = 0.0, eps = 0.05`), the insurer–AI pair `{A, M}` captures **100.0%** of positive-`Phi` states under `AND` (4/4) and `XOR` (8/8), locking both the patient (`P`) and prescribing physician (`D`) completely out of the winning complex (**0.0%** inclusion). Under `MAJ`, however, the patient–physician pair `{P, D}` retains **25.0%** (4/16) of states while `{A, M}` takes **75.0%** (12/16)—just below our pre-registered 80% threshold, so **H1 is refuted**.

Turning on full peer-to-peer physician appeal (`a = 1.0, r = 1.0, eps = 0.05`) restores physician `D` inclusion to **100.0%** across all three rules (**H2 supported**) and raises whole-system clamped `Phi_4` to `0.196381` bits (`XOR`) and `0.047140` bits (`AND`). Even so, **0.0%** of states at `(a = 1.0, r = 1.0)` produce a unique 4-node `{P, D, A, M}` complex under any rule (**H3 refuted**): the physician–patient–medical-director sub-loop (`{P, D, M}` or `{P, D}`) still beats the 4-node system that includes the AI. Instead, unique 4-node integration peaks at *partial* appeal (`a = 1.0, r = 0.75`: `XOR` `Phi_4 = 0.217028` bits, **25.0%** unique 4-node wins; `AND` **11.11%** unique 4-node wins), while `MAJ` never forms a unique 4-node complex anywhere on the 25-cell grid (**0.0%**).

## Controls (3/3 Passed)

| Control | Criterion | Result | Verdict |
|---|---|---|---|
| **C1** Max-entropy null | `eps = 0.50` across all 9 anchor cells: max clamped `Phi < 1e-12` | Max clamped `Phi = 0.0`, `0` positive states | **PASS** |
| **C2** Relabeling invariance | Reversal `(3,2,1,0)` and cyclic `(1,2,3,0)` across 192 state-permutation checks: max `|delta clamped Phi_4| < 1e-9` | Max `|delta clamped Phi_4| = 1.37e-16` (raw negative `sia.phi` had 79 asymmetries up to `1.338264` bits; logged in audit) | **PASS** |
| **C3** Split-system null | Disconnected `{P, D}` + `{A, M}` across 48 state checks (`AND`, `XOR`, `MAJ`): max clamped `Phi_4 < 1e-12` | Max clamped `Phi_4 = 0.0` | **PASS** |

## Hypothesis Verdicts (H1–H6)

| ID | Hypothesis | Pre-Registered Outcome | Key Numbers (100% traced to `results/summary.json`) |
|---|---|---|---|
| **H1** | Lock-in `(a=1, r=0, eps=0.05)`: `{A, M}` unique wins `>= 80%` and `P, D` strict `< 20%` across all 3 rules | **REFUTED** | `AND`: `{A,M} = 100.0%` (4/4), `P=0%`, `D=0%`. `XOR`: `{A,M} = 100.0%` (8/8), `P=0%`, `D=0%`. `MAJ`: `{A,M} = 75.0%` (12/16), `P=25.0%`, `D=25.0%`. |
| **H2** | Full appeal `(a=1, r=1, eps=0.05)` restores physician `D` any-winner inclusion to `>= 50%` across all 3 rules | **SUPPORTED** | `D` any-winner rises from `0.0% -> 100.0%` (`AND`), `0.0% -> 100.0%` (`XOR`), `25.0% -> 100.0%` (`MAJ`). Strict `D` inclusion is `100.0%` for all 3 rules. |
| **H3** | At `(a=1, r=1, eps=0.05)`, `XOR` has `>= 50%` unique 4-node wins and beats `AND` and `MAJ` | **REFUTED** | Unique 4-node wins at `(1.0, 1.0, 0.05)`: `XOR = 0.0%`, `AND = 0.0%`, `MAJ = 0.0%` (despite `XOR` `Phi_4 = 0.196381` bits; `{P, D, M}` wins 50% and `{P, D}` wins 50%). |
| **H4** | Main-grid mean clamped `Phi_4` strictly orders `XOR > AND > MAJ` | **SUPPORTED** | `XOR = 0.045576` > `AND = 0.022074` > `MAJ = 0.004588` bits (25 cells per rule, `eps = 0.05`). |
| **H5** | Monotonic noise decay across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.0` at `eps = 0.50` on lock-in and appeal anchors | **SUPPORTED** | Lock-in `Phi_4 = 0.0` across all `eps`. Appeal curves decay monotonically: `XOR` `0.227917 -> 0.196381 -> 0.122326 -> 0.041169 -> 0.0`; `AND` `0.059167 -> 0.047140 -> 0.024976 -> 0.007284 -> 0.0`; `MAJ` `0.0` throughout. |
| **H6** | Reproduce `>= 6` upstream PyPhi 4.0 issues with untouched `site-packages/pyphi/` | **SUPPORTED** | **8/9** issues reproduced in `results/pyphi_audit.json`; pre/post SHA-256 identical. |

## Anchor Table (Main Grid, `eps = 0.05`)

| Regime `(a, r)` | Rule | Mean `Phi_4` (bits) | Pos. States | `{A,M}` Unique | `{P,D,M}` Unique | `{P,D}` Unique | 4-Node Unique | `D` Any | `P` Any |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Human `(0.0, 0.0)` | AND | 0.000000 | 8 | 0.0% | 25.0% | 75.0% | 0.0% | 100.0% | 100.0% |
| Human `(0.0, 0.0)` | XOR | 0.000000 | 16 | 0.0% | 100.0% | 0.0% | 0.0% | 100.0% | 100.0% |
| Human `(0.0, 0.0)` | MAJ | 0.000000 | 16 | 0.0% | 0.0% | 87.5% | 0.0% | 100.0% | 100.0% |
| Lock-in `(1.0, 0.0)` | AND | 0.000000 | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Lock-in `(1.0, 0.0)` | XOR | 0.000000 | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Lock-in `(1.0, 0.0)` | MAJ | 0.000000 | 16 | 75.0% | 0.0% | 25.0% | 0.0% | 25.0% | 25.0% |
| Hybrid `(0.5, 0.5)` | AND | 0.027968 | 9 | 0.0% | 0.0% | 88.9% | 0.0% | 100.0% | 88.9% |
| Hybrid `(0.5, 0.5)` | XOR | 0.041236 | 16 | 0.0% | 81.3% | 6.3% | 0.0% | 100.0% | 87.5% |
| Hybrid `(0.5, 0.5)` | MAJ | 0.006970 | 16 | 0.0% | 0.0% | 100.0% | 0.0% | 100.0% | 100.0% |
| Appeal `(1.0, 1.0)` | AND | 0.047140 | 8 | 0.0% | 0.0% | 87.5% | 0.0% | 100.0% | 87.5% |
| Appeal `(1.0, 1.0)` | XOR | 0.196381 | 16 | 0.0% | 50.0% | 50.0% | 0.0% | 100.0% | 100.0% |
| Appeal `(1.0, 1.0)` | MAJ | 0.000000 | 16 | 0.0% | 0.0% | 100.0% | 0.0% | 100.0% | 100.0% |

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

8 of 9 targeted probes reproduced concrete upstream issues on pinned PyPhi `b78d0e342`:

1. **`PYPHI-AUDIT-01` (`pyphi/new_big_phi/__init__.py:297`)**: **4,333** exact `sia()` calls returned negative raw `sia.phi < -1e-9` (minimum `-3.129337` bits), producing **79** raw relabeling asymmetries up to `1.338264` bits in Control C2 (while clamped `Phi_4` remained invariant to `1.37e-16`).
2. **`PYPHI-AUDIT-02` (`pyphi/network.py:58`)**: On lock-in `XOR`, omitting `cm` (`cm=None`, 16 dense edges vs 8 sparse) slowed `sia()` by **26.03x** (`0.237 s` vs `0.009 s`), and a single `1e-9` TPM perturbation added 1 ghost edge via `ExplicitTPM.infer_cm()` and slowed `sia()` by **114.34x**.
3. **`PYPHI-AUDIT-03` (`pyphi/tpm.py:478`)**: `sbn2sbs -> sbs2sbn` round-trip floating-point drift (max `2.220e-16`) mutated `ExplicitTPM.infer_cm()` on **59/75** main-grid networks, injecting **186** false edges.
4. **`PYPHI-AUDIT-04` (`pyphi/new_big_phi/__init__.py:578`)**: Across 144 anchor states, `maximal_complex()` returned 1-node singletons on **40/144** states and flipped winning node sets under node reversal on **8/144** states.
5. **`PYPHI-AUDIT-05` (`pyphi/tpm.py:329`)**: Calling `ExplicitTPM(tpm).conditionally_independent()` on a valid 2D `(16, 4)` state-by-node TPM raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.
6. **`PYPHI-AUDIT-06` (`pyphi/new_big_phi/__init__.py:519`)**: On zero-`Phi` states (`eps = 0.50`), `maximal_complex()` returned `NullPhiStructure` (instead of `NullSystemIrreducibilityAnalysis`), raising `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'`.
7. **`PYPHI-AUDIT-07` (`pyphi/exceptions.py:13`)**: Pickling and unpickling `StateUnreachableError` from the `eps = 0.0` lock-in anchor doubled the message from 58 to 104 characters.
8. **`PYPHI-AUDIT-08` (`pyphi/partition.py:721`)**: `_cut_matrices(4, symmetric=True)` yielded **32/63** (50.8%) asymmetric matrices at `n = 4`.
9. **`PYPHI-AUDIT-09` (`pyphi/conf.py`)**: Not reproduced on the hybrid anchor (0/48 positivity flips between `PRECISION = 6` and `13`, max diff `0.0`).
