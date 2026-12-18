# Findings: Algorithmic Electric Grid Demand-Response & Automated Load-Shedding Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_electric_grid_demand_response_n4/`  
**Branch:** `study/dec18-grid-demand-n4`  
**Date:** 2026-12-18  
**Pre-registration commit (`hypotheses.md`):** `2b3e93370ea1bca4cb856b5513b1c1f6e2b23448`  
**Results files:** `results/summary.json`, `results/cells.json`, `results/pyphi_audit.json`

---

## 1. Executive Summary

We tested how automated load-shedding ($a$) and prosumer/operator manual override ($o$) reshape the causal coordination boundary of a four-actor electric grid: Household Prosumer (`H`), Utility Grid Operator (`G`), Automated Load-Shedding AI (`A`), and Regional ISO/Regulator (`R`). Across **135 unique 4-node networks** (**22,244** exact sweep `pyphi.new_big_phi.sia()` calls, plus 176 decoupled-null calls and 4,224 relabeling-invariance calls; full runtime **74.34 s** on `--jobs 2`):

- **5 of 6 pre-registered hypotheses were supported (`H1, H3, H4, H5, H6`) and 1 was refuted (`H2`).**
- **Automation expulsion is sharp and rule-independent (`H1` supported):** At $(a = 1.0, o = 0.0, \varepsilon = 0.05)$, the automated `{A, R}` dyad uniquely wins **16/16 (100.00%)** of states across `AND`, `XOR`, and `MAJ` (mean max $\Phi = 1.671429$ bits), expelling both `H` (0.00%) and `G` (0.00%) and collapsing 4-node $\Phi_4$ to `0.000000` bits. Along $o = 0.0$, expulsion snaps completely by $a = 0.50$.
- **Manual override fails to keep humans in the loop under `AND` consensus (`H2` refuted):** Restoring full manual override at $(a = 1.0, o = 1.0, \varepsilon = 0.05)$ recovers `H` and `G` above 50% under `XOR` (100.00% / 100.00%) and `MAJ` (60.00% / 60.00%), **but fails under `AND`**, where strict inclusion reaches only **`H = 44.44%`** and **`G = 33.33%`** across the 9 positive-$\Phi$ states (with 3 tied states and unique wins split across `AR: 2, HA: 2, GR: 1, HG: 1`).
- **Only `XOR` builds an irreducible 4-actor grid complex (`H3` supported):** At $(a = 1.0, o = 1.0, \varepsilon = 0.05)$, `XOR` achieves **100.00% (8/8)** unique 4-node `{H, G, A, R}` wins (mean $\Phi_4 = 0.416703$ bits), whereas `AND` (**0.00%**, 0/9, $\Phi_4 = 0.094279$ bits) and `MAJ` (**0.00%**, 0/10, $\Phi_4 = 0.047140$ bits) fracture entirely into dyads and triads.
- **Main-grid rule ordering and noise decay hold cleanly (`H4`, `H5` supported):** Across the 25 main-grid cells at $\varepsilon = 0.05$, mean clamped $\Phi_4$ orders **`XOR (0.044015) > AND (0.023112) > MAJ (0.014517)`** bits, and all **12/12** anchor noise curves decay monotonically to `0.000000` bits at $\varepsilon = 0.50$.
- **PyPhi 4.0 upstream audit (`H6` supported):** All **10/10** targeted PyPhi 4.0 upstream defects reproduced with exact `file:line` references, including 2,416 negative raw `sia.phi` calls (down to `-2.367170` bits), 71 raw C2 relabeling asymmetries up to `0.818595` bits, 75/75 `infer_cm()` round-trip mutations (480 false edges), `15.47x` `cm=None` slowdown, `17.76x` `1e-9` ghost-edge slowdown, and live `NullPhiStructure` missing `.node_indices` crashes during `maximal_complex()`.

---

## 2. Instrument, Controls, and Environment Disclosure

- **Python & PyPhi:** `/workspace/obgs-venv/bin/python` running pinned `pyphi-1.2.1.dev1470+gb78d0e342`.
- **PyPhi on-disk immutability:** Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files matched identically before and after the run:  
  `452919a51cbba61310537ca451e77fc6ad8561589ba8340f784747f75d70bc20` (**0/77** files modified).
