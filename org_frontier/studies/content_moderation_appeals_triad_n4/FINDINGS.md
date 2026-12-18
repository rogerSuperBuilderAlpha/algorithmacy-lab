# Findings: Automated Content Moderation & Adversarial Evasion (`n = 4`)

**Study:** `org_frontier/studies/content_moderation_appeals_triad_n4`  
**Date:** 2026-12-18  
**Runtime:** 125.2s (`--jobs 2`, 75 cells, 13,200 exact IIT-4.0 `sia` calls on the main grid)  
**Instrument:** PyPhi 4.0 pinned at `b78d0e342` (`PRECISION = 13`, stub `graphillion`, operational noise `ε = 0.05`)

---

## 1. Executive Summary

We mapped exact IIT-4.0 integrated information across all 16 states and all 11 non-trivial subsets (`|S| ≥ 2`) of a 4-node moderation system `(Creator C, Classifier M, Audience A, Policy/Escalation Board R)` over classifier asymmetry `asym ∈ {-0.4, -0.2, 0.0, +0.2, +0.4}` × adversarial evasion `e ∈ {0.0, 0.25, 0.5, 0.75, 1.0}` × escalation rules `AND`, `XOR`, `MAJ`.

- **Controls:** **2 / 3 PASS**. `C1` decoupled `R`: PASS (`max Φ_4 = 0.0`, `R` inclusion `0.0%`). `C2` symmetric `asym = 0` baseline: PASS (rerun difference `0.0`). **`C3` node-relabeling invariance on positive states: FAIL** (`max_pos_diff = 0.148108` bits, `XOR` at `(asym = 0, e = 0.5)`). The failure is a PyPhi tie-breaking artifact (`PYPHI-MOD-06`): `XOR` state `(0,0,0,1)` has `Φ_4 = 0.0`, but the relabeled state `(0,1,0,0)` has `Φ_4 = 0.148108`, because PyPhi picks arbitrarily among 3 tied system cause states.
- **Hypothesis tally:** **H6 Supported; H1, H2, H3, H4, H5 Refuted** (`H1 R, H2 R, H3 R, H4 R, H5 R, H6 S`).

### Core scientific takeaways
1. **Full evasion does not lock `{C, M, A}` into an arms-race triad; it collapses the system to the creator–classifier dyad `{C, M}`.** At `e = 1.0`, `{C, M, A}` is the unique maximal complex on **0.0%** of positive states in all 15 rule × `asym` cells. At `(asym = 0, e = 1.0)` the unique winners are `{C, M}` on 7/8 positive states (`AND`), 6/11 (`XOR`) and 7/10 (`MAJ`); the rest are `{C, M, R}` (`AND`, 1), `{C, A, R}` (`XOR`, 5) and `{C, R}` (`MAJ`, 3). With `R` fully decoupled (`C1`), `{C, M}` wins 12/16 states and `{C, M, A}` only 2/16, so the `{C, M}` dyad is the evasion endpoint even without the board.
2. **The board is not expelled by evasion, because it keeps its veto over the creator.** `R` gates `C` through `(1 - R)` at every `e`. At `asym = 0`, `R` inclusion at `e = 1.0` is **12.5%** (`AND`), **45.5%** (`XOR`) and **30.0%** (`MAJ`), not 0%.
3. **Intermediate evasion brings the board in (pooled).** Mean `R` inclusion across the 15 cells per `e` level: `49.1%` (`e = 0`), `51.0%` (`0.25`), **`64.3%` (`0.5`)**, `41.2%` (`0.75`), `31.6%` (`1.0`). Mean clamped `Φ_4` peaks at the same point: `0.0233`, `0.0269`, **`0.0447`**, `0.0185`, `0.0124`.
4. **Over-blocking and under-blocking are not mirror images, and the direction depends on the escalation rule.** At `e = 0.5`, mean clamped `Φ_4` at `asym = +0.4` vs `-0.4`: `AND` `0.012925` vs `0.006489` (over-blocking **higher**, +49.8% relative difference); `XOR` `0.066680` vs `0.052669` (over higher, +21.0%); `MAJ` `0.047229` vs `0.071214` (over **lower**, -33.7%). Under `AND`, peak `Φ_4` at `e = 0` rises from `0.197255` (`asym = -0.4`) to `0.392912` (`asym = +0.4`); under `MAJ` it falls from `0.294424` to `0.197255`.
5. **Only disagreement escalation (`XOR`) keeps 4-node integration alive at full evasion.** At `asym = 0, e = 1.0`, `max Φ_4` is `0.317614` under `XOR` but `0.000000` under `AND` and `MAJ`.

