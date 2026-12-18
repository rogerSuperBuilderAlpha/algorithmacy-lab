# Findings: Reversible (Bijective Toffoli/Fredkin) vs. Dissipative Irreversible Logic in Human–Algorithm Triads (n = 4)

**Study:** `org_frontier/studies/reversible_vs_irreversible_gates_n4/`  
**Branch:** `study/dec18-reversible-gates-n4`  
**Date:** 2026-12-18  
**Environment:** `/workspace/obgs-venv/bin/python` (PyPhi 4.0 pinned `b78d0e342`; `--jobs 2`).  
**Environment disclosure:** An unused `graphillion` stub is present at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`. All 77 `site-packages/pyphi/**/*.py` files were verified unmodified before and after execution (combined SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

---

## 1. Executive Summary

We compared a genuinely **bijective reversible** 4-bit gate map `F_rev` (Toffoli → CNOT → Fredkin → Toffoli on `(H, A, O, B)`) with **dissipative irreversible** rules (`AND`, `OR`, `MAJ`), interpolating with reversibility weight `rev` and coupling `c`.

Across **105 network evaluations** (**60 distinct TPMs**; the three rule labels coincide at `rev = 1.0`, and every cell at `c = 0.0` is the noisy identity) and **19,888 exact `pyphi.new_big_phi.sia()` calls** (18,480 sweep + 1,408 C2; runtime **78.89 s** full, **24.43 s** quick, `--jobs 2`):

- **Controls:** `C1` PASS, `C3` PASS, **`C2` FAIL** — 4/704 clamped relabeling asymmetries (max `0.858846` bits) on `(rev = 0.0, c = 1.0, MAJ, eps = 0.05)`, plus 86/704 raw asymmetries.
- **Hypotheses:** `H1`–`H5` **REFUTED**; `H6` **SUPPORTED** (9/11 PyPhi 4.0 defects reproduced).

Main findings:
1. **Bijectivity of the full map does not remove `StateUnreachableError`s (H1 refuted).** At `(rev = 1.0, c = 1.0, eps = 0.0)` the state-by-state TPM is a permutation matrix (every state in-degree 1), yet **32** `StateUnreachableError`s were raised — all on proper subsets (`HA` 4, `HO` 4, `HB` 4, `AO` 4, `OB` 4, `HAO` 4, `HOB` 4, `AB` 2, `HAB` 2; full system 0). They come from `validate.state_reachable` (`validate.py:121-132`) applied to the background-conditioned subset TPM; with `VALIDATE_SUBSYSTEM_STATES = False` the count drops to 0 and mean winning `Phi` rises from `0.978759` to `1.239380` bits. The irreversible corners did raise more errors (`AND` 131, `OR` 131, `MAJ` 104).
2. **Reversibility does not maximize 4-node integration (H2 refuted).** At `c = 1.0, eps = 0.05`, `mean clamped Phi_4` at `rev = 1.0` is `0.039702` bits, below `rev = 0.0` for `AND` and `OR` (`0.047140`) and above it only for `MAJ` (`0.000000`). No rule is non-decreasing in `rev`: `AND` goes `0.047140 → 0.055082 → 0.000000 → 0.008365 → 0.039702`, `OR` `0.047140 → 0.027848 → 0.014057 → 0.006487 → 0.039702`, `MAJ` `0.000000 → 0.003454 → 0.002564 → 0.011473 → 0.039702`. The main-grid maximum is a **partial** mixture, `(rev = 0.25, c = 1.0, AND)` at `0.055082` bits.
3. **The full 4-node system never uniquely wins at the reversible corner (H3 refuted).** At `(rev = 1.0, c = 1.0, eps = 0.05)`, `{H, A, O, B}` uniquely wins **0/12** positive-`Phi` states; winners are `AB: 4, HB: 3, HA: 2, AO: 1, HOB: 1, HAB: 1`. Across all 105 evaluations, unique `{H, A, O, B}` wins occur only in 5 cells, at most 2 states each: `(0.25, 0.5, AND, 0.05)` 1/11, `(0.25, 1.0, AND, 0.05)` 1/15, `(0.75, 1.0, MAJ, 0.05)` 1/13, and `(1.0, 1.0, *, 0.30)` 2/12 for each rule label.
4. **Reversibility lowers human inclusion and raises buffer inclusion (H4 refuted).** At `c = 1.0, eps = 0.05`, `H` inclusion falls from `81.8%` (`AND`/`OR`) and `75.0%` (`MAJ`) at `rev = 0.0` to `58.3%` at `rev = 1.0`, while `B` inclusion rises from `18.2%` (`AND`/`OR`) and `50.0%` (`MAJ`) to `75.0%`, and `O` falls to `16.7%`. The reversible complex is organized around the algorithm–buffer pairs, not the human.
5. **Noise decay holds except for the irreversible `eps = 0.0` dip (H5 refuted).** 12/12 `mean clamped Phi_4` curves and 9/12 mean winning-`Phi` curves are monotone; the 3 exceptions are the `rev = 0.0, c = 1.0` curves, which jump from `eps = 0.0` to `0.01` (`AND`/`OR` `0.375000 → 0.492965`, `MAJ` `0.250000 → 0.522225`) because unreachable evaluations are scored as 0. The `rev = 1.0` curves do not jump (`0.978759 → 0.590291`), as separately predicted.

---

## 2. Scale & Control Results

- **Network evaluations:** `105` (`45` main-grid cells at `eps = 0.05` + `60` additional noise-sweep cells); **distinct TPMs:** `60` (`27` distinct on the main grid).
- **Exact `sia()` calls:** `19,888` (`18,480` sweep + `1,408` C2).
- **Runtime:** `78.89 s` full; `24.43 s` quick (`--jobs 2`).

| Control | Status | Exact Measurement |
|---|---|---|
| **C1** (Bijection, TPM integrity, `eps = 0.50` null) | **PASS** | `F_rev` has 16 distinct images; at `(1.0, 1.0, eps = 0.0)` the joint TPM is a permutation matrix with min = max in-degree 1. At `rev = 0.0, c = 1.0, eps = 0.0`, zero-in-degree states: `AND` 9, `OR` 9, `MAJ` 8. 105/105 TPMs valid `(16, 4)` in `[0, 1]`. `max clamped Phi = 0.000000` across all 12 `eps = 0.50` networks. |
| **C2** (Node-relabeling invariance) | **FAIL** | 704 paired `(H, A, O, B) <-> (B, O, A, H)` comparisons: **86/704** raw asymmetries (max `1.111812` bits); **4/704** clamped asymmetries (max `0.858846` bits), all on `(0.0, 1.0, MAJ, 0.05)` — e.g. state `(0, 1, 1, 0)`, subset `AB`: `-0.085445` vs `0.858846`. |
| **C3** (PyPhi SHA-256 immutability) | **PASS** | 77/77 files unchanged, SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`. |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Verdict | Exact Quantitative Summary |
|---|---|---|
| **H1** | **REFUTED** | Reversible corner `(1.0, 1.0, eps = 0.0)` is a permutation matrix (in-degree 1) but raised **32** `StateUnreachableError`s on proper subsets (0 on the full system). Irreversible `eps = 0.0` corners: `AND` 131, `OR` 131, `MAJ` 104. |
| **H2** | **REFUTED** | `c = 1.0, eps = 0.05`: `rev = 1.0` `Phi_4 = 0.039702` < `rev = 0.0` for `AND`/`OR` (`0.047140`); non-monotone for all three rules. |
| **H3** | **REFUTED** | `rev = 1.0, c = 1.0, eps = 0.05`: unique `{H, A, O, B}` wins **0/12** (0.0%), equal to `rev = 0.0` (0%). |
| **H4** | **REFUTED** | `H` inclusion at `rev = 1.0` (`58.3%`) is lower, not higher, than at `rev = 0.0` (`AND`/`OR` `81.8%`, `MAJ` `75.0%`). `rev = 0.0` main-grid mean `Phi_4` by rule: `AND 0.020382`, `OR 0.020382`, `MAJ 0.000000`. |
| **H5** | **REFUTED** | 9/12 winning-`Phi` curves monotone (12/12 `Phi_4` curves monotone); 3 irreversible curves jump at `eps = 0.0 → 0.01`. |
| **H6** | **SUPPORTED** | 9/11 PyPhi 4.0 defects reproduced; 0/77 files modified. |

