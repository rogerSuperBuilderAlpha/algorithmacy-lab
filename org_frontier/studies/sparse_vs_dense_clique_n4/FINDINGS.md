# Findings: Topology Density Spectrum — Directed 4-Cycle to Complete Clique K_4 (n = 4)

- **Study path**: `org_frontier/studies/sparse_vs_dense_clique_n4/`
- **Branch**: `study/dec18-sparse-vs-dense-clique-n4`
- **Pre-registration**: Commit 1 (`9d20dd5434715c526b0ae9477e2211bf37fa6edd`, `hypotheses.md` alone)
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `1.2.1.dev1470+gb78d0e342`
- **Scale**: **95** unique 4-node networks (**16,720** exact `sia()` calls across all 11 multi-node subsets $\times$ 16 states, plus **7,040** C2 relabeling calls) in **276.36 s** (`--jobs 2`).
- **Controls**: **3/3 PASSED** (`C1`, `C2` clamped automorphism/reversal invariance, `C3` PyPhi disk SHA-256 unchanged).
- **Verdicts**: **3 SUPPORTED** (`H2`, `H4`, `H6`), **3 REFUTED** (`H1`, `H3`, `H5`).

---

## 1. Headline Result

**There is no single density law: whether integration peaks at the sparse directed cycle or at the complete clique depends on the update rule, and the only density step that collapses integration across most rules is adding self-loops (`K_4 → K_4+`).**

Mean clamped whole-system $\Phi_4$ at $\varepsilon = 0.05$ (bits), topologies ordered by edge count:

| Topology (edges) | AND | XOR | MAJ | THRESH_2 | THRESH_3 |
|---|---:|---:|---:|---:|---:|
| `C4` directed 4-cycle (4) | **1.508465** | 1.508465 | **1.508465** | 0.000000 | 0.000000 |
| `B4` bidirectional ring (8) | 0.182093 | 0.115111 | 0.160897 | 0.182093 | 0.000000 |
| `CHORD` chorded ring (10) | 0.182093 | 0.115397 | 0.119579 | 0.000000 | 0.000000 |
| `K4E` `K_4 − e` (11) | 0.091046 | 0.654337 | 0.158807 | 0.080546 | 0.000000 |
| `W4` bidirectional wheel (12) | 0.518736 | **3.016929** | 0.476421 | **0.476421** | **0.518736** |
| `K4` complete loopless clique (12) | 0.518736 | **3.016929** | 0.476421 | **0.476421** | **0.518736** |
| `K4P` clique + self-loops (16) | 0.518736 | 0.057875 | 0.000000 | 0.000000 | 0.000000 |

- **Copy rules peak at the sparsest graph.** On `C4` every node has one input, so `AND`, `XOR`, and `MAJ` all reduce to copying the predecessor: all three give identical `1.508465` bits with the 4-node system uniquely winning 16/16 states.
- **Parity peaks at the complete clique.** Under `XOR`, `K4` (`3.016929` bits, 16/16 unique 4-node wins) is **2.0×** the directed cycle (`1.508465`) and the global maximum of the main grid; the intermediate `B4`/`CHORD` rings are the trough (`0.115111` / `0.115397`).
- **Self-loops are the redundancy that collapses parity.** Adding 4 self-loops (`K4 → K4P`) drops `XOR` from `3.016929` to `0.057875` bits (**−98.1%**, 52×), and drops `MAJ`, `THRESH_2`, `THRESH_3` to `0.000000`; `AND` is unchanged (`0.518736`).

---

