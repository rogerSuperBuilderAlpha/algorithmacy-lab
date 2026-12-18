# Findings: `stochastic_link_dropout_n4`

**Study:** `stochastic_link_dropout_n4`  
**Date:** 2026-12-18  
**Pre-registration commit:** `a7b147f55324e7439b5e78ccb1108d568918bf03` (`hypotheses.md` committed alone before any PyPhi execution)  
**Engine:** Pinned PyPhi `b78d0e342` (`1.2.1.dev1470+gb78d0e342`), exact `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`.  
**Scale:** `n = 4` nodes `(H, A, R, O)`, 144 configurations (54 main-sweep + 90 corner-noise), **24,916** exact `sia()` calls (24,068 sweep + 848 C2 relabeling), completed in 337.27 s.

## Executive Summary

**H2, H5, and H6 are SUPPORTED; H1, H3, and H4 are REFUTED.** All three controls (**C1, C2 clamped, C3**) **PASS**.

Three headline discoveries emerge from intermittent link dropout in a strongly integrated 4-node oversight network (`H` human, `A` AI, `R` regulator, `O` outcome):

1. **Non-monotonic rebound under `MAJ` symmetric dropout (refutes H1 and H3a):** While 8 of 9 `(rule, mode)` series decay monotonically, `MAJ` under `symmetric_both` (`H -> O` and `A -> O` both dropping independently) falls from `0.476421` bits (`p_drop = 0.0`) to a minimum of `0.075011` bits at `p_drop = 0.6`, then **rebounds upward** to `0.076100` (`p_drop = 0.8`) and `0.090896` bits (`p_drop = 1.0`, `+21.2%` above `p_drop = 0.6`). Simultaneously, the full 4-node complex re-emerges as the winning complex in `12.5%` of states (`2/16`) at `p_drop >= 0.8` after winning `0.0%` at `p_drop <= 0.6`.
2. **First-step cliff at `p_drop = 0.0 -> 0.2`:** Even 20% link dropout destroys **79.4% (`MAJ`) to 81.8% (`AND`) to 85.3% (`XOR`)** of total `symmetric_both` whole-system integration. Under `AND` `symmetric_both`, `Φ_4` hits an exact zero threshold at `p_drop >= 0.6`.
3. **Rule resilience hierarchy (`MAJ > AND > XOR`) and `XOR` subcomplex retreat (supports H5, refutes H4):** Under single-link `human_only` dropout at `eps = 0.05`, `MAJ` retains exactly **1/3** (`33.33%`, `0.158807 / 0.476421`), `AND` retains **8.38%** (`0.043444 / 0.518736`), and `XOR` collapses to **0.00%** (`0.000000` bits across all 3 modes). Yet `XOR` keeps human `H` inclusion at **100.0%** (`16/16` states) even at `p_drop = 1.0` because severing `H -> O` turns `O` into a 0.5 coin flip and ejects `O`, leaving the 3-node subcomplex `{H, A, R}` to win all 16 states.

## Controls (C1–C3)

| Control | Check | Result |
|---|---|---|
| **C1 (Null `eps = 0.50`)** | 18 configs × 16 states × 11 subsets | **PASS** — max clamped `Φ_4 = 0.000000` bits |
| **C2 (Relabeling invariance)** | 424 permutation pairs (`swap_HA`, `swap_HA_RO`, 848 `sia()` calls) | **PASS (clamped)** — `0/424` clamped asymmetries (`max = 4.44e-16` bits); `78/424` raw `sia.phi` asymmetries (`max = 2.129283` bits, logged as `PYPHI-06`) |
| **C3 (Engine integrity)** | SHA-256 comparison of installed PyPhi vs `b78d0e342` | **PASS** — `0/77` PyPhi `.py` files modified; git status clean |

**Environment disclosure (`graphillion.py`):** The Python 3.13 virtual environment contains an unused 8-line `graphillion.py` stub in `site-packages/` because optional dependency `graphillion` fails to build on Python 3.13 Linux. Whole-system `pyphi.new_big_phi.sia()` never invokes `graphillion.setset`; the stub is logged as `PYPHI-07`.

## Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Quantitative Evidence (`eps = 0.05`) |
|---|---|---|
| **H1 (Monotonic decay)** | **REFUTED** | `8/9` monotone, `9/9` strict drop (`p=1.0 < p=0.0`). `MAJ` `symmetric_both` rebounds: `0.075011 (0.6) -> 0.076100 (0.8) -> 0.090896 (1.0)`. |
| **H2 (`human_only` vs `ai_only` symmetry)** | **SUPPORTED** | `18/18` `(rule, p_drop)` cells match within `2.78e-17` bits (bar: `1e-6`). |
| **H3 (Threshold / phase-transition under `symmetric_both`)** | **REFUTED** | Condition (a) `2/3` (`AND`: `0.000000 < 0.021722` PASS; `XOR`: `0.000000 == 0.000000` PASS; `MAJ`: `0.090896 >= 0.079403` FAIL). Condition (b) `3/3` (first-step `0.0 -> 0.2` accounts for `81.8%` `AND`, `85.3%` `XOR`, `79.4%` `MAJ`, all `>= 35%`). |
| **H4 (Human `H` inclusion collapse under `human_only`)** | **REFUTED** | Drop `>= 25 pp` in `1/3` rules (`MAJ`: `75.0% -> 50.0%`, `-25.0 pp`; `AND`: `50.0% -> 37.5%`, `-12.5 pp`; `XOR`: `100.0% -> 100.0%`, `0.0 pp`). `H < A` at `p=1.0` in `2/3` rules (`AND`: `37.5% < 43.8%`; `MAJ`: `50.0% < 62.5%`; `XOR`: `100.0% == 100.0%`). |
| **H5 (Rule resilience `MAJ > AND > XOR` + `XOR` collapse)** | **SUPPORTED** | Fractional retention under `human_only`: `MAJ = 33.33%` (`1/3`) `> AND = 8.38% > XOR = 0.00%`. `XOR` `Φ_4(p=1.0) = 0.000000` bits in all 3 modes. |
| **H6 (PyPhi 4.0 upstream defects)** | **SUPPORTED** | `7/7` distinct upstream defects reproduced with exact `file:line` references in `results/pyphi_audit.json`. |

