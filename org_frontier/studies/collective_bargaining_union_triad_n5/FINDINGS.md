# Findings: Worker Collective Bargaining & Algorithmic Management (n = 5)

**Study:** `org_frontier/studies/collective_bargaining_union_triad_n5/`  
**Pre-registered hypotheses:** [`hypotheses.md`](hypotheses.md) (committed prior to running any experiments)  
**Engine:** Exact IIT 4.0 (`pyphi.new_big_phi.sia`, PyPhi `1.2.1.dev1470+gb78d0e342`, stub `graphillion` disclosed)  
**Scale:** `72` unique `n = 5` configurations, `59,904` exact subset outcomes (`40,704` unique `sia()` calls exploiting verified exact `W1 <-> W2` symmetry on 60 configs + 12 full unreduced `32 x 26` symmetry-audit configs), completed in `537.25 s` (`--jobs 2`).

---

## 1. Executive Summary

- **Controls:** All **4 / 4** controls passed (`C1` boundary reduction `0.0`, `C2` atomized union exclusion `0 / 96`, `C3` exact `W1 <-> W2` symmetry `0` positive-`Phi` breaks across `9,984` unreduced audit calls, `C4` noise monotonicity `8 / 9` strict drops).
- **Hypothesis verdicts:** **3 supported (`H1, H4, H6`)**, **3 refuted informatively (`H2, H3, H5`)**.
- **Core scientific finding — the Institutional Exclusion Ladder:**
  1. **Solidarity without a bargaining table isolates workers (`H1` supported):** In `Worker_Solidarity_Only`, `WHOLE_5` wins exclusion on only **1.04%** of positive states; worker-union coalitions win **10.84%**, while the platform-customer dyad `{P, C}` captures **55.20%** of positive states (up from **20.83%** in `Atomized`, and reaching **90.63%** under `XOR`). Worker inclusion drops from **79.17%** (`Atomized`) to **44.80%**.
  2. **Formal bargaining `U <-> P` restores union/worker voice and halves `{P, C}` capture, but still fails to integrate `WHOLE_5` (`H2` refuted):** `Formal_Bargaining` lifts pooled `mean_whole_phi_pos` by **+20.30%** (`0.044093 -> 0.053045` bits, short of the `+25%` bar), raises `U` inclusion **+22.98 pp** (`14.14% -> 37.13%`), and cuts `{P, C}` capture nearly in half (`55.20% -> 29.93%`), yet `WHOLE_5` wins only **1.39%** of positive states (**+0.35 pp**, short of `+5.0 pp`).
  3. **Customer solidarity / boycott `U <-> C` is the only mechanism that unlocks `WHOLE_5` exclusion (`H3` refuted on pooled `Phi` and `C`-inclusion bars):** `Tripartite_With_Boycott` multiplies `WHOLE_5` exclusion wins **9.49x** over `Formal_Bargaining` (**13.18%** vs **1.39%**, reaching **100.00%** on `XOR` at `s = 1.00`), slashes `{P, C}` capture to **15.92%**, and raises worker inclusion to **62.65%** and union inclusion to **41.65%**. It missed `H3` because 4-input parity dilution suppressed `XOR` `mean_whole_phi_pos` (`0.02189` vs `0.08261` in `Formal_Bargaining`) even while boosting `AND` **2.27x** (`0.02882 -> 0.06555`) and `MAJ` **1.42x** (`0.04771 -> 0.06752`), and because dissolving the `{P, C}` dyad left net customer `C` inclusion essentially flat (`42.71%` vs `43.95%`, `-1.25 pp`).
  4. **Solidarity dose-response (`H4` supported) & algorithmic retaliation (`H6` supported):** `5 / 6` solidarity curves in `Formal_Bargaining` and `Tripartite_With_Boycott` increase monotonically from `s = 0.25` to `s = 1.00` (mean gain `+0.111682` bits). Retaliation (`r = 0.0 -> 1.0` at `s = 0.75`) cuts pooled `mean_whole_phi_pos` by **30.36%** (`0.067170 -> 0.046780` bits), expels workers by **-12.86 pp** (`52.02% -> 39.15%`), and doubles `{P, C}` capture under `Formal_Bargaining` (`18.19% -> 38.06%`).

---

## 2. Control Checks (C1–C4)