Grid means of `mean clamped Phi_4` (main grid): by `rev`: `0.0: 0.013588`, `0.25: 0.013353`, `0.5: 0.002552`, `0.75: 0.003303`, `1.0: 0.013234`; by `c`: `0.0: 0.000000`, `0.5: 0.004770`, `1.0: 0.022848`; by rule: `AND 0.012560`, `OR 0.011245`, `MAJ 0.003813`.

---

## 4. Main-Grid Results (`eps = 0.05`)

### `AND` (15 cells)
| `rev` | `c` | `mean Phi_4` | `mean win Phi` | Pos | `H`% | `A`% | `O`% | `B`% | Unique winners |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.25 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.50 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.75 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 1.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.00 | 0.50 | 0.014006 | 0.121947 | 6/16 | 83.3 | 33.3 | 66.7 | 16.7 | HO:4, AB:1, HA:1 |
| 0.25 | 0.50 | 0.024099 | 0.083945 | 11/16 | 54.5 | 72.7 | 45.5 | 45.5 | AO:1, HO:3, AB:4, HA:2, HAOB:1 |
| 0.50 | 0.50 | 0.000000 | 0.048734 | 7/16 | 57.1 | 71.4 | 57.1 | 42.9 | AO:1, HO:2, HAB:1, HAO:1, AB:2 |
| 0.75 | 0.50 | 0.000000 | 0.048170 | 7/16 | 57.1 | 71.4 | 28.6 | 57.1 | AO:1, HB:1, HAB:1, HA:1, HO:1, AB:2 |
| 1.00 | 0.50 | 0.000000 | 0.065736 | 4/16 | 25.0 | 75.0 | 50.0 | 75.0 | AO:1, HOB:1, AB:2 |
| 0.00 | 1.00 | 0.047140 | 0.406715 | 11/16 | 81.8 | 27.3 | 72.7 | 18.2 | HO:8, AB:2, HA:1 |
| 0.25 | 1.00 | 0.055082 | 0.214074 | 15/16 | 66.7 | 53.3 | 53.3 | 40.0 | AO:1, HO:6, HB:1, AB:4, HA:2, HAOB:1 |
| 0.50 | 1.00 | 0.000000 | 0.111966 | 12/16 | 41.7 | 66.7 | 25.0 | 66.7 | AO:1, HO:2, HB:2, AB:6, HA:1 |
| 0.75 | 1.00 | 0.008365 | 0.171586 | 13/16 | 61.5 | 69.2 | 23.1 | 69.2 | AO:2, HOB:1, HB:3, HAB:2, AB:3, HA:2 |
| 1.00 | 1.00 | 0.039702 | 0.405045 | 12/16 | 58.3 | 66.7 | 16.7 | 75.0 | AO:1, HOB:1, HB:3, AB:4, HA:2, HAB:1 |