## Main Sweep Results (`eps = 0.05`, Mean Clamped Whole-System `Φ_4` in Bits)

| Rule | Mode | `p=0.0` | `p=0.2` | `p=0.4` | `p=0.6` | `p=0.8` | `p=1.0` | `H` inc (`p=0 -> 1`) | `A` inc (`p=1`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AND` | `human_only` | 0.518736 | 0.110781 | 0.092607 | 0.075249 | 0.058814 | 0.043444 | 50.0% -> 37.5% | 43.8% |
| `AND` | `ai_only` | 0.518736 | 0.110781 | 0.092607 | 0.075249 | 0.058814 | 0.043444 | 50.0% -> 43.8% | 37.5% |
| `AND` | `symmetric_both` | 0.518736 | 0.094390 | 0.065269 | 0.000000 | 0.000000 | 0.000000 | 50.0% -> 37.5% | 31.3% |
| `XOR` | `human_only` | 3.016929 | 0.576903 | 0.411245 | 0.258629 | 0.120791 | 0.000000 | 100.0% -> 100.0% | 100.0% |
| `XOR` | `ai_only` | 3.016929 | 0.576903 | 0.411245 | 0.258629 | 0.120791 | 0.000000 | 100.0% -> 100.0% | 100.0% |
| `XOR` | `symmetric_both` | 3.016929 | 0.443382 | 0.229816 | 0.095184 | 0.022661 | 0.000000 | 100.0% -> 100.0% | 100.0% |
| `MAJ` | `human_only` | 0.476421 | 0.276100 | 0.237504 | 0.202169 | 0.170528 | 0.158807 | 75.0% -> 50.0% | 62.5% |
| `MAJ` | `ai_only` | 0.476421 | 0.276100 | 0.237504 | 0.202169 | 0.170528 | 0.158807 | 75.0% -> 62.5% | 50.0% |
| `MAJ` | `symmetric_both` | 0.476421 | 0.170245 | 0.118545 | 0.075011 | 0.076100 | 0.090896 | 75.0% -> 62.5% | 50.0% |

## Corner Noise Sweep Summary (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

- At `eps = 0.0` (deterministic), PyPhi's `validate.state_reachable()` raises **70 full-state** and **1,206 subset-state** `StateUnreachableError`s across the `eps = 0.0` corner configs, pulling `AND` `human_only` `p_drop = 1.0` down to `0.000000` bits even though `eps = 0.01` yields `0.058095` bits.
- Across all positive noise levels `eps in {0.01, 0.05, 0.15, 0.30}`, zero `StateUnreachableError`s occur, `MAJ` retains exact `1/3` under `human_only`, and `MAJ` `symmetric_both` preserves positive integration at `p_drop = 1.0` (`0.111193` at `eps = 0.01`, `0.090896` at `eps = 0.05`, `0.051699` at `eps = 0.15`, `0.017163` at `eps = 0.30`).
- At `eps = 0.50`, every rule, mode, and dropout level evaluates to exact `0.000000` bits (C1 PASS).

## PyPhi 4.0 Upstream Defect Audit (`7/7` Reproduced)

Full structured output is in `results/pyphi_audit.json`:
- **PYPHI-01 (`pyphi/new_big_phi/__init__.py:251-265`):** `1,402` negative raw `sia.phi` values (`min = -4.205675` bits).
- **PYPHI-02 (`pyphi/validate.py:121-132`, `pyphi/subsystem.py:110-111`):** `70` full-state + `1,206` subset-state `StateUnreachableError`s at `eps = 0.0`.
- **PYPHI-03 (`pyphi/exceptions.py:13-19`):** `1,276` live `StateUnreachableError` pickle/unpickle message doublings.
- **PYPHI-04 (`pyphi/__init__.py:1-150`):** `pyphi.__version__` is missing (`None`) despite dist-info `1.2.1.dev1470+gb78d0e342`.
- **PYPHI-05 (`pyphi/__init__.py:128`):** Import-time 868-char stdout welcome banner unless `PYPHI_WELCOME_OFF` is set.
- **PYPHI-06 (`pyphi/new_big_phi/__init__.py:290-294`):** `78/424` raw C2 relabeling asymmetries (`max = 2.129283` bits; `0/424` clamped).
- **PYPHI-07 (`site-packages/graphillion.py:1-8`):** Unused `graphillion` stub required because `graphillion` fails to build on Python 3.13 Linux.

## Reproduction

```bash
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.stochastic_link_dropout_n4.study --jobs 2
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.stochastic_link_dropout_n4.study --quick --jobs 2
```
