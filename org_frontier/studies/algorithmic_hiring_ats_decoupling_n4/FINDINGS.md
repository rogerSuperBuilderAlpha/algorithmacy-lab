# Findings: Algorithmic Hiring / ATS Resume Screening & Applicant-Employer Decoupling (n = 4)

**Study**: `org_frontier/studies/algorithmic_hiring_ats_decoupling_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-ats-hiring-n4`  
**Pre-registration**: [`hypotheses.md`](hypotheses.md) (Commit 1: `78fea73d`)  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Scale**: 135 exact IIT-4.0 network cells (75 main grid at `eps = 0.05` + 60 noise-sweep cells), 2,160 full-network states, 23,760 subsystem `sia` evaluations (grid 70.0s, total 105.6s including controls and audit at `--jobs 2`).

## Executive Summary

**Verdict tally**: `H1 S, H2 R, H3 R, H4 R, H5 S, H6 S` (Controls `C1–C3` all **PASS**).

The 4-node hiring pipeline `(A, F, H, K)` **never** becomes the maximal complex: unique 4-node wins `u4 = 0` and `whole_win = 0` in all 75 main-grid cells, and `mean max(0, Phi_4)` peaks at only `0.0268` bits (`XOR`, `g = s = 0.5`). Coordination lives in 2- and 3-node complexes.

- **Arms-race capture (H1 supported)**: at full gaming `g = 1, s = 0`, the adversarial dyad `{F, K}` is the unique maximal complex on **100% (16/16)** of states in `AND`, `XOR`, and `MAJ`, with Applicant `A` and Hiring Manager `H` inclusion **0.0%**.
- **No whole pipeline to overtake (H2 refuted on its second clause)**: `{F, K}` does overtake the pipeline core at `g* = 0.25` (`AND`, `MAJ`) and `g* = 0.50` (`XOR`), but the whole 4-node system never wins even at `g = 0` (`whole_win = 0.0` at both `g = 0` and `g = 1`), because `K` is decoupled at `g = 0`. The baseline core is the triad `{A, F, H}` (`XOR`: 16/16), the dyad `{F, H}` (`MAJ`: 16/16), or a split `{F, H}` 4 / `{A, F, H}` 4 / `NONE` 8 (`AND`).
- **Work samples restore `{A, H}` only below full gaming, and tie at full gaming (H3 refuted)**: at `g = 1`, raising `s` from 0 to 0.75 leaves `{F, K}` at 100% in all rules; at `s = 1`, all 16 states in all 3 rules are exact `{A, H}` vs `{F, K}` ties (`TIE:AH|FK`), so unique `{A, H}` wins stay 0. At `g = 0.75, s = 1`, work samples do restore unique `{A, H}`: `AND` 16/16, `MAJ` 14/16, but `XOR` only 4/16 (`{F, K}` 12/16).
- **Rule differences (H4 refuted)**: over the 24 non-baseline main cells, `mean max(0, Phi_4)` orders `XOR (0.005742) > AND (0.000658) > MAJ (0.000000)`; `u4 = 0` for all rules.
- **Noise (H5 supported, mostly vacuously)**: 0/15 canonical series violate monotonicity, but only 2/15 series (`(g, s) = (0.5, 0.5)` in `AND` and `XOR`) are nonzero: `AND` `0.00420 -> 0.00366 -> 0.00244 -> 0.00102 -> 0`, `XOR` `0.03193 -> 0.02680 -> 0.01647 -> 0.00636 -> 0`.

## Controls

| Control | Description | Measured | Status |
|---|---|---|---|
| **C1** | K-decoupled no-gaming control, `g = 0`, all 5 `s`, 3 rules (15 cells) | `K` in unique winners: 0; `max Phi_4 = 0.000000` | **PASS** |
| **C2** | Relabeling invariance on untied positive-`Phi_4` states (cyclic at `(0.5, 0.5)`, reversal at `(0.25, 0.75)`) | 9 untied positive states, `max_diff = 1.18e-16` | **PASS** |
| **C3** | High-noise collapse at `eps = 0.50` (15 cells) | `max subset phi = 0.000000` | **PASS** |

Analytical `cm` matched `ExplicitTPM(tpm).infer_cm()` in all 120 cells with `eps < 0.5`; the 15 `eps = 0.50` cells differ only because a constant TPM infers an all-zero `cm`.

## Pre-registered Hypothesis Verdicts