### `OR` (15 cells)
| `rev` | `c` | `mean Phi_4` | `mean win Phi` | Pos | `H`% | `A`% | `O`% | `B`% | Unique winners |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.25 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.50 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.75 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 1.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.00 | 0.50 | 0.014006 | 0.121947 | 6/16 | 83.3 | 33.3 | 66.7 | 16.7 | HO:4, HA:1, AB:1 |
| 0.25 | 0.50 | 0.009691 | 0.073787 | 10/16 | 60.0 | 60.0 | 40.0 | 50.0 | HAB:1, AO:1, HB:1, HA:1, AB:3, HO:3 |
| 0.50 | 0.50 | 0.006347 | 0.058925 | 9/16 | 44.4 | 66.7 | 55.6 | 44.4 | HAO:1, AO:2, HB:1, AB:3, HO:2 |
| 0.75 | 0.50 | 0.003403 | 0.056119 | 9/16 | 33.3 | 77.8 | 44.4 | 55.6 | AB:4, AO:2, HB:1, HO:1, HAO:1 |
| 1.00 | 0.50 | 0.000000 | 0.065736 | 4/16 | 25.0 | 75.0 | 50.0 | 75.0 | AO:1, HOB:1, AB:2 |
| 0.00 | 1.00 | 0.047140 | 0.406715 | 11/16 | 81.8 | 27.3 | 72.7 | 18.2 | HO:8, AB:2, HA:1 |
| 0.25 | 1.00 | 0.027848 | 0.204936 | 15/16 | 60.0 | 60.0 | 60.0 | 46.7 | HAO:2, HO:5, AB:4, HA:1, AOB:2, HB:1 |
| 0.50 | 1.00 | 0.014057 | 0.163417 | 15/16 | 73.3 | 73.3 | 40.0 | 60.0 | HAO:3, AO:1, HB:2, HO:2, AB:3, HAB:4 |
| 0.75 | 1.00 | 0.006487 | 0.196013 | 14/16 | 64.3 | 71.4 | 21.4 | 78.6 | HAO:1, AO:2, HB:4, AB:3, HAB:4 |
| 1.00 | 1.00 | 0.039702 | 0.405045 | 12/16 | 58.3 | 66.7 | 16.7 | 75.0 | AO:1, HOB:1, HB:3, AB:4, HA:2, HAB:1 |

