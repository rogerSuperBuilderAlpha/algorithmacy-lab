# Findings: Algorithmic Precision Agriculture & Autonomous Irrigation Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_precision_agriculture_irrigation_n4/`  
**Branch:** `study/dec18-ag-irrigation-n4`  
**Date:** 2026-12-18  
**Script:** `org_frontier/studies/algorithmic_precision_agriculture_irrigation_n4/run.py`  
**Data:** `results/summary.json`, `results/pyphi_audit.json`  
**Environment:** `/workspace/obgs-venv/bin/python`, pinned PyPhi 4.0 (`b78d0e342`), `--jobs 2`, runtime `86.6 s`.

---

## Executive Summary

We modeled a four-node precision agriculture coordination system — Farmer (`F`), Agronomist (`G`), Autonomous Sensor/Irrigation AI (`A`), and Water Cooperative (`W`) — using exact Integrated Information Theory (IIT 4.0) `pyphi.new_big_phi.sia()` across **90 unique sweep networks** (**100** including controls) and **15,088 exact sweep `sia()` calls** (**16,848** total).

- **5 of 6 pre-registered hypotheses were supported (`H1`, `H2`, `H3`, `H4`, `H6`); 1 was refuted (`H5`).**
- **Automation expels human operators early:** When autonomous irrigation runs without manual override (`a = 1.0, o = 0.0, eps = 0.05`), the automated `{A, W}` loop uniquely wins **100.00% (16/16)** of states across `AND`, `XOR`, and `MAJ` (`mean max Phi = 1.671429` bits, `mean Phi_4 = 0.000000` bits), dropping Farmer `F` and Agronomist `G` to **0.00%** inclusion. Full expulsion already occurs by `a = 0.75`.
- **Manual override restores humans, but only `XOR` integrates all four nodes:** At `(a = 1.0, o = 1.0, eps = 0.05)`, both `F` and `G` recover to `>= 50.0%` inclusion under all three rules (`XOR` 100.00%, `AND` 54.55%, `MAJ` 50.00%). However, `XOR` forms a unique 4-node `{F, G, A, W}` complex on **100.00% (16/16)** of states (`mean Phi_4 = 3.016929` bits; `4.000000` bits at `eps = 0.0`), whereas `AND` hits only **9.09% (1/11 positive states)** (`0.518736` bits) and `MAJ` hits **0.00% (0/14 positive states; all 14 tie across symmetric dyads)** (`0.476421` bits).
- **Main-grid rule ordering:** Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node `Phi_4` strictly orders **`XOR (0.211425) > AND (0.047125) > MAJ (0.030069)` bits**.
- **H5 refuted by noise-assisted stochastic resonance:** 8 of 9 anchor noise curves decay monotonically to `0.000000` bits at `eps = 0.50`. The exception — manual consensus `(0.0, 0.0) MAJ` — is locked at `0.000000` bits at `eps = 0.0`, rises with noise from `0.137861` (`eps = 0.01`) to `0.144067` (`0.05`) and peaks at **`0.147779` bits at `eps = 0.15`**, before falling to `0.110633` (`0.30`) and `0.000000` (`0.50`).
- **PyPhi 4.0 upstream audit:** Reproduced **9 of 10** targeted defects with exact `file:line` references and zero modifications to `site-packages/pyphi/` on disk.

---

## Methodological & Environment Disclosures