- **Unused `graphillion` stub disclosure:** The environment includes a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` whose `setset` class raises `RuntimeError`. `graphillion` is only used by PyPhi's relations/combinatorics paths and is never invoked by whole-system `pyphi.new_big_phi.sia()`.

### Control Results (3/3 Passed)

| Control | Scope | Result | Verdict |
|---|---|---|---|
| **C1 (Decoupled null)** | $P(X_i'=1)=0.5$, $CM=0$, 16 states $\times$ 11 subsystems (176 calls) | `max_clamped_phi = 0.000000`, `max_abs_raw_phi = 0.000000` | **PASS** |
| **C2 (Node relabeling)** | $(H,G,A,R) \to (R,A,G,H)$ on 12 anchor cells (2,112 subsystem pairs) | `max_tpm_iso_err = 0.0`, `clamped_asym = 0` (`max |ΔΦ_clamped| = 0.000000`); `raw_asym = 71` (`max |ΔΦ_raw| = 0.818595` bits, logged as `PYPHI-GRID-02`) | **PASS (clamped invariant)** |
| **C3 (Noise collapse)** | 12 anchor cells at $\varepsilon = 0.50$ | `max_mean_max_phi = 0.000000`, `max_cm_edges = 0` | **PASS** |

---

## 3. Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Empirical Evidence |
|---|---|---|
| **H1 (Automation expulsion)** | **SUPPORTED** | At $(1.0, 0.0, 0.05)$, `{A, R}` uniquely wins **16/16 (100.00%)** in `AND`, `XOR`, and `MAJ`; `H = 0.00%`, `G = 0.00%`, mean $\Phi_4 = 0.000000$ bits, mean max $\Phi = 1.671429$ bits. |
| **H2 (Manual override restores H & G > 50%)** | **REFUTED** | At $(1.0, 1.0, 0.05)$, `XOR` (`H=100.00%`, `G=100.00%`) and `MAJ` (`H=60.00%`, `G=60.00%`) pass, but **`AND` fails** (`H=44.44%`, `G=33.33%`, 9 positive states, 3 ties). |
| **H3 (Rule separation of 4-node complex)** | **SUPPORTED** | At $(1.0, 1.0, 0.05)$, unique `{H, G, A, R}` win rate over positive-$\Phi$ states is **100.00% (8/8)** for `XOR` ($\Phi_4 = 0.416703$) vs **0.00% (0/9)** for `AND` ($\Phi_4 = 0.094279$) and **0.00% (0/10)** for `MAJ` ($\Phi_4 = 0.047140$). |
| **H4 (Rule ordering & $o=0$ monotonicity)** | **SUPPORTED** | Main-grid mean clamped $\Phi_4$: **`XOR 0.044015 > AND 0.023112 > MAJ 0.014517`** bits. Along $o=0.0$, `H` inclusion steps monotonically `[100%, 100%, 0%, 0%, 0%]` across $a \in \{0, 0.25, 0.50, 0.75, 1.0\}$ in all 3 rules. |
| **H5 (Noise monotonicity)** | **SUPPORTED** | **12/12** anchor curves decay monotonically across $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ to `0.000000` bits at $\varepsilon = 0.50$. |
| **H6 (PyPhi 4.0 upstream audit)** | **SUPPORTED** | **10/10** pre-registered PyPhi 4.0 defects reproduced with exact `file:line` references (bar: $\ge 6$). |

---

## 4. Anchor Corner Results ($\varepsilon = 0.05$ and Deterministic $\varepsilon = 0.0$)

### Noisy Anchors ($\varepsilon = 0.05$, all 16 states reachable)

| Corner $(a, o)$ | Rule | Pos States (Ties) | Mean $\Phi_4$ (bits) | Mean Max $\Phi$ (bits) | `H` Incl. | `G` Incl. | `A` Incl. | `R` Incl. | Unique Winners |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `(0.0, 0.0)` | `AND/XOR/MAJ` | 16 (0) | 0.000000 | 1.671429 | 100.00% | 100.00% | 0.00% | 0.00% | `HG: 16` |
| `(1.0, 0.0)` | `AND/XOR/MAJ` | 16 (0) | 0.000000 | 1.671429 | 0.00% | 0.00% | 100.00% | 100.00% | `AR: 16` |
| `(0.0, 1.0)` | `AND` | 12 (0) | 0.000000 | 0.440785 | 33.33% | 100.00% | 0.00% | 66.67% | `GR: 8, HG: 4` |
| `(0.0, 1.0)` | `XOR` | 16 (0) | 0.000000 | 1.587858 | 100.00% | 100.00% | 0.00% | 100.00% | `HGR: 16` |
| `(0.0, 1.0)` | `MAJ` | 12 (0) | 0.000000 | 0.440785 | 33.33% | 100.00% | 0.00% | 66.67% | `GR: 8, HG: 4` |
| `(1.0, 1.0)` | `AND` | 9 (3) | 0.094279 | 0.235740 | 44.44% | 33.33% | 55.56% | 44.44% | `AR: 2, HA: 2, GR: 1, HG: 1` |
| `(1.0, 1.0)` | `XOR` | 8 (0) | 0.416703 | 0.416703 | 100.00% | 100.00% | 100.00% | 100.00% | `HGAR: 8` |
| `(1.0, 1.0)` | `MAJ` | 10 (1) | 0.047140 | 0.236805 | 60.00% | 60.00% | 40.00% | 60.00% | `HG: 2, GR: 2, HAR: 2, HGR: 1, AR: 1, HA: 1` |

### Deterministic Corners ($\varepsilon = 0.0$)

At $\varepsilon = 0.0$, unreachable states reduce the reachable state space sharply: `(0, 0)` has 8/16 reachable states (`HG: 8`, max $\Phi = 2.0$ bits); `(1, 0)` has 2/16 reachable states (`AR: 2`, max $\Phi = 2.0$ bits); `(0, 1)` has 4/16 reachable states (all positive states tied); and `(1, 1)` has 2/16 reachable states, where `XOR` uniquely achieves `HGAR: 2` ($\Phi_4 = 1.0$ bit) while `AND` and `MAJ` have 1 positive tied state each.

### Why `H2` Failed Under `AND`

At $(1.0, 1.0, \varepsilon = 0.05)$, `AND` requires unanimous `1` inputs to trigger curtailment. On states where any upstream actor is `0`, `AND` gates clamp their outputs near $\varepsilon = 0.05$, starving the 4-node loop of cause-effect specificity. Out of 9 positive-$\Phi$ states, 3 tie across competing subcomplexes and 6 split among four different dyads (`AR: 2, HA: 2, GR: 1, HG: 1`). As a result, Household Prosumer `H` is strictly included in only 4/9 (44.44%) positive states and Utility Grid Operator `G` in only 3/9 (33.33%). Simply wiring a manual override channel is not enough: if the override rule is conjunctive (`AND`), the four-actor grid still breaks into competing pairs.

---

## 5. PyPhi 4.0 Upstream Issues Audit (10/10 Reproduced)

All findings are stored in `results/pyphi_audit.json` and verified on unmodified `pyphi-1.2.1.dev1470+gb78d0e342`:

| ID | File & Line | Reproduced Finding |
|---|---|---|
| **`PYPHI-GRID-01`** | `pyphi/new_big_phi/__init__.py:297-413` | **2,416 / 22,244** sweep `sia()` calls returned negative raw `sia.phi`, down to **`-2.367170` bits** (`AND`, `(1.0, 1.0, eps=0.01)`, state `(0, 1, 1, 1)`, subsystem `HAR`). |
| **`PYPHI-GRID-02`** | `pyphi/new_big_phi/__init__.py:297-413` | Under exact node reversal $(H,G,A,R) \to (R,A,G,H)$ (`max_tpm_iso_err = 0.0`), **71 / 2,112** subsystem pairs showed raw `sia.phi` asymmetry up to **`0.818595` bits** (`AND`, `(1.0, 1.0, eps=0.05)`, state `(1, 1, 1, 0)`, `HAR`: `0.000000` vs `-0.818595`). Clamped $\Phi$ had 0 asymmetries. |
| **`PYPHI-GRID-03`** | `pyphi/convert.py:218-391; pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `ExplicitTPM.infer_cm()` on **75 / 75** main-grid networks, injecting **480 false edges**. |
| **`PYPHI-GRID-04`** | `pyphi/network.py:98-106; pyphi/tpm.py:478-488` | `Network(tpm, cm=None)` on sparse `(1.0, 0.0, XOR, 0.05)` defaulted to an all-ones CM (16 vs 4 edges), causing a **`15.47x` slowdown** (`0.1714 s` vs `0.0111 s`) and **`0.414094`-bit** raw `sia.phi` drift. |
| **`PYPHI-GRID-05`** | `pyphi/tpm.py:478-488` | A single `1e-9` ghost perturbation in the TPM injected **3 false edges** (`4 -> 7`) via `ExplicitTPM.infer_cm()` and caused a **`17.76x` slowdown** (`0.1967 s` vs `0.0111 s`). |
| **`PYPHI-GRID-06`** | `pyphi/new_big_phi/__init__.py:578` | `maximal_complex()` flipped its winning complex under exact node relabeling on **1 / 48** checked anchor states and returned `NullPhiStructure` on **6 / 48** states. |
| **`PYPHI-GRID-07`** | `pyphi/new_big_phi/__init__.py:519-526` | `NullPhiStructure` lacks `.node_indices`, raising `AttributeError` live on **6 / 48** `maximal_complex()` returns when callers inspect `.node_indices`. |
| **`PYPHI-GRID-08`** | `pyphi/tpm.py:329-347` | `ExplicitTPM.conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs. |
| **`PYPHI-GRID-09`** | `pyphi/exceptions.py:13-19` | `StateUnreachableError` doubled its error message (`58 -> 104` chars) both on direct `pickle` round-trip and live across `ProcessPoolExecutor` on deterministic `eps = 0.0` runs. |
| **`PYPHI-GRID-10`** | `pyphi/partition.py:721` | `partition._cut_matrices(4, symmetric=True)` returned **32 / 63** asymmetric cut matrices. |

---

## 6. Reproduction

```bash
# Fast CI check (< 45 s)
/workspace/obgs-venv/bin/python ci/reproduce.py electric-grid-demand-response-n4-quick

# Full 135-cell study (~75 s on --jobs 2)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_electric_grid_demand_response_n4.study --jobs 2
```
