# Findings: Algorithmic Pretrial Risk Assessment, Judge, Defendant & Defense Counsel (`n = 4`)

**Study:** `org_frontier/studies/algorithmic_bail_pretrial_judicial_n4`  
**Date:** 2026-12-18  
**Runtime:** 193.8s full run (`--jobs 2`; 75 main cells = 13,200 exact IIT-4.0 `sia` calls; +36 noise-sweep cells = 6,336 calls; +3 decoupled-control cells = 528 calls; 20,064 `sia` calls in the grids, plus audit and relabeling probes)  
**Instrument:** PyPhi 4.0 pinned at `b78d0e342` (`PRECISION = 13`, stub `graphillion` module, operational noise `ε = 0.05` unless stated)

Hypotheses were pre-registered in `hypotheses.md` and pushed (commit `b88bfc1`) before any experiment ran.

---

## 1. Executive Summary

We computed exact IIT-4.0 integrated information for all 16 states and all 11 non-trivial subsets (`|S| ≥ 2`) of a 4-node pretrial system `(D`: Defendant, `C`: Defense Counsel, `J`: Judge, `R`: Pretrial Risk Score`)` over judicial deference `δ ∈ {0, 0.25, 0.5, 0.75, 1}` × adversarial contestation / score auditability `a ∈ {0, 0.25, 0.5, 0.75, 1}` × adjudication rules `AND`, `XOR`, `MAJ`, plus a noise sweep `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`.

- **Controls:** **3 / 3 PASS.** `C1` `{D, C}`-decoupled rubber stamp: `max Φ_4 = 0.0`, `D`/`C` inclusion `0.0%`, and `{J, R}` is the unique maximal complex on 16/16 states in all 3 rules. `C2` relabeling on untied positive states: max difference `2.78e-17` (caveat: only **1** untied positive whole-system state exists at the pre-registered point `(δ = 0.5, a = 0.5)`; across the 4 relabeling points × 3 rules there are 5 untied and 2 tied positive states, all invariant within `1.2e-16`). `C3` `ε = 0.50`: 0 positive-system states, max subset `Φ = 0.0` in all 9 cells.
- **Hypothesis tally:** **H4, H6 Supported; H1, H2, H3, H5 Refuted.**

### Core scientific takeaways

1. **Full judicial deference does not hand the core to `{J, R}`; it leaves the defendant–counsel dyad in charge (`H1` refuted).** At `(δ = 1, a = 0)`, `{D, C}` is the unique maximal complex on **16/16 states (100%)** in all 3 rules; `{J, R}` wins **0%**, and `D` and `C` inclusion are **100%**, while `J` and `R` inclusion are **0%**. The same holds for every `δ` whenever `a ≤ 0.25`: pooled over the 30 cells with `a ∈ {0, 0.25}`, `{D, C}` wins **480/480** positive states. Without contestation, defendant and counsel form a closed mutual loop (`D` follows `C`, `C` follows `D`) that is more integrated than the judge–score loop, even when the judge rubber-stamps the score. The `{J, R}` rubber-stamp core appears only when `D` and `C` are causally removed (control `C1`: `{J, R}` wins 16/16).
2. **There is no critical deference threshold (`H2` refuted).** At `a = 0`, `D` inclusion is **100%** at every `δ` from 0 to 1 in all 3 rules, so no `δ^*` exists on the grid. Deference alone never moves the maximal complex.
3. **Auditability does not "rescue" `D` and `C`, because they were never expelled; it breaks their dyad and pulls the judge in (`H3` refuted).** At `δ = 1`, raising `a` from 0 to 1 *lowers* `D` inclusion from 100% to **40.0%** (`AND`), **75.0%** (`XOR`), **57.1%** (`MAJ`), and `C` inclusion from 100% to **60.0%**, **50.0%**, **57.1%**. It does raise whole-system `{D, C, J, R}` wins from 0% to **25.0%** (`XOR`) and **14.3%** (`MAJ`), but **0%** under `AND`. At `a = 1` the winners are mixed cross-dyads and triads: `{D, J}` (100/225 pooled positive states), `{C, R}` (55/225), `{C, J, R}` (40/225), `{D, C, J, R}` (30/225).
4. **The judge–score core shows up only in a narrow band: full deference with partial contestation.** At `(δ = 1, a = 0.5)`, `{J, R}` is the unique maximal complex on **50.0%** (`AND`, 8/16), **43.75%** (`XOR`, 7/16) and **56.25%** (`MAJ`, 9/16) of positive states, with `{D, C}` still winning 6, 5 and 5 states and `{D, C}`/`{J, R}` ties on 1, 3 and 2 states. Pooled over the grid, `{J, R}` is the unique winner on only **31/1,185** positive states.
5. **Only disagreement adjudication (`XOR`) integrates all four parties substantially (`H4` supported).** At `(δ = 0.5, a = 0.5)`, mean clamped `Φ_4` is `XOR` **0.015621** vs `AND` `0.000000` and `MAJ` `0.000000`. Across the whole grid, mean clamped `Φ_4` is `XOR` **0.060884** > `MAJ` **0.016488** > `AND` **0.003045**, and unique `{D, C, J, R}` wins are **47** (`XOR`), **15** (`MAJ`), **3** (`AND`) of each rule's positive states (400, 390, 395). The peak whole-complex rate is `XOR` **31.25%** at `a = 0.75`, `δ ≤ 0.75`.
6. **The defendant–counsel lock is noise-robust (`H5` refuted as stated).** At `(δ = 1, a = 0)`, `{D, C}` wins 16/16 and `D`/`C` inclusion stays 100% for every `ε ∈ {0.01, 0.05, 0.15, 0.30}` in all 3 rules; everything collapses only at `ε = 0.50`.