## 2. Exact Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Observed Result |
|---|---|---|
| **H1** (For every rule, $\Phi_4$ peaks in `{C4, B4, CHORD}` and both `K4` and `K4P` are strictly below the peak) | **REFUTED** | Holds for `AND` and `MAJ` (peak `C4`, `1.508465`), but fails for `XOR`, `THRESH_2`, and `THRESH_3`, which all peak at `W4`/`K4` (`3.016929`, `0.476421`, `0.518736`). 2/5 rules satisfy H1. |
| **H2** (`C4`: `THRESH_2`/`THRESH_3` give $\Phi = 0$ everywhere; `AND`/`XOR`/`MAJ` have winning $\Phi > 0$) | **SUPPORTED** | `C4` `THRESH_2` and `THRESH_3`: max clamped $\Phi$ over all subsets/states `0.000000`, `pos_states = 0`. `AND`/`XOR`/`MAJ`: mean winning-complex $\Phi = 1.508465$ bits each. |
| **H3** (Dense end orders `XOR > THRESH_2 > AND`, `XOR > MAJ`, `THRESH_2 > THRESH_3`; grand means `XOR > THRESH_2 > AND > MAJ > THRESH_3`) | **REFUTED** | `K4`: `XOR 3.016929 > AND 0.518736 = THRESH_3 0.518736 > MAJ 0.476421 = THRESH_2 0.476421`. `K4P`: `AND 0.518736 > XOR 0.057875 > MAJ = THRESH_2 = THRESH_3 = 0.000000`. Grand means: `XOR 1.212149 > AND 0.502844 > MAJ 0.414370 > THRESH_2 0.173640 > THRESH_3 0.148210`. |
| **H4** (Automorphism/reversal invariance on `C4` and `K4`; `W4` ≡ `K4`) | **SUPPORTED** | `0/5,280` clamped asymmetries (`max_clamped_diff = 0.0`) across `C4` rotations by 1 and 2, `C4` reversal, `K4` 3-cycle, transposition, reversal $\times$ 5 rules; `W4` and `K4` mean $\Phi_4$ agree exactly for all 5 rules (`abs_diff = 0.0`). Raw `sia.phi` differs in `98/5,280` checks (all on `K4`), up to `0.414094` bits. |
| **H5** (All 12 focal noise curves monotone to `0` at $\varepsilon = 0.50$) | **REFUTED** | **9/12** monotone; `B4 AND` (`0.250000 → 0.392974`), `K4 AND` (`0.750000 → 0.927814`), `K4 MAJ` (`0.750000 → 0.904506`) rise from $\varepsilon = 0.0$ to $0.01$ (deterministic unreachable states: `148`, `134`, `124`), then decay to `0.0`. |
| **H6** ($\ge 7/10$ PyPhi defects reproduced, disk untouched) | **SUPPORTED** | **9/10** reproduced; all 77 `site-packages/pyphi/**/*.py` files byte-identical. |

---

## 3. Pre-Registration Notes and Deviations

- **`W4` ≡ `K4`**: As stated in the pre-registration, the bidirectional wheel on 4 vertices (hub `A` ↔ `{B, C, D}` plus rim triangle) is the complete graph `K_4`, so the seven labels hold six isomorphism classes. An early implementation omitted the rim edge `B–D` (making `W4` a 10-edge copy of `CHORD`); this was corrected to the pre-registered 12-edge definition before the full run.
- **`C4` symmetry checks**: The pre-registration listed a `C4` "reflection" `(A, D, C, B)`. For the *directed* cycle, reflection and reversal are anti-automorphisms (they map `CM` to `CMᵀ`). The run used `C4` rotations by 1 and by 2 (true automorphisms) plus reversal; each was verified to preserve `CM` or map it to `CMᵀ`.
- **C1 CM check**: The pre-registered "CM equals exact functional-dependence matrix" cannot hold when a rule makes a wired edge inert (`THRESH_2`/`THRESH_3` on low-in-degree nodes output a constant). C1 therefore checks that no functional dependence exists outside the structural CM, and counts structural-only inert edges (**22** across the evaluated cells). PyPhi was given the structural CM.

---

## 4. Controls (C1–C3)

