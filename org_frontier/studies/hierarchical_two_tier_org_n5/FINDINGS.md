# Findings — Hierarchical Two-Tier Organization (n = 5)

**Study:** `org_frontier/studies/hierarchical_two_tier_org_n5/`  
**Branch:** `study/dec18-hierarchical-two-tier-n5`  
**Date:** 2026-12-18  
**Pre-registration:** `hypotheses.md` (committed before any PyPhi execution)  
**Data:** `results/summary.json`, `results/pyphi_audit.json`

---

## 1. Executive Summary

We ran an exact `n = 5` Integrated Information Theory (IIT 4.0) study of a two-tier hierarchical organization `(E, M_H, M_A, W1, W2)` — top executive `E`, middle-tier human manager `M_H` and algorithmic manager `M_A`, and frontline workers `W1, W2` — sweeping vertical command/feedback coupling `v in {0.0, 0.5, 1.0}`, horizontal cross-tier peer coordination `h in {0.0, 0.5, 1.0}`, logic rules `{AND, XOR, MAJ}`, and corner channel noise `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`.

- **Scale:** `72` unique networks (`27` main grid at `eps = 0.05` + `45` additional corner noise networks; `54` corner evaluations), **`60,548` exact `pyphi.new_big_phi.sia()` calls**, runtime **`466.49 s`** (`--jobs 2`, `PROGRESS_BARS = False`, `PARALLEL = False`).
- **Controls:** **C1 PASS** (`eps = 0.50` null: `max_clamped_phi = 0.000000` across all 9 corner networks), **C2 PASS (clamped)** (`0 / 2,496` clamped relabeling asymmetries, `max_clamped_diff = 7.77e-16`; `214 / 2,496` raw asymmetries up to `0.728429` bits logged under PyPhi audit), **C3 PASS** (`0 / 77` PyPhi `.py` files modified relative to pinned `b78d0e342`).
- **Hypotheses:** **H1, H3, H5, H6 supported; H2 and H4 refuted.**
- **Core finding:** Adding horizontal peer coordination (`M_H <-> M_A` and `W1 <-> W2`) to a vertical hierarchy more than doubles full-system `Phi_5` under `AND` (`0.043247 -> 0.089565` bits) and `XOR` (`0.207207 -> 0.432655` bits), but **collapses full-system `Phi_5` to exact `0.000000` bits under `MAJ`** (down from `0.034658` bits). Even in a pure vertical tree (`v = 1, h = 0`), the top executive `E` is included in the winning complex in only **`41.7%`** of states (`AND 25.0%`, `XOR 50.0%`, `MAJ 50.0%`), because vertical manager-worker dyads routinely out-integrate the executive.

---

## 2. Pre-registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Key Exact Measurements |
|---|---|---|
| **H1** (Vertical vs. Horizontal vs. Matrix `Phi_5`) | **Supported** | `(v=0, h=1)` = `0.000000` across all 3 rules; `(v=1, h=0)` mean = `0.095037` bits; `(v=1, h=1)` mean = `0.174074` bits (`+83.2%` over pure vertical). |
| **H2** (Executive `E` inclusion & expulsion) | **Refuted** | `(v=0, h=1)` = `0.0%`, and `MAJ` drops `25.0 pp` from `50.0%` at `(1,0)` to `25.0%` at `(1,1)`, **but** pure vertical `(1,0)` mean `E` inclusion is only `41.7%` (well below the pre-registered `>= 75.0%`). |
| **H3** (Full 5-node win rate) | **Supported** | Overall main-grid full-system win rate = `2.20%` (`19 / 864` states, `< 50%`); `0.0%` for all `v = 0`; peaks at `50.0%` (`16 / 32` states) at `(v=1, h=1, XOR)`. |
| **H4** (Rule ordering on connected `v > 0` networks) | **Refuted** | Observed ordering is `XOR (0.124238) > AND (0.044262) > MAJ (0.010269)` (not `XOR > MAJ > AND`). `XOR / AND = 2.81x` (`>= 2.0x`), but `AND` beats `MAJ` by `4.31x`. |
| **H5** (Noise monotonicity on connected corners) | **Supported** | `6 / 6` curves strictly monotone non-increasing over `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`, hitting `0.000000` at `eps = 0.50`. At `eps = 0.0`, `mean Phi_5` stays `>= eps=0.01`, though `mean_win_phi` drops sharply on `AND` and `(1,0,MAJ)` due to `4,348` live `StateUnreachableError`s. |
| **H6** (PyPhi 4.0 upstream defects) | **Supported** | **`8 / 10`** tracked defects reproduced on unmodified PyPhi `b78d0e342` (`0 / 77` files modified). |