---

## 2. Controls Verification

| Control | Criterion | Observed | Status |
|---|---|---|---|
| **C1** `{D, C}`-decoupled rubber stamp at `(1, 0)` | `Φ_4 ≤ 0` on all states; `D`, `C` inclusion `0%` | `max_whole = 0.00e+00`, `D`/`C` inclusion `0.0%`, `{J, R}` unique on 16/16 states (3/3 rules) | **PASS** |
| **C2** Relabeling `(D,C,J,R)→(J,R,D,C)` at `(0.5, 0.5)`, untied positive states | Positive `Φ_4` invariant within `1e-9` | max diff `2.78e-17` (1 untied positive state, `XOR`; `AND`/`MAJ` have no positive `Φ_4` states there) | **PASS** (small sample) |
| **C3** High-noise collapse `ε = 0.50` | 0 positive-system states | 0 positive states, max subset `Φ = 0.00e+00` over 9 cells | **PASS** |

---

## 3. Hypothesis Verdicts

| ID | Pre-Registered Claim | Key Quantitative Result | Verdict |
|---|---|---|---|
| **H1** | At `(1, 0)`, `{J, R}` uniquely maximal on `≥ 50%` of positive states and `D`, `C` inclusion `0%`, all rules | `{J, R}` unique **0%**; `{D, C}` unique **100%**; `D` = `C` inclusion **100%** (3/3 rules) | **Refuted (R)** |
| **H2** | At `a = 0`, `D` inclusion `≥ 50%` at `δ = 0`, lower at `δ = 1`, first drop below 50% strictly inside `(0, 1)` | `D` inclusion `1.00, 1.00, 1.00, 1.00, 1.00` across `δ` in all 3 rules; no `δ^*` | **Refuted (R)** |
| **H3** | At `δ = 1`, `a: 0 → 1` strictly raises `D` and `C` inclusion in all rules; whole-system unique rate rises in all rules and is `≥ 25%` in `≥ 2` rules | `D`: 100% → 40.0 / 75.0 / 57.1%; `C`: 100% → 60.0 / 50.0 / 57.1%; whole: 0% → 0% (`AND`), 25.0% (`XOR`), 14.3% (`MAJ`) | **Refuted (R)** |
| **H4** | At `(0.5, 0.5)`, mean clamped `Φ_4` `XOR` > `AND` and > `MAJ` | `0.015621` vs `0.000000` and `0.000000` | **Supported (S)** |
| **H5** | At `(1, 0)`, `D`, `C` inclusion `0%` and `{J, R}` unique `≥ 50%` for `ε ∈ {0.01, 0.05, 0.15, 0.30}` | `D` = `C` inclusion **100%**, `{J, R}` unique **0%**, `{D, C}` 16/16 at every such `ε`, all rules | **Refuted (R)** |
| **H6** | `≥ 2` distinct PyPhi 4.0 upstream issues logged with file/line refs | **6** logged | **Supported (S)** |

---

## 4. Phase-Space Tables (`δ` rows × `a` columns)