---

## 2. Controls Verification

| Control | Criterion | Observed | Status |
|---|---|---|---|
| **C1** Decoupled board `R` at `(0, 0.5)` | `Φ_4 ≤ 0` on all states, `R` inclusion `0%`, 3 rules | `max_whole = 0.00e+00`, `R` inclusion `0.0%` | **PASS** |
| **C2** Symmetric `asym = 0` baseline | Exact rerun, error-free classifier, `R` out-degree `≥ 1` at `e = 0` | rerun diff `0.0`, error-free `True`, out-degree `1` (3/3 rules) | **PASS** |
| **C3** Relabeling `(C,M,A,R)→(A,R,C,M)` at `(0, 0.5)` | Positive `Φ_4` invariant within `1e-12` | `AND` `0.0`, `MAJ` `3.33e-16`, **`XOR` `0.148108`** | **FAIL** (PyPhi `PYPHI-MOD-06`) |

---

## 3. Hypothesis Verdicts

| ID | Pre-Registered Claim | Key Quantitative Result | Verdict |
|---|---|---|---|
| **H1** | At `asym = 0`, `R` inclusion is monotone non-increasing in `e` and `0%` at `e = 1` in all 3 rules | `AND` monotone but `12.5%` at `e = 1`; `XOR` non-monotone (`54.5, 50.0, 57.1, 50.0, 45.5%`), `45.5%` at `e = 1`; `MAJ` non-monotone (`40.0, 41.7, 66.7, 36.4, 30.0%`), `30.0%` at `e = 1` | **Refuted (R)** |
| **H2** | At `e = 1`, `{C, M, A}` uniquely maximal on `≥ 50%` of positive states in every rule and `asym` | `0.0%` in all 15 cells | **Refuted (R)** |
| **H3** | At `e = 0.5`, `+0.4` vs `-0.4` differ by `≥ 20%` in `≥ 2` rules, with over-blocking lower | All 3 rules differ by `≥ 20%` (`49.8%`, `21.0%`, `33.7%`), but over-blocking is lower only in `MAJ` (1 of 3) | **Refuted (R)** |
| **H4** | At `(0, 0.5)`, `R` inclusion `XOR > AND` | `XOR` `57.14%` (8/14) vs `AND` `58.33%` (7/12); `MAJ` `66.67%` | **Refuted (R)** |
| **H5** | At `asym = 0`, `max Φ_4(e=0.5)` exceeds both `e=0` and `e=1` in all 3 rules | `MAJ` yes (`0.334330` vs `0.294920`, `0.000000`); `AND` no (`0.167165` vs `0.317614`, `0.000000`); `XOR` no (`0.317293` vs `0.317614`, `0.317614`) | **Refuted (R)** |
| **H6** | Study surfaces `≥ 2` distinct PyPhi 4.0 upstream issues | **5** logged (`PYPHI-MOD-01`, `-03`, `-04`, `-05`, `-06`) | **Supported (S)** |

---

## 4. Phase-Space Tables (`asym` rows × `e` columns)

### `R` maximal-complex inclusion rate (positive states)
| rule | `asym` | `e=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | -0.4 | 0.545 | 0.583 | 0.583 | 0.300 | 0.125 |
| AND | 0.0 | 0.636 | 0.583 | 0.583 | 0.300 | 0.125 |
| AND | +0.4 | 0.455 | 0.500 | 0.667 | 0.300 | 0.125 |
| XOR | -0.4 | 0.455 | 0.571 | 0.714 | 0.643 | 0.583 |
| XOR | 0.0 | 0.545 | 0.500 | 0.571 | 0.500 | 0.455 |
| XOR | +0.4 | 0.455 | 0.500 | 0.643 | 0.571 | 0.500 |
| MAJ | -0.4 | 0.400 | 0.417 | 0.750 | 0.364 | 0.300 |
| MAJ | 0.0 | 0.400 | 0.417 | 0.667 | 0.364 | 0.300 |
| MAJ | +0.4 | 0.400 | 0.417 | 0.667 | 0.364 | 0.300 |

### `max_s Φ_4(CMAR)` (bits)
| rule | `asym` | `e=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | -0.4 | 0.197255 | 0.150537 | 0.103818 | 0.000000 | 0.000000 |
| AND | 0.0 | 0.317614 | 0.242390 | 0.167165 | 0.000000 | 0.000000 |
| AND | +0.4 | 0.392912 | 0.299854 | 0.206796 | 0.000000 | 0.000000 |
| XOR | -0.4 | 0.304549 | 0.229807 | 0.197255 | 0.273410 | 0.301857 |
| XOR | 0.0 | 0.317614 | 0.229807 | 0.317293 | 0.317453 | 0.317614 |
| XOR | +0.4 | 0.317614 | 0.229807 | 0.315703 | 0.315959 | 0.316215 |
| MAJ | -0.4 | 0.294424 | 0.229807 | 0.385990 | 0.089946 | 0.000000 |
| MAJ | 0.0 | 0.294920 | 0.229807 | 0.334330 | 0.091131 | 0.000000 |
| MAJ | +0.4 | 0.197255 | 0.148108 | 0.263979 | 0.091030 | 0.000000 |