### `MAJ` (15 cells)
| `rev` | `c` | `mean Phi_4` | `mean win Phi` | Pos | `H`% | `A`% | `O`% | `B`% | Unique winners |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.25 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.50 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.75 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 1.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — |
| 0.00 | 0.50 | 0.000000 | 0.151277 | 6/16 | 100.0 | 33.3 | 66.7 | 0.0 | HO:4, HA:2 |
| 0.25 | 0.50 | 0.000000 | 0.079970 | 10/16 | 80.0 | 60.0 | 50.0 | 10.0 | AO:1, HO:4, HA:4, AB:1 |
| 0.50 | 0.50 | 0.000000 | 0.063378 | 8/16 | 75.0 | 50.0 | 62.5 | 37.5 | AO:1, HB:1, HAB:1, HO:3, HAO:1, AB:1 |
| 0.75 | 0.50 | 0.000000 | 0.055321 | 7/16 | 71.4 | 57.1 | 57.1 | 42.9 | AO:1, HB:1, HAB:1, HO:2, HAO:1, AB:1 |
| 1.00 | 0.50 | 0.000000 | 0.065736 | 4/16 | 25.0 | 75.0 | 50.0 | 75.0 | AO:1, HOB:1, AB:2 |
| 0.00 | 1.00 | 0.000000 | 0.418281 | 8/16 | 75.0 | 75.0 | 25.0 | 50.0 | HO:2, HA:2, AB:2, HAB:2 |
| 0.25 | 1.00 | 0.003454 | 0.162061 | 12/16 | 50.0 | 75.0 | 50.0 | 41.7 | AO:1, HO:3, AOB:2, HA:3, AB:3 |
| 0.50 | 1.00 | 0.002564 | 0.167682 | 12/16 | 75.0 | 58.3 | 50.0 | 58.3 | AO:1, HO:3, HAB:3, AB:2, HOB:1, HAO:1, HB:1 |
| 0.75 | 1.00 | 0.011473 | 0.243361 | 13/16 | 76.9 | 61.5 | 38.5 | 76.9 | AO:1, HOB:2, HB:2, HAB:3, HO:1, AB:2, HAOB:1, HA:1 |
| 1.00 | 1.00 | 0.039702 | 0.405045 | 12/16 | 58.3 | 66.7 | 16.7 | 75.0 | AO:1, HOB:1, HB:3, AB:4, HA:2, HAB:1 |

---

## 5. Noise Sweep