### Defendant `D` maximal-complex inclusion (positive states)
| rule | `δ` | `a=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | 0.0 | 1.000 | 1.000 | 0.812 | 0.500 | 0.400 |
| AND | 0.5 | 1.000 | 1.000 | 1.000 | 0.500 | 0.400 |
| AND | 1.0 | 1.000 | 1.000 | 0.500 | 0.375 | 0.400 |
| XOR | 0.0 | 1.000 | 1.000 | 0.625 | 0.812 | 0.750 |
| XOR | 0.5 | 1.000 | 1.000 | 0.938 | 0.812 | 0.750 |
| XOR | 1.0 | 1.000 | 1.000 | 0.562 | 0.875 | 0.750 |
| MAJ | 0.0 | 1.000 | 1.000 | 0.875 | 0.625 | 0.571 |
| MAJ | 0.5 | 1.000 | 1.000 | 0.938 | 0.750 | 0.571 |
| MAJ | 1.0 | 1.000 | 1.000 | 0.438 | 0.750 | 0.571 |

### Judge `J` maximal-complex inclusion (positive states)
| rule | `δ` | `a=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | 0.0 | 0.000 | 0.000 | 0.500 | 0.625 | 0.667 |
| AND | 0.5 | 0.000 | 0.000 | 0.188 | 0.750 | 0.667 |
| AND | 1.0 | 0.000 | 0.000 | 0.625 | 0.812 | 0.667 |
| XOR | 0.0 | 0.000 | 0.000 | 0.625 | 0.812 | 0.750 |
| XOR | 0.5 | 0.000 | 0.000 | 0.438 | 0.812 | 0.750 |
| XOR | 1.0 | 0.000 | 0.000 | 0.688 | 0.812 | 0.750 |
| MAJ | 0.0 | 0.000 | 0.000 | 0.500 | 0.688 | 0.857 |
| MAJ | 0.5 | 0.000 | 0.000 | 0.312 | 0.688 | 0.857 |
| MAJ | 1.0 | 0.000 | 0.000 | 0.688 | 0.688 | 0.857 |

### `{D, C}` unique-winner rate
| rule | `δ` | `a=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | 0.0 | 1.000 | 1.000 | 0.500 | 0.188 | 0.000 |
| AND | 0.5 | 1.000 | 1.000 | 0.812 | 0.000 | 0.000 |
| AND | 1.0 | 1.000 | 1.000 | 0.375 | 0.000 | 0.000 |
| XOR | 0.0 | 1.000 | 1.000 | 0.375 | 0.062 | 0.000 |
| XOR | 0.5 | 1.000 | 1.000 | 0.562 | 0.062 | 0.000 |
| XOR | 1.0 | 1.000 | 1.000 | 0.312 | 0.062 | 0.000 |
| MAJ | 0.0 | 1.000 | 1.000 | 0.500 | 0.188 | 0.000 |
| MAJ | 0.5 | 1.000 | 1.000 | 0.688 | 0.188 | 0.000 |
| MAJ | 1.0 | 1.000 | 1.000 | 0.312 | 0.188 | 0.000 |

### Whole `{D, C, J, R}` unique-winner rate
| rule | `δ` | `a=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | 0.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| AND | 0.5 | 0.000 | 0.000 | 0.000 | 0.062 | 0.000 |
| AND | 1.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| XOR | 0.0 | 0.000 | 0.000 | 0.000 | 0.312 | 0.250 |
| XOR | 0.5 | 0.000 | 0.000 | 0.062 | 0.312 | 0.250 |
| XOR | 1.0 | 0.000 | 0.000 | 0.062 | 0.250 | 0.250 |
| MAJ | 0.0 | 0.000 | 0.000 | 0.000 | 0.062 | 0.143 |
| MAJ | 0.5 | 0.000 | 0.000 | 0.000 | 0.062 | 0.143 |
| MAJ | 1.0 | 0.000 | 0.000 | 0.000 | 0.062 | 0.143 |

### Mean clamped `Φ_4` (bits)
| rule | `δ` | `a=0` | `0.25` | `0.5` | `0.75` | `1.0` |
|---|---|---:|---:|---:|---:|---:|
| AND | 0.0 | 0.0000 | 0.0000 | 0.0000 | 0.0139 | 0.0000 |
| AND | 1.0 | 0.0000 | 0.0057 | 0.0000 | 0.0129 | 0.0000 |
| XOR | 0.0 | 0.0000 | 0.0044 | 0.0108 | 0.1528 | 0.1521 |
| XOR | 1.0 | 0.0000 | 0.0121 | 0.0181 | 0.0790 | 0.1521 |
| MAJ | 0.0 | 0.0000 | 0.0000 | 0.0000 | 0.0402 | 0.0444 |
| MAJ | 1.0 | 0.0000 | 0.0009 | 0.0000 | 0.0337 | 0.0444 |