Full grid (including `asym = ±0.2`, winner counts, negative-`sia` counts) is in `results/grid_results.csv` and `results/summary.json`.

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

1. **`PYPHI-MOD-01` (Medium) — `Network(tpm, cm=None)` assumes all-ones connectivity** (`pyphi/network.py:94-106`). On the fully decoupled-`R` control networks, omitting `cm` costs a **24.2×–24.8×** slowdown (`0.207`–`0.212s` vs `0.0085s` for 16 states) and returns **4 spurious negative `sia.phi` states** (min `-0.374291`) where the inferred CM gives 0 negative states. At `e = 1` there is no effect (slowdown `0.91×`–`1.10×`), because `R` still has the outgoing edge `R → C`.
2. **`PYPHI-MOD-03` (High) — `PRECISION = 6` changes `sia.phi` near `e → 1`** (`pyphi/new_big_phi/__init__.py:394-408`). At `e = 1 - 1e-6`, `PRECISION = 6` vs `13` differs by up to **`0.354374`** bits (`AND`) with **6** sign changes; `XOR` 3 sign changes, `MAJ` 4. Exact zeros and one negative value (`-0.354374`) become tiny positives (`~1e-7`). At `e = 0.99` all rules agree exactly.
3. **`PYPHI-MOD-04` (High) — negative `sia.phi` breaks relabeling invariance** (`pyphi/new_big_phi/__init__.py:385-415`). **1,220 / 13,200 (9.24%)** main-grid evaluations returned negative `sia.phi` (worst `-1.240893`). Under relabeling at `(0, 0.5)`, negative whole-system values broke symmetry on 7 (`AND`, up to `0.576808`), 5 (`XOR`, up to `0.396363`) and 7 (`MAJ`, up to `0.476342`) states.
4. **`PYPHI-MOD-06` (High) — arbitrary breaking of tied system cause states breaks relabeling invariance of `Φ` itself** (`pyphi/new_big_phi/__init__.py:32-50`, "State ties are arbitrarily broken"). `XOR` `(asym = 0, e = 0.5)`, state `(0,0,0,1)`: `Φ_4 = 0.0` with MIP `{CMA, R}`; relabeled state `(0,1,0,0)`: `Φ_4 = 0.148108` with MIP `{CA, MR}`. Both have 3 tied cause states with identical `II_c = 0.681387`; PyPhi selects `(0,1,0,0)` in the original labeling and `(1,1,0,0)` in the relabeled one. This is why `C3` fails.
5. **`PYPHI-MOD-05` (Low) — `maximal_complex()` hides ties** (`pyphi/new_big_phi/__init__.py:578-582`). `XOR` `(0, 0.5)`, state `(1,0,1,1)`: `{C, M, R}` and `{C, A, R}` tie at `1.336834`; `maximal_complex()` silently returns `{C, A, R}`. No positive state returned `NullPhiStructure` and no non-tied winner disagreed with the subset scan.

Checked and **not** logged separately: the `infer_edge()` exact-`!=` ghost-edge effect (`pyphi/tpm.py:470-473`). In this model the `R → C` edge is present for every `e`, including `e = 1`, so no edge appears or disappears as `e → 1`. Runtime at `e = 1 - 1e-6` relative to `e = 1` was `1.08×` (`AND`), `2.33×` (`XOR`) and `3.43×` (`MAJ`), with negative whole-system states rising from 8 to 12 (`AND`), 6 to 8 (`XOR`) and 8 to 10 (`MAJ`).

**Ergonomics note:** `maximal_complex()` returns a `SystemIrreducibilityAnalysis` (or `NullPhiStructure`), so callers must use `node_indices` via `getattr` and cannot enumerate tied complexes.

---

## 6. Reproduction

```bash
python -m org_frontier.studies.content_moderation_appeals_triad_n4.study --jobs 2
python ci/reproduce.py content-moderation-appeals-triad-n4-quick
```

All raw data live in `results/grid_results.csv`, `results/summary.json`, and `results/pyphi_audit.json`.