1. **Zero on-disk edits to PyPhi:** Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files was `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` both before and after the run.
2. **Unused `graphillion` stub disclosure:** The environment contains a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` because `graphillion` could not be compiled on this Linux box. Its `setset` class is only invoked by PyPhi's relations/combinatorics paths and is never called during whole-system `pyphi.new_big_phi.sia()` or any probe in this study.
3. **Deterministic `eps = 0.0` reachability:** On deterministic corners, unreachable 4-node states and unreachable background-conditioned sub-systems raise `pyphi.exceptions.StateUnreachableError`. Unreachable 4-node states are skipped; unreachable sub-systems within a reachable 4-node state are recorded as `Phi = 0.0`.

---

## Controls (C1–C3)

| Control | Design | Result | Verdict |
|---|---|---|---|
| **C1 (Decoupled Null)** | 4-node network with `f_i = 0.5`, `cm = 0` (16 states × 11 subsystems = 176 `sia()` calls) | `mean max Phi = 0.000000` bits | **PASS** |
| **C2 (Node-Relabeling Invariance)** | Reverse `(F, G, A, W) -> (W, A, G, F)` on 9 anchor cells at `eps = 0.05` (1,584 subsystem pairs) | `max TPM isomorphism error = 0.0`; **0 / 1,584** clamped `Phi` asymmetries (`max = 0.0`); **56 / 1,584** raw `sia.phi` asymmetries (logged under `PYPHI-AG-02`) | **PASS (clamped); raw bug logged** |
| **C3 (`eps = 0.50` Collapse)** | All 9 anchor cells at `eps = 0.50` (1,584 `sia()` calls) | `max mean Phi = 0.000000` bits | **PASS** |

---

## Hypothesis Verdicts (H1–H6)

| Hypothesis | Pre-Registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **H1 (Automation Expulsion)** | At `(1.0, 0.0, eps=0.05)`, `{A, W}` uniquely wins 16/16 across all 3 rules; `F = G = 0%`; `mean Phi_4 = 0` | `{A, W}` uniquely wins **16/16 (100.00%)** across `AND`, `XOR`, `MAJ`; `F = 0.00%`, `G = 0.00%`; `mean Phi_4 = 0.000000` bits (`mean max Phi = 1.671429` bits) | **SUPPORTED** |
| **H2 (Manual Override Recovery)** | At `(1.0, 1.0, eps=0.05)`, both `F >= 50%` and `G >= 50%` among positive-`Phi` states across all 3 rules | `XOR`: `F = 100.00%`, `G = 100.00%` (16/16 pos); `AND`: `F = 54.55%`, `G = 54.55%` (11/16 pos); `MAJ`: `F = 50.00%`, `G = 50.00%` (14/16 pos) | **SUPPORTED** |
| **H3 (Rule Separation at Full Override)** | At `(1.0, 1.0, eps=0.05)`, `XOR >= 80%` unique 4-node wins with highest `mean Phi_4`; `AND` & `MAJ < 50%` | `XOR`: **100.00%** (16/16) unique `FGAW`, `mean Phi_4 = 3.016929` bits; `AND`: **9.09%** (1/11), `0.518736` bits; `MAJ`: **0.00%** (0/14, 14 ties), `0.476421` bits | **SUPPORTED** |
| **H4 (Main-Grid Ordering & Manual Baseline)** | Main-grid mean clamped `Phi_4` orders `XOR > AND > MAJ`; at `a = 0.0`, `A = 0.0%` | `XOR (0.211425) > AND (0.047125) > MAJ (0.030069)` bits; max `A` inclusion across all 15 `a = 0.0` cells = `0.00%` | **SUPPORTED** |
| **H5 (Monotonic Noise Decay)** | All 9 anchor noise curves non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.0` | 8/9 monotonic; **`(0.0, 0.0) MAJ` non-monotonic** (`0.137861 -> 0.144067 -> 0.147779 -> 0.110633 -> 0.000000`, peaking at `eps = 0.15`) | **REFUTED** |
| **H6 (PyPhi 4.0 Upstream Audit)** | Reproduce `>= 6` distinct PyPhi 4.0 defects with `file:line` refs and zero disk edits | **9 / 10** probes reproduced; 0/77 files modified | **SUPPORTED** |

---

## Key Quantitative Results

### 1. Automation Expulsion Along `o = 0.0` (`eps = 0.05`)

| `(a, o)` | Rule | `mean Phi_4` (bits) | `mean max Phi` (bits) | `F` incl. | `G` incl. | `A` incl. | `W` incl. | Unique Winners |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `(0.00, 0.00)` | AND | 0.000000 | 0.711553 | 71.43% | 71.43% | 0.00% | 71.43% | `FGW:2, FG:2, FW:2, GW:2` (6 ties) |
| `(0.00, 0.00)` | XOR | 0.000000 | 0.688776 | 100.00% | 100.00% | 0.00% | 100.00% | `FGW:8` (8 pos states) |
| `(0.00, 0.00)` | MAJ | 0.000000 | 0.144067 | 66.67% | 66.67% | 0.00% | 66.67% | `FG:4, FW:4, GW:4` (12 pos states) |
| `(0.50, 0.00)` | AND | 0.023799 | 0.277530 | 12.50% | 12.50% | 87.50% | 100.00% | `AW:14, FGW:2` |
| `(0.50, 0.00)` | XOR | 0.008919 | 0.248031 | 31.25% | 31.25% | 68.75% | 100.00% | `AW:11, FGW:5` |
| `(0.50, 0.00)` | MAJ | 0.000000 | 0.234140 | 12.50% | 12.50% | 87.50% | 87.50% | `AW:14, FG:2` |
| `(0.75, 0.00)` | AND / XOR / MAJ | 0.005864 / 0.003431 / 0.000000 | 0.460057 / 0.467476 / 0.468171 | 0.00% | 0.00% | 100.00% | 100.00% | `AW:16` (all 3 rules) |
| `(1.00, 0.00)` | AND / XOR / MAJ | 0.000000 | 1.671429 | 0.00% | 0.00% | 100.00% | 100.00% | `AW:16` (all 3 rules) |

### 2. Override Threshold Along `a = 1.0` (`eps = 0.05`)