Full `δ` rows, `C`/`R` inclusion, winner counts and per-state values are in `results/grid_results.csv` and `results/summary.json`.

### Noise sweep at `(δ = 1, a = 0)`
| rule | `ε=0.01` | `0.05` | `0.15` | `0.30` | `0.50` |
|---|---|---|---|---|---|
| AND / XOR / MAJ | `{D, C}` 16/16 | `{D, C}` 16/16 | `{D, C}` 16/16 | `{D, C}` 16/16 | no positive states |

At `(1, 1)`, whole-system `{D, C, J, R}` wins under `XOR` fall from 25.0% (`ε = 0.01–0.15`) to 18.75% (`ε = 0.30`), and mean clamped `Φ_4` falls `0.1782 → 0.1521 → 0.0786 → 0.0256`; under `MAJ` whole wins fall from 14.3% to 7.1% at `ε = 0.15`.

---

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

1. **`PYPHI-BAIL-01` (Medium) — `Network(tpm, cm=None)` assumes full connectivity** (`pyphi/network.py:96-100`). On the `{D, C}`-decoupled control, omitting `cm` slows 16 whole-system `sia` calls by **18.26×** (`AND`), **8.63×** (`XOR`), **13.20×** (`MAJ`) relative to `ExplicitTPM(tpm).infer_cm()`; `Φ_4` values agree (max diff `0.0`).
2. **`PYPHI-BAIL-04` (Medium) — negative `sia.phi`, not relabeling-invariant** (`pyphi/new_big_phi/__init__.py:297-415`). **3,033 / 19,536** grid `sia` calls (**15.52%**) return negative `Φ`, worst **−1.463465** bits. Under relabeling, **45** negative whole-system comparisons changed, max difference **0.388229** bits.
3. **`PYPHI-BAIL-06` (Low) — `maximal_complex()` hides ties** (`pyphi/new_big_phi/__init__.py:578-582`). At `(δ = 1, a = 0.5)`, `{D, C}` and `{J, R}` tie at `0.185225` on 1 (`AND`), 3 (`XOR`) and 2 (`MAJ`) states; `maximal_complex()` silently returns `{J, R}` in 5 of these and the single node `J` in 1 (`MAJ` state `(0,1,1,1)`).
4. **`PYPHI-BAIL-08` (Medium) — `maximal_complex()` can return a single node** (`pyphi/new_big_phi/__init__.py:565-569, 578-582, 342-347`; `pyphi/conf.py:757-763`). Across all 75 main cells, **75 / 1,185** positive states (all `MAJ`) return the monad `J`, whose `Φ` exceeds every multi-node subset; e.g. `MAJ (0, 0.25)` state `(0,1,0,0)`: `J` at `0.489444` vs best multi-node `{D, C}` at `0.408084`. Monads with self-loops carry `Φ` by default (`SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI = True`). No multi-node disagreements otherwise (0).
5. **`PYPHI-BAIL-09` (Low) — dead branch in `sia()`** (`pyphi/new_big_phi/__init__.py:350-357`): `if partitions == "GENERAL":` is nested inside `if partitions is None:` and can never run.
6. **`PYPHI-BAIL-07` (Low) — `ExplicitTPM.conditionally_independent()` fails on a valid 2D state-by-node TPM** (`pyphi/tpm.py:329-340`): `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.

Checked and **not** logged: ghost-edge slowdown in `ExplicitTPM.infer_edge()` (`pyphi/tpm.py:470-473`) — at `a = 0`, `δ = 1e-6` does add the `R → J` edge, but mean runtime over 3 rules was only **1.10×** that at `δ = 0`, because `Φ_4 = 0` there; and `PRECISION = 6` vs `13` near `δ → 0` — max difference `0.0`, 0 sign flips. Positive-`Φ` relabeling breaks from cause-state tie-breaking: **0** observed.

---

## 6. Reproduction

```bash
python -m org_frontier.studies.algorithmic_bail_pretrial_judicial_n4.study --jobs 2
python ci/reproduce.py algorithmic-bail-pretrial-judicial-n4-quick
```

All raw data live in `results/grid_results.csv`, `results/noise_sweep.csv`, `results/summary.json`, and `results/pyphi_audit.json`.