| Curve | mean winning `Phi` at `eps` = 0.0 / 0.01 / 0.05 / 0.15 / 0.30 / 0.50 | unreachable at `eps = 0.0` |
|---|---|---|
| `rev=0.0, c=1.0, AND` (=`OR`) | 0.375000 / 0.492965 / 0.406715 / 0.245295 / 0.096417 / 0.000000 | 131 |
| `rev=0.0, c=1.0, MAJ` | 0.250000 / 0.522225 / 0.418281 / 0.224606 / 0.084896 / 0.000000 | 104 |
| `rev=1.0, c=1.0, *` | 0.978759 / 0.590291 / 0.405045 / 0.175016 / 0.059278 / 0.000000 | 32 |
| `rev=0.5, c=0.5, AND` | 0.058964 / 0.056796 / 0.048734 / 0.031998 / 0.012544 / 0.000000 | 0 |
| `rev=0.5, c=0.5, OR` | 0.077286 / 0.074545 / 0.058925 / 0.038103 / 0.015324 / 0.000000 | 0 |
| `rev=0.5, c=0.5, MAJ` | 0.080156 / 0.076573 / 0.063378 / 0.038241 / 0.013402 / 0.000000 | 0 |
| `rev=0.0, c=0.0, *` | 0.000000 throughout | 0 |

Total live `StateUnreachableError`s: **462** (all at `eps = 0.0`); 4,186 negative raw `sia.phi` values (min `-2.467063` bits); 7 tied states across the sweep.

---

## 6. PyPhi 4.0 Upstream Software-Engineering Audit (`results/pyphi_audit.json`)

| Probe | Location (`site-packages/pyphi/`) | Reproduced? | Observation |
|---|---|---|---|
| `PYPHI-01` | `new_big_phi/__init__.py:297-413` | **YES** | 4,186 / 18,480 sweep calls returned negative raw `sia.phi` (min `-2.467063` bits). |
| `PYPHI-02` | `new_big_phi/__init__.py:297-413` | **YES** | 86/704 raw and **4/704 clamped** relabeling asymmetries (max clamped `0.858846` bits). |
| `PYPHI-03` | `tpm.py:478` | No | 0/45 main-grid networks: `infer_cm()` matched the exact structural `cm`. |
| `PYPHI-04` | `network.py:58-75` | No | `Network(tpm, cm=None)` ratio `1.043x` (`3.0472 s` vs `2.9213 s`), 0 drift over 48 evaluations. |
| `PYPHI-05` | `tpm.py:478` | **YES** | A `1e-9` perturbation added 1 false edge in 2 of 3 probes. |
| `PYPHI-06` | `new_big_phi/__init__.py:578` | **YES** | `maximal_complex()` over 48 states: 25 singletons, 7 `NullPhiStructure`, 4 relabeling flips. |
| `PYPHI-07` | `new_big_phi/__init__.py:519-526` | **YES** | `NullPhiStructure.node_indices` raises `AttributeError`. |
| `PYPHI-08` | `tpm.py:329` | **YES** | `conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`. |
| `PYPHI-09` | `exceptions.py:13-19` | **YES** | 462/462 live pickle round-trips doubled the message (58 → 104 chars). |
| `PYPHI-10` | `partition.py:721` | **YES** | `_cut_matrices(4, symmetric=True)`: 32/63 asymmetric. |
| `PYPHI-11` | `validate.py:121-132` (called from `subsystem.py:110-111`) | **YES** | On the bijective reversible map at `eps = 0.0`, `state_reachable` flags 32 subset evaluations although every full-system state has in-degree 1; with `VALIDATE_SUBSYSTEM_STATES = False`, 0 flags and mean winning `Phi` `0.978759 → 1.239380` bits. Candidate upstream issue: subset reachability is judged on the TPM conditioned on the *current* background state. |

---

## 7. Reproducibility

```bash
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reversible_vs_irreversible_gates_n4.study --quick --jobs 2
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reversible_vs_irreversible_gates_n4.study --jobs 2
```