| Control | Criterion | Observed Result | Verdict |
|---|---|---|---|
| **C1** Boundary reduction | `max_abs_diff == 0.0` at `s = 0` (vs `Atomized`) and `r = 0` (vs base) | `max_s0_diff = 0.0`, `max_r0_diff = 0.0` | **PASS** |
| **C2** Atomized union exclusion | `0 / 96` positive `WHOLE_5` states and `0.0%` `U` inclusion in `Atomized` | `0 / 96` positive `WHOLE_5`, `max_U_inclusion = 0.0000` | **PASS** |
| **C3** `W1 <-> W2` symmetry | `max_tpm_sym_err == 0.0` and `0` positive-`Phi` breaks across 12 unreduced configs | `max_tpm_sym_err = 0.0`, `0` positive-`Phi` breaks (`696` negative-`Phi` breaks logged) | **PASS** |
| **C4** Noise monotonicity | `mean_whole_phi_pos` strictly drops (`eps = 0.05 -> 0.15`) in `>= 8 / 9` pairs | **8 / 9** strict drops (only non-drop: `Worker_Solidarity_Only MAJ`, `0.0 -> 2.31e-18`) | **PASS** |

---

## 3. Hypothesis Verdicts (H1–H6)

| Hypothesis | Pre-Registered Bar | Observed Result | Verdict |
|---|---|---|---|
| **H1** Solidarity-only splits | `WHOLE_5` win `< 10%` AND worker-union coalition win `> WHOLE_5` | `WHOLE_5 = 1.04%`, worker-union `= 10.84%` (`{P, C} = 55.20%`) | **SUPPORTED** |
| **H2** Formal bargaining restores | `+25%` `mean_whole_phi_pos` AND `+5.0 pp` `WHOLE_5` win vs Solidarity-Only | `+20.30%` (`0.044093 -> 0.053045`), `WHOLE_5` win `+0.35 pp` (`1.04% -> 1.39%`) | **REFUTED** |
| **H3** Boycott maximizes `WHOLE_5` & `C` | Highest `mean_whole_phi_pos` & `WHOLE_5` win AND `+10 pp` `C` inclusion vs Formal | Highest `WHOLE_5` win (**13.18%** vs 1.39%), but `Phi = 0.051652` < Formal `0.053045` and `C` inc `-1.25 pp` | **REFUTED** |
| **H4** Solidarity dose-response | Monotone `s = 0.25 -> 1.0` in `>= 5 / 6` curves AND mean gain `>= +0.02` bits | **5 / 6** monotone curves, mean gain `+0.111682` bits | **SUPPORTED** |
| **H5** Rule hierarchy (`XOR`) | `XOR > 2.0x max(AND, MAJ)` pooled across union-active regimes | `XOR = 0.069768` > `AND = 0.040613` > `MAJ = 0.038408` (**1.718x**, below `2.0x`) | **REFUTED** |
| **H6** Retaliation destroys & expels | `>= 30%` `mean_whole_phi_pos` drop AND `>= 10 pp` worker inclusion drop (`r = 0 -> 1`) | **-30.36%** `Phi` drop (`0.067170 -> 0.046780`), **-12.86 pp** worker inclusion (`52.02% -> 39.15%`) | **SUPPORTED** |

---

## 4. Regime & Retaliation Tables

### Pooled Main Factorial by Institutional Regime (`s in {0.25, 0.50, 0.75, 1.0}`; `s = 0` for `Atomized`)