---

## 3. Main Grid Results (`27` Networks, `eps = 0.05`)

| `v` | `h` | Rule | Mean `Phi_5` | Max `Phi_5` | Mean Win `Phi` | `E` Incl. | Full-5 Win | Top Winning Complex (count/32) |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 0.0 | 0.0 | AND/XOR/MAJ | 0.000000 | 0.000000 | 0.000000 | 0.0% | 0.0% | `NONE` (32) |
| 0.0 | 0.5 | AND/XOR/MAJ | 0.000000 | 0.000000 | 0.563526 | 0.0% | 0.0% | `M_H,M_A` (32) |
| 0.0 | 1.0 | AND/XOR/MAJ | 0.000000 | 0.000000 | 1.671429 | 0.0% | 0.0% | `M_H,M_A` (32) |
| 0.5 | 0.0 | AND | 0.005657 | 0.181032 | 0.098224 | 25.0% | 0.0% | `M_H,W1` (11) |
| 0.5 | 0.0 | XOR | 0.049203 | 0.098406 | 0.079740 | 50.0% | 0.0% | `E,M_H,W1` (16) |
| 0.5 | 0.0 | MAJ | 0.009642 | 0.077140 | 0.143761 | 37.5% | 0.0% | `M_H,W1` (20) |
| 0.5 | 0.5 | AND | 0.016589 | 0.530853 | 0.175182 | 3.1% | 3.1% | `W1,W2` (21) |
| 0.5 | 0.5 | XOR | 0.008317 | 0.266155 | 0.082503 | 31.3% | 0.0% | `M_H,M_A` (7) |
| 0.5 | 0.5 | MAJ | 0.002442 | 0.039066 | 0.209254 | 12.5% | 0.0% | `W1,W2` (16) |
| 0.5 | 1.0 | AND | 0.023370 | 0.747852 | 0.547602 | 0.0% | 0.0% | `W1,W2` (26) |
| 0.5 | 1.0 | XOR | 0.012508 | 0.400266 | 0.352379 | 37.5% | 0.0% | `W1,W2` (8) |
| 0.5 | 1.0 | MAJ | 0.000000 | 0.000000 | 0.643717 | 0.0% | 0.0% | `W1,W2` (26) |
| 1.0 | 0.0 | AND | 0.043247 | 1.383904 | 0.354479 | 25.0% | 0.0% | `M_H,W1` (11) |
| 1.0 | 0.0 | XOR | 0.207207 | 0.414413 | 0.219254 | 50.0% | 0.0% | `E,M_H,W1` (16) |
| 1.0 | 0.0 | MAJ | 0.034658 | 0.277261 | 0.328763 | 50.0% | 0.0% | `M_H,W1` (12) |
| 1.0 | 0.5 | AND | 0.087145 | 2.590837 | 0.269748 | 31.3% | 3.1% | `M_H,W1` (8) |
| 1.0 | 0.5 | XOR | 0.035537 | 1.137188 | 0.222053 | 21.9% | 3.1% | `M_H,M_A` (12) |
| 1.0 | 0.5 | MAJ | 0.014875 | 0.140642 | 0.298476 | 25.0% | 0.0% | `M_H,W1` (14) |
| 1.0 | 1.0 | AND | 0.089565 | 2.866083 | 0.308537 | 28.1% | 0.0% | `NONE` (13) |
| 1.0 | 1.0 | XOR | 0.432655 | 0.865311 | 0.432655 | 50.0% | 50.0% | `E,M_H,M_A,W1,W2` (16) |
| 1.0 | 1.0 | MAJ | 0.000000 | 0.000000 | 0.386094 | 25.0% | 0.0% | `W1,W2` (10) |

---

## 4. Corner Noise Sweep Summary (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