| Hypothesis | Verdict | Exact numbers |
|---|---|---|
| **H1** `{F, K}` dyad decouples `A`, `H` at `(1, 0)` | **Supported (S)** | `fk = 1.0000`, `incl(A) = incl(H) = 0.0`, `u4 = 0` in all 3 rules. |
| **H2** critical `g*` where `{F, K}` overtakes whole-pipeline | **Refuted (R)** | `g*` exists: `AND 0.25`, `XOR 0.50`, `MAJ 0.25` (`fk` at `s = 0`: `AND 0, 0.5625, 0.875, 1, 1`; `XOR 0, 0, 0.375, 1, 1`; `MAJ 0, 0.25, 1, 1, 1`). But `whole_win(g=0, s=0) = whole_win(g=1, s=0) = 0` in all rules, failing the pre-registered second clause. |
| **H3** work-sample `s` restores `{A, H}` or 4-node integration at `g = 1` | **Refuted (R)** | `ah + u4`: `0 -> 0` and `incl(A) + incl(H)`: `0 -> 0` from `s = 0` to `s = 1` in all 3 rules; `ah > fk` at `(1, 1)` in 0/3 rules. At `(1, 1)` every state is `TIE:AH|FK` (16/16 per rule). |
| **H4** `XOR > MAJ > AND` | **Refuted (R)** | `mean_phi4_pos`: `XOR 0.005742 > AND 0.000658 > MAJ 0.000000`; `mean u4 = 0` for all rules. |
| **H5** noise monotonicity | **Supported (S)** | 0/15 violations (13/15 series identically zero). |
| **H6** PyPhi audit >= 3 issues | **Supported (S)** | 7 issues logged. |

## Main-grid winner map (unique maximal complex counts out of 16 states)

| rule | (g, s) | winners |
|---|---|---|
| AND | (0, 0) | FH 4, AFH 4, NONE 8 |
| AND | (0.25, 0) | FH 5, FK 9, AFH 2 |
| AND | (0.5, 1.0) | AH 16 |
| AND | (0.75, 1.0) | AH 16 |
| XOR | (0, 0) | AFH 16 |
| XOR | (0.25, 0) | AFH 16 |
| XOR | (0.5, 0) | FK 6, AFH 10 |
| XOR | (0.75, 1.0) | AH 4, FK 12 |
| MAJ | (0, 0) | FH 16 |
| MAJ | (0.5, 0.75) | AH 14, FK 2 |
| all | (1, 0) | FK 16 |
| all | (1, 1) | TIE AH\|FK 16 |

Full per-cell data: [`results/grid_results.csv`](results/grid_results.csv), [`results/summary.json`](results/summary.json).

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

No file under `site-packages/pyphi/` was modified (pinned `b78d0e34`; no `.py` newer than 2026-12-17).

| ID | Location | Finding |
|---|---|---|
| `PYPHI-ATS-01` | `pyphi/network.py:94-106` | `Network(tpm, cm=None)` defaults to all-ones CM; at `g = s = 0` (K decoupled) 4-node `sia` slows **23.59x (AND), 80.55x (XOR), 42.92x (MAJ)**; positive `Phi_4` unchanged. |
| `PYPHI-ATS-02` | `pyphi/tpm.py:470-475`, `pyphi/tpm.py:478-488`, `pyphi/new_big_phi/__init__.py:290-295` | Ghost gaming `g = 1e-6` makes `infer_cm()` add **3 edges** per rule via exact `!=`; slowdown vs `g = 0` **22.73x / 133.46x / 73.31x**. `PRECISION = 6` vs 13: **23** MIP flips, **25** sign flips, **5** false-positive `Phi_4 > 0`, max abs error `1.14e-6`. |
| `PYPHI-ATS-03` | `pyphi/new_big_phi/__init__.py:381-405` | Negative `sia.phi` on **2,273 / 23,760 (9.57%)** calls, worst `-1.532099`. Relabeling: positive states max diff `1.18e-16`; negative states break on **35 / 68**, max diff `0.189491` bits. |
| `PYPHI-ATS-04` | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` returned `NullPhiStructure` without `node_indices` on **12 / 240** calls, and collapsed **48 / 48** tied positive states (incl. the `{A,H}` vs `{F,K}` ties at `(1, 1)`) to a single complex. |
| `PYPHI-ATS-05` | `pyphi/convert.py:218-300` (`sbs2sbn` 218, `sbn2sbs` 278), `pyphi/tpm.py:470-475` | `sbn2sbs -> sbs2sbn` returns shape `(2,2,2,2,4)` instead of `(16,4)`; after Fortran-order reshape the drift is only `2.22e-16`, yet `infer_cm()` gains **596 spurious edges across 75 / 75** main-grid networks. |
| `PYPHI-ATS-06` | `pyphi/jsonify.py:186`, `pyphi/new_big_phi/__init__.py:164`, `pyphi/warnings.py:13-22`, `pyphi/exceptions.py:13-19` | `jsonify.dumps` raises `KeyError: '_ties'` on `sia` results and `NullPhiStructure` (with warning "Serializing ties ... not currently supported"); pickle OK. Deterministic `eps = 0` `AND` at `(1, 0)`: **8 / 16** states raise `StateUnreachableError`. |
| `PYPHI-ATS-07` | `pyphi/new_big_phi/__init__.py:350-360` | Dead code: `if partitions == 'GENERAL'` nested inside `if partitions is None`. |

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.algorithmic_hiring_ats_decoupling_n4.study --jobs 2
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.algorithmic_hiring_ats_decoupling_n4.study --quick --jobs 2
```