- At `o = 0.25`, `{A, W}` still wins **16/16** across all three rules (`F = G = 0.00%`).
- At `o = 0.50`, `AND` remains locked at `{A, W}` **16/16** (`F = G = 0.00%`), `MAJ` reaches `F = G = 12.50%`, and `XOR` reaches `F = G = 25.00%`.
- At `o = 0.75`, **`XOR` snaps to 100.00% unique 4-node `{F, G, A, W}`** (`mean Phi_4 = 1.073028` bits), while `AND` (`F = G = 21.88%`) and `MAJ` (`F = G = 31.25%`) remain dominated by `{A, W}`.
- At `o = 1.00`, `XOR` reaches `mean Phi_4 = 3.016929` bits (`16/16` unique `FGAW`), `AND` reaches `0.518736` bits (`1/11` unique `FGAW`, `F = G = 54.55%`), and `MAJ` reaches `0.476421` bits (`0/14` unique `FGAW`, all 14 positive states tied across dyads, `F = G = 50.00%`).

### 3. Deterministic Corners (`eps = 0.0`) & Noise-Assisted Resonance

At `eps = 0.0`:
- `(0.0, 0.0) MAJ` has 4 reachable states, all locked at `0.000000` bits. Adding noise breaks majority consensus lock-in, lifting `mean max Phi` to `0.137861` (`eps = 0.01`), `0.144067` (`0.05`), and peaking at **`0.147779` bits at `eps = 0.15`** before dropping to `0.110633` (`0.30`) and `0.000000` (`0.50`).
- `(1.0, 0.0)` gives exact `{A, W}` wins on 4/4 reachable states at `2.000000` bits across all three rules.
- `(1.0, 1.0) XOR` has 16/16 reachable states, all uniquely won by `{F, G, A, W}` at exact **`4.000000` bits** (`AND`: 6 reachable, 1 positive state `FGAW` at `2.000000` bits; `MAJ`: 8 reachable, 6 positive tied states, `mean max Phi = 1.500000` bits, `mean Phi_4 = 1.245112` bits).

---

## PyPhi 4.0 Upstream Defect Audit (`results/pyphi_audit.json`)

| ID | Status | PyPhi Location | Empirical Finding |
|---|---|---|---|
| **PYPHI-AG-01** | **REPRODUCED** | `pyphi/new_big_phi/__init__.py:297-413` | **2,549 / 15,088** sweep `sia()` calls returned negative raw `sia.phi` (min `-3.376189` bits). |
| **PYPHI-AG-02** | **REPRODUCED** | `pyphi/new_big_phi/__init__.py:297-413` | **56 / 1,584** C2 raw relabeling asymmetries up to **`0.584115` bits** (`(0.0, 0.0) MAJ`, state `0001`, subsystem `FGW`: `0.000000` vs `-0.584115` bits) under exact TPM isomorphism (`max err = 0.0`). Clamped `Phi` had 0 asymmetries. |
| **PYPHI-AG-03** | **REPRODUCED** | `pyphi/convert.py:218-275`; `pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` float64 drift (`2.220446e-16`) mutated `ExplicitTPM.infer_cm()` on **75 / 75** main-grid networks (**264 false edges**). |
| **PYPHI-AG-04** | **REPRODUCED** | `pyphi/network.py:58-75` | `Network(tpm, cm=None)` slowed sparse `(1.0, 0.0, XOR)` by **`14.67x`** (`0.0124 s -> 0.1816 s`) and introduced **`0.749510` bits** of raw `sia.phi` drift. |
| **PYPHI-AG-05** | Not reproduced (slowdown bar) | `pyphi/tpm.py:478-488` | A `1e-9` perturbation did create a false edge in `infer_cm()` (`4 -> 5` edges), but on this sparse 4-edge network did not trigger a `> 1.5x` slowdown (`0.78x`, `0.0124 s -> 0.0096 s`). |
| **PYPHI-AG-06** | **REPRODUCED** | `pyphi/new_big_phi/__init__.py:519-526` | `NullPhiStructure` lacks `.node_indices`, raising `AttributeError` when callers read `.node_indices` on `maximal_complex()` output. |
| **PYPHI-AG-07** | **REPRODUCED** | `pyphi/tpm.py:329-347` | `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D SBN TPM. |
| **PYPHI-AG-08** | **REPRODUCED** | `pyphi/exceptions.py:13-19` | `StateUnreachableError` doubles its message on pickle/unpickle (`58 -> 104` chars), reproduced both directly and live across `ProcessPoolExecutor` during `eps = 0.0` runs. |
| **PYPHI-AG-09** | **REPRODUCED** | `pyphi/partition.py:721-745` | `_cut_matrices(4, symmetric=True)` returns **32 / 63** asymmetric cut matrices. |
| **PYPHI-AG-10** | **REPRODUCED** | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` on `AND (1.0, 1.0, eps=0.05)` returned **5 / 16** `NullPhiStructure` objects and flipped winning complexes on **4 / 16** states under exact node reversal. |

---

## Reproducibility

Quick CI verification (`~6.5 s`):

```bash
python ci/reproduce.py precision-agriculture-irrigation-n4-quick
```