- **C1 (Analytical TPM/CM & $\varepsilon = 0.50$ null)**: **PASS**. All networks `(16, 4)`, values in `[0, 1]`, max analytical error `0.0`, no dependence outside the structural CM, edge counts `4, 8, 10, 12, 11, 12, 16`; max clamped $\Phi = 0.000000$ across all 12 networks at $\varepsilon = 0.50$.
- **C2 (Automorphism & reversal relabeling invariance)**: **PASS on clamped $\Phi$** (`0/5,280` clamped asymmetries). Raw `sia.phi`: `98/5,280` asymmetries, all on `K4` (`cycle3` 34, `transposition` 28, `reversal` 36; `C4` 0), worst `K4` `cycle3` `MAJ`, subset `ABCD`, state `(1,0,0,0)`: `-0.414094 → 0.0`.
- **C3 (PyPhi disk integrity & quick determinism)**: **PASS**. Combined SHA-256 over **77** files is `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after. `--quick --jobs 2` completes in **16.14 s** (`< 30 s`).

### Environment Disclosure
The environment (`/workspace/obgs-venv/bin/python`) contains an unused `graphillion.py` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. This study never imports or calls `graphillion`; all computations use exact `pyphi.new_big_phi.sia()`.

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (9/10 Reproduced)

| # | Defect | Reproduced | Source Reference | Observed Evidence |
|---|---|---|---|---|
| 1 | Negative raw `sia.phi` | **YES** | `pyphi/new_big_phi/__init__.py:297` (`sia`) | **1,223 / 16,720** calls negative; min `-3.883057` bits on `K4P AND eps=0.01`, `BCD`, state `(1,0,1,1)`. |
| 2 | Relabeling asymmetry | **YES** | `pyphi/new_big_phi/__init__.py:290-330` | **98 / 5,280** raw asymmetries up to `0.414094` bits; `0/5,280` clamped. |
| 3 | `infer_cm()` altered CM | **YES** | `pyphi/tpm.py:478` (`ExplicitTPM.infer_cm`) | **5 / 35** main-grid networks lose edges (**22** missing, 0 false): `C4 THRESH_2/THRESH_3` (4 each), `B4 THRESH_3` (8), `CHORD THRESH_3` (4), `K4E THRESH_3` (2) — threshold rules make wired edges inert. |
| 4 | `cm=None` slowdown & drift | NO | `pyphi/network.py:98` (`Network.__init__`) | `1.021×` (`3.232 s → 3.302 s`), `0.0` drift on `K4 XOR`. |
| 5 | `1e-9` ghost edge | **YES** | `pyphi/tpm.py:478` | `+1e-9` on absent `A→C` in `B4 XOR` adds 1 edge (`8 → 9`) and shifts raw $\Phi$ by up to `0.357366` bits (`1.021×` time). |
| 6 | `maximal_complex()` / `NullPhiStructure` | **YES** | `pyphi/new_big_phi/__init__.py:519,578` | 320 states: **16** singleton winners, **127** `NullPhiStructure` `AttributeError`s on `.node_indices`, **90** reversal winner flips. |
| 7 | `StateUnreachableError` pickle doubling | **YES** | `pyphi/exceptions.py:13-16` | **1,158** live occurrences; pickle and `ProcessPoolExecutor` double-wrap the message. |
| 8 | `conditionally_independent()` on 2D TPM | **YES** | `pyphi/tpm.py:329` | `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | **YES** | `pyphi/partition.py:721` | **32 / 63** matrices asymmetric. |
| 10 | `jsonify.dumps(sia)` warnings / tie drop | **YES** | `pyphi/jsonify.py:186` | **7** `PyPhiWarning`s; `ties` dropped. |

Ergonomics: `pyphi` exposes no top-level `pyphi.__version__` (use `importlib.metadata.version("pyphi")`).

---

## 6. Reproduction

```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.sparse_vs_dense_clique_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.sparse_vs_dense_clique_n4.study --quick --jobs 2
```