| Regime | `mean_whole_phi_pos` | `WHOLE_5` Win | `{W1,W2,U}`/Dyad Win | `{P,C}` Dyad Win | `U` Incl. | `C` Incl. | Any-Worker Incl. |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Atomized` | `0.000000` | `0.00%` | `0.00%` | `20.83%` | `0.00%` | `58.33%` | `79.17%` |
| `Worker_Solidarity_Only` | `0.044093` | `1.04%` | `10.84%` | `55.20%` | `14.14%` | `62.50%` | `44.80%` |
| `Formal_Bargaining` | `0.053045` | `1.39%` | `16.08%` | `29.93%` | `37.13%` | `43.95%` | `54.05%` |
| `Tripartite_With_Boycott` | `0.051652` | `13.18%` | `5.06%` | `15.92%` | `41.65%` | `42.71%` | `62.65%` |

### Retaliation Sweep (`s = 0.75`, pooled across `AND, MAJ, XOR`)

| Base Regime | `r = 0.00` `Phi` | `r = 0.50` `Phi` | `r = 1.00` `Phi` | `Phi` Drop (`0 -> 1`) | `{P,C}` Win (`0 -> 1`) | Any-Worker Incl. (`0 -> 1`) |
|---|---:|---:|---:|---:|---:|---:|
| `Worker_Solidarity_Only` | `0.076048` | `0.057661` | `0.056426` | `-25.80%` | `61.11% -> 69.05%` | `38.89% -> 30.95%` |
| `Formal_Bargaining` | `0.058291` | `0.041463` | `0.037134` | `-36.30%` | `18.19% -> 38.06%` | `65.14% -> 47.36%` |

---

## 5. Mandatory PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Every PyPhi 4.0 issue observed during the `n = 5` runs was logged with exact file/line references:

| ID | Severity | PyPhi Ref | Empirical Finding |
|---|---|---|---|
| **`PYPHI-CB5-01`** | MEDIUM | `pyphi/new_big_phi/__init__.py:297-413` | Exact `W1 <-> W2` symmetry (`max_tpm_sym_err = 0.0`): **0** breaks on `Phi_4 > 0` across 12 unreduced audit configs (`9,984` calls), but **696** breaks on `Phi_4 <= 0` (max diff **`1.663327` bits**, e.g. `Atomized AND` `W1W2P` at `(1,0,0,0,0)` `0.0` vs `(0,1,0,0,0)` `-0.462671`) caused by `SHORTCIRCUIT_SIA` exiting on partition-order-dependent negative cuts. |
| **`PYPHI-CB5-02`** | MEDIUM | `pyphi/new_big_phi/__init__.py:297-413` | Negative `sia.phi < -1e-12` occurred in **8,552 / 40,704 (21.01%)** actual `sia()` calls (worst: **`-1.951082` bits** on `Tripartite_With_Boycott AND s=1.00` `WHOLE_5` at `(0,1,1,1,1)`). |
| **`PYPHI-CB5-03`** | HIGH | `pyphi/new_big_phi/__init__.py:578-583` | Exact maximal-complex ties occurred on **238 / 1,663 (14.31%)** positive states; `maximal_complex()` silently dropped ties on **8 / 8 (100%)** probed tied states. |
| **`PYPHI-CB5-04`** | INFO | `pyphi/tpm.py:470-489` | `ExplicitTPM(tpm).infer_cm()` produced **0** spurious edges across all 72 configs (exact dyadic/decimal mixing weights in `{0.05, 0.25, 0.50, 0.75, 0.95}` avoided IEEE-754 drift here). |
| **`PYPHI-CB5-05`** | MEDIUM | `pyphi/network.py:93-105` | Default `cm=None` (25 all-ones edges vs 7 minimal edges on `Atomized XOR n=5`) caused a **41.27x** slowdown (`263.93 ms` vs `6.40 ms` across 4 states). |
| **`PYPHI-CB5-06`** | MEDIUM | `pyphi/new_big_phi/__init__.py:297-413` | Exact `0 <-> 1` bit-flip self-duality on `Formal_Bargaining MAJ s=0.75` (`tpm_duality_err = 1.11e-16`) had **0** breaks on `Phi_4 > 0` but broke **5 / 16** pairs on `Phi_4 <= 0` (max diff **`0.245512` bits**). |
| **`PYPHI-CB5-07`** | MEDIUM | `pyphi/exceptions.py:13-19` | `StateUnreachableError` still corrupts its error message upon `pickle.loads(pickle.dumps(exc))` (doubling `"The state ... cannot be reached..."` wrapper). |
| **`PYPHI-CB5-08`** | INFO | `pyphi/new_big_phi/__init__.py` | `n = 5` subset-size runtime scaling (mean ms per `sia()`): `|S|=2: 2.37 ms`, `|S|=3: 6.48 ms`, `|S|=4: 31.49 ms`, `|S|=5: 330.27 ms` (**139x** jump from dyads to 5-node wholes). |

---

## 6. Reproducibility

```bash
# Quick CI verification (<30s with --jobs 2)
python -m org_frontier.studies.collective_bargaining_union_triad_n5.study --quick --jobs 2

# Full 72-configuration study (~9 min with --jobs 2)
python -m org_frontier.studies.collective_bargaining_union_triad_n5.study --jobs 2
```

All exact numbers are recorded in `results/summary.json`, `results/pyphi_audit.json`, and `results/configs_summary.csv`.