- On `(v=1, h=0)`: `XOR` `Phi_5` falls smoothly from `0.250000` (`eps=0.00`) -> `0.241398` (`0.01`) -> `0.207207` (`0.05`) -> `0.126460` (`0.15`) -> `0.038339` (`0.30`) -> `0.000000` (`0.50`). `AND` falls from `0.062500` -> `0.058157` -> `0.043247` -> `0.019232` -> `0.004240` -> `0.000000`. `MAJ` falls from `0.041504` -> `0.040114` -> `0.034658` -> `0.022057` -> `0.007746` -> `0.000000`.
- On `(v=1, h=1)`: `XOR` `Phi_5` falls from `0.500000` (`0.00`) -> `0.487524` (`0.01`) -> `0.432655` (`0.05`) -> `0.273907` (`0.15`) -> `0.079549` (`0.30`) -> `0.000000` (`0.50`). `AND` falls from `0.125000` -> `0.117150` -> `0.089565` -> `0.042459` -> `0.009493` -> `0.000000`. `MAJ` remains exact `0.000000` across all six noise levels.
- Deterministic `eps = 0.0` triggers `4,348` live `StateUnreachableError`s across the corner networks (including `16/32` full states on `(1,0,AND)`, `(1,0,XOR)`, `(1,1,XOR)` and `20/32` on `(1,1,AND)`), pulling `mean_win_phi` down sharply on `(1,0,AND)` (`0.190139` vs `0.415403` at `eps=0.01`) and `(1,1,AND)` (`0.187500` vs `0.384584` at `eps=0.01`).

---

## 5. PyPhi 4.0 Upstream Audit (`8 / 10` Reproduced)

Full structured output is in `results/pyphi_audit.json`. Reproduced defects on unmodified pinned PyPhi `b78d0e342` (`0 / 77` files modified):

1. **`PYPHI-N5-01`** (`pyphi/new_big_phi/__init__.py:369-413`): **`4,034 / 60,548`** `sia()` calls returned negative raw `phi` (min `-4.080316` bits).
2. **`PYPHI-N5-02`** (`pyphi/subsystem.py:977-1056; pyphi/new_big_phi/__init__.py:369-413`): **`214 / 2,496`** C2 relabeling checks showed raw `phi` asymmetry (max `0.728429` bits; clamped `0 / 2,496`, max `7.77e-16`).
3. **`PYPHI-N5-04`** (`pyphi/tpm.py:478-488`): A `1e-9` TPM perturbation caused `ExplicitTPM.infer_cm()` to hallucinate **`17` ghost edges** (`8 -> 25`), triggering a **`3.006x` slowdown** (`0.3228 s -> 0.9705 s`) and **`0.156563` bits** raw `phi` drift.
4. **`PYPHI-N5-05`** (`pyphi/partition.py:721-745`): `_cut_matrices(5, symmetric=True)` yielded **`992 / 1,023` (`96.97%`)** asymmetric matrices.
5. **`PYPHI-N5-06`** (`pyphi/exceptions.py:13-19`): All **`4,348 / 4,348`** live `StateUnreachableError`s doubled their error string on pickle round-trip.
6. **`PYPHI-N5-07`** (`pyphi/new_big_phi/__init__.py:519-526`): `NullPhiStructure` returned by `maximal_complex()` on `eps = 0.50` raises `AttributeError` on `.subsystem`.
7. **`PYPHI-N5-08`** (`pyphi/tpm.py:329-347`): `ExplicitTPM.conditionally_independent()` crashes with `ValueError` on a valid 2D `(32, 5)` state-by-node TPM.
8. **`PYPHI-N5-09`** (`pyphi/tpm.py:675-709`): `backward_tpm()` ignores `VALIDATE_SUBSYSTEM_STATES = False` and raises `StateUnreachableError` on `(1, 0, 0, 0, 0)`.

Not reproduced on this study's probes: `PYPHI-N5-03` (`cm=None` slowdown `0.922x`, drift `0.0`) and `PYPHI-N5-10` (`maximal_complex` relabeling flips `0 / 16` on `(1.0, 1.0, MAJ, 0.05)`).

### Environment Disclosure

The virtualenv `/workspace/obgs-venv` contains an unused minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (raising `RuntimeError` if `setset` is ever called). Exact whole-system `pyphi.new_big_phi.sia()` never invokes `graphillion`, and `0 / 77` PyPhi source files are modified.
