# Findings: Multi-Tier Supply Chain & Algorithmic Inventory Amplification (n = 5)

**Study**: `org_frontier/studies/supply_chain_bullwhip_cascades_n5`
**Date**: 2026-12-18
**Branch**: `study/dec18-supply-chain-bullwhip-n5` (off `contrib`)
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (`b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed; PyPhi unmodified on disk).
**Runtime**: Full run completed in `375.65s` (`--jobs 2`); local CI `ci/reproduce.py supply-chain-bullwhip-cascades-n5-quick` PASSED in `43.4s`.

---

## 1. Executive Summary & Verdicts

We evaluated a 5-node supply chain `(C, R, D, M, F)` — Consumer `C`, Retailer `R`, Distributor `D`, Manufacturer `M`, and Shared Demand-Forecast Platform `F` — across 4 coordination topologies (`Serial_Chain`, `Platform_Broadcast`, `Closed_Loop_Platform`, `Bypass_Direct`), 5 forecast coupling strengths ($\beta \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$), 3 bullwhip logic rules (`AND`, `XOR`, `MAJ`), and 2 noise levels ($\varepsilon \in \{0.05, 0.15\}$):

- **Parameter grid**: 96 unique networks $\times$ 8 canonical bullwhip states = 768 `n = 5` exact `sia` evaluations (plus 768 4-node operational-core evaluations).
- **Complete 32-state reference census** ($\beta = 1.0, \varepsilon = 0.05$): 12 networks $\times$ 32 states $\times$ 26 subsets ($k \ge 2$) = **9,984** exact `sia` evaluations.
- **Controls**: **C1 PASS**, **C2 PASS**, **C3 PASS**.
- **Pre-registered hypothesis tally**: **`H1 R, H2 R, H3 R, H4 R, H5 R, H6 S`**.

Five of our five organizational hypotheses were refuted in sharp, informative ways:
1. **Full platform coupling kills majority-rule integration (`H1 R`)**: All 6 `AND` and `XOR` pairs increase monotonically in $\beta$ and peak at $\beta = 1.0$, but all 3 `MAJ` pairs break monotonicity — in `Platform_Broadcast|MAJ` and `Bypass_Direct|MAJ`, full coupling ($\beta = 1.0$) collapses $\bar{\Phi}_5^+$ to `0.000000` even though partial coupling ($\beta = 0.75$) sustains positive integration (`0.053099` and `0.006101` bits).
2. **Closed-loop platform locks `F` into the winning complex, but never wins unique 5-node survival under monotone rules (`H2 R`)**: Under `AND` and `MAJ`, `Closed_Loop_Platform` leads $\bar{\Phi}_5^+$ (`0.121205` and `0.045852` bits vs. `0.026788`/`0.000000` for `Platform_Broadcast` and `0.022391`/`0.000000` for `Bypass_Direct`), yet unique 5-node complex survival is **0.00%** across all topologies because sub-triads (e.g., `CRF | RDF | DMF` at `4.600235` bits on state `11111`) outscore the 5-node whole (`3.8785` bits). Under `XOR`, `Closed_Loop_Platform` and `Platform_Broadcast` tie exactly at `0.414413` bits and `50.0%` (`16/32`) unique 5-node wins — but `Closed_Loop_Platform` puts `F` inside **100% (32/32)** of winning complexes (`CRDMF: 16, RDF: 16`) versus **50% (16/32)** in `Platform_Broadcast` (`CRDMF: 16, CR: 16`).
3. **Direct `C <-> M` bypass disintermediates middle tiers without raising whole-chain integration (`H3 R`)**: Adding `C <-> M` (`Bypass_Direct` vs. `Platform_Broadcast` at $\beta = 1.0, \varepsilon = 0.05$) *reduces* mean $\bar{\Phi}_5^+$ by **-5.20%** (`0.139420` vs. `0.147067` bits), refuting the $\ge +20\%$ gain prediction. However, the disintermediation prediction holds sharply: among sub-5-node winning complexes, middle-tier `{R, D}` inclusion falls from **100.0% (55/55)** in `Platform_Broadcast` to **82.76% (24/29)** in `Bypass_Direct`, while direct shortcut `{C, M}` capture jumps from **0.0% (0/55)** to **41.38% (12/29)**.
4. **Strict consensus (`AND`) beats inclusive bullwhip (`MAJ`) by 8.9× in mean $\bar{\Phi}_5^+$ (`H4 R`)**: Across all coupled grid cells ($\beta > 0$, both noise levels), mean $\bar{\Phi}_5^+$ orders **`XOR (0.254383) > AND (0.117201) > MAJ (0.013173)`**, reversing our predicted `MAJ > AND` middle order, even though `MAJ` has slightly more positive states (`14.58%` vs. `12.50%`; `XOR = 43.75%`).
5. **Noise drops integration by 45.81%, but `MAJ` drops slightly less than `XOR` (`H5 R`)**: Moving from $\varepsilon = 0.05$ to $\varepsilon = 0.15$ cuts overall coupled $\bar{\Phi}_5^+$ by **45.81%** (`0.166357 -> 0.090147`). `AND` loses **53.69%**, `XOR` loses **42.14%**, and `MAJ` loses **40.97%** — refuting the prediction that both monotone rules degrade faster than `XOR`.
6. **PyPhi 4.0 Upstream Audit (`H6 S`)**: All **4/4** core upstream issues were confirmed at `n = 5`, plus 2 additional ergonomics/timing findings (Section 4).

---

## 2. Controls (C1–C3)

| Control | Test | Checks | Result | Status |
|---|---|---:|---|---|
| **C1** | Decoupled `F` (`Serial_Chain` and $\beta = 0.0$, $\varepsilon = 0.05$) | 96 states | `max |Phi_5| = 0.000000` | **PASS** |
| **C2** | Open one-way serial chain DAG (`C -> R -> D -> M`, no feedback, `F` decoupled) | 2,496 subset-state pairs | `max |Phi_k| = 0.000000` | **PASS** |
| **C3** | Node relabeling `(C,R,D,M,F) -> (F,M,D,R,C)` on positive-$\Phi_5$ states | 27 positive states | `max |diff| = 9.44e-16` | **PASS** |

*Note on C3*: On the 29 negative-$\Phi_5$ states encountered in the same relabeling test, **26 of 29 (89.7%)** broke exact relabeling invariance by up to **`1.000164` bits** (logged as `PYPHI-SC-02`).

---

## 3. Detailed Results by Hypothesis

### 3.1 H1 — Coupling Strength $\beta$ Curves ($\varepsilon = 0.05$, 8 Canonical States)

| Topology | Rule | $\beta = 0.0$ | $\beta = 0.25$ | $\beta = 0.50$ | $\beta = 0.75$ | $\beta = 1.0$ | Monotonic & Max at 1.0? |
|---|---|---:|---:|---:|---:|---:|---|
| `Platform_Broadcast` | `AND` | 0.000000 | 0.044088 | 0.089565 | 0.089565 | 0.089565 | Yes |
| `Platform_Broadcast` | `XOR` | 0.000000 | 0.257087 | 0.279843 | 0.392227 | 0.414413 | Yes |
| `Platform_Broadcast` | `MAJ` | 0.000000 | 0.015481 | 0.037980 | 0.053099 | **0.000000** | **No** |
| `Closed_Loop_Platform` | `AND` | 0.000000 | 0.067427 | 0.325699 | 0.416531 | 0.484819 | Yes |
| `Closed_Loop_Platform` | `XOR` | 0.000000 | 0.246121 | 0.262558 | 0.342057 | 0.414413 | Yes |
| `Closed_Loop_Platform` | `MAJ` | 0.000000 | 0.020089 | 0.020027 | 0.008309 | 0.037717 | **No** |
| `Bypass_Direct` | `AND` | 0.000000 | 0.046607 | 0.089565 | 0.089565 | 0.089565 | Yes |
| `Bypass_Direct` | `XOR` | 0.000000 | 0.042503 | 0.167564 | 0.454913 | 0.593802 | Yes |
| `Bypass_Direct` | `MAJ` | 0.000000 | 0.000000 | 0.000000 | 0.006101 | **0.000000** | **No** |

**Verdict**: `6/9` pass (threshold $\ge 7/9$) $\rightarrow$ **H1 Refuted**.

### 3.2 H2 & H3 — Complete 32-State Reference Census ($\beta = 1.0, \varepsilon = 0.05$)

| Topology | Rule | Mean $\bar{\Phi}_5^+$ | Pos $\Phi_5$ | Unique 5-Win | `F` in All Winners | Top Winning Complexes |
|---|---|---:|---:|---:|---:|---|
| `Serial_Chain` | `AND` | 0.000000 | 0/32 | 0.0% | 0/32 | `CR:10, DM:10, NONE:6, RD:4` |
| `Serial_Chain` | `XOR` | 0.000000 | 0/32 | 0.0% | 0/32 | `RD:32` |
| `Serial_Chain` | `MAJ` | 0.000000 | 0/32 | 0.0% | 0/32 | `DM:10, CR:10, NONE:6, RD:4` |
| `Platform_Broadcast` | `AND` | 0.026788 | 2/32 | 0.0% | 3/32 | `NONE:19, CR:5, DM:4, CRF:3` |
| `Platform_Broadcast` | `XOR` | 0.414413 | 16/32 | 50.0% | 16/32 | `CRDMF:16, CR:16` |
| `Platform_Broadcast` | `MAJ` | 0.000000 | 0/32 | 0.0% | 10/32 | `CR:9, CRF:8, NONE:6, DM:4` |
| `Closed_Loop_Platform` | `AND` | 0.121205 | 1/32 | 0.0% | 6/32 | `NONE:14, CR:5, DM:5, CR\|DM:1` |
| `Closed_Loop_Platform` | `XOR` | 0.414413 | 16/32 | 50.0% | **32/32** | `CRDMF:16, RDF:16` |
| `Closed_Loop_Platform` | `MAJ` | 0.045852 | 4/32 | 0.0% | 14/32 | `RD:8, NONE:6, CF:2, DF:2` |
| `Bypass_Direct` | `AND` | 0.022391 | 1/32 | 0.0% | 0/32 | `NONE:23, RD:2, DM:2, CR:1` |
| `Bypass_Direct` | `XOR` | 0.395868 | 16/32 | 50.0% | 16/32 | `CRDMF:16, NONE:16` |
| `Bypass_Direct` | `MAJ` | 0.000000 | 0/32 | 0.0% | 6/32 | `NONE:12, CRM:2, CM:2, CMF:2` |

- **H2 Verdict**: **Refuted** (0% unique 5-node wins in `AND`/`MAJ`; exact tie with `Platform_Broadcast` in `XOR`).
- **H3 Verdict**: **Refuted** (`Bypass_Direct` mean $\bar{\Phi}_5^+ = 0.139420$ vs. `Platform_Broadcast` `0.147067`, a **-5.20%** change vs. $\ge +20\%$ bar). Sub-5-node disintermediation nevertheless occurred strongly: `{R, D}` inclusion dropped `100.0% (55/55) -> 82.76% (24/29)`, while `{C, M}` shortcut capture jumped `0.0% (0/55) -> 41.38% (12/29)`.

### 3.3 H4 & H5 — Rule Hierarchy & Noise Attenuation (Coupled Grid Cells, $\beta > 0$)

- **H4**: `XOR = 0.254383` (43.75% pos) > `AND = 0.117201` (12.50% pos) > `MAJ = 0.013173` (14.58% pos) $\rightarrow$ **Refuted** (`AND > MAJ` in mean $\bar{\Phi}_5^+$).
- **H5**: $\varepsilon = 0.05 \rightarrow 0.15$ overall drop **45.81%** (`0.166357 -> 0.090147`): `AND` **-53.69%** (`0.160213 -> 0.074189`), `XOR` **-42.14%** (`0.322292 -> 0.186473`), `MAJ` **-40.97%** (`0.016567 -> 0.009779`) $\rightarrow$ **Refuted** (`MAJ` drop < `XOR` drop).

---

## 4. Standing PyPhi 4.0 Upstream Audit (`H6 S`, `results/pyphi_audit.json`)

All file/line references come directly from the installed PyPhi 4.0 (`b78d0e342`) without modifying any file on disk:

1. **`PYPHI-SC-01` (`pyphi/network.py:58–75`, high)**: `Network(tpm, cm=None)` defaults to an all-ones CM, bypassing `is_strong()` on decoupled `F` (`Serial_Chain` and $\beta = 0.0$). Across 96 calls, this caused a **127.89× slowdown** (`10.5423s` vs. `0.0824s`) and **35/96 (36.5%) spurious negative `sia.phi` states** (worst `-0.657839` bits) where exact $\Phi_5 = 0$.
2. **`PYPHI-SC-02` (`pyphi/new_big_phi/__init__.py:297–413`, high)**: Negative `sia.phi` occurred on **29.69% (228/768)** of `n = 5` grid evaluations (worst `-0.778557` bits) and **6.14% (613/9,984)** of reference subset-census calls. Under exact node relabeling `(C,R,D,M,F) -> (F,M,D,R,C)`, **26 of 29 (89.7%)** negative states broke invariance by up to **`1.000164` bits** (e.g., `Closed_Loop_Platform|AND|beta=0.5|11001`: `0.0` vs. `-1.000164`), whereas all 27 positive states stayed invariant to `<= 9.44e-16`.
3. **`PYPHI-SC-03` (`pyphi/new_big_phi/__init__.py:578–582`, medium)**: `maximal_complex()` returned `NullPhiStructure` (lacking `.node_indices`) on **33.3% (16/48)** of calls and silently dropped tied winning complexes on **2/48** calls: `Closed_Loop_Platform|AND|11111` (`CRF | RDF | DMF` tied at `4.600235` bits; returned only `(2, 3, 4)` = `DMF`) and `Bypass_Direct|MAJ|10000` (`CRF | CMF` tied at `0.147590` bits; returned only `(0, 3, 4)` = `CMF`).
4. **`PYPHI-SC-04` (`pyphi/tpm.py:446–476`, medium)**: Exact `!=` in `ExplicitTPM.infer_edge()` causes a `beta = 1e-6` ghost edge to trigger full `n = 5` partition evaluation, producing a **753.82× slowdown** (`13.8081s` vs. `0.0183s` over 18 calls) and spurious negative `sia.phi` of **`-0.22089667` bits** (`Platform_Broadcast|XOR|11111`) and `-0.22089635` bits (`Closed_Loop_Platform|XOR|11111`) even at `PRECISION = 13`.
5. **`PYPHI-SC-05` (`pyphi/new_big_phi/__init__.py:297–413`, low)**: Positive `n = 5` states average `1602.34 ms` (full 1,061-partition scan) vs. `58.61 ms` on non-positive early-exit states (`27.34×` asymmetry), and silent `system_state` ties occurred on **41.4% (318/768)** of grid states and **25.0% (2,495/9,984)** of reference census calls.
6. **Ergonomics note (`pyphi/conf.py:265`)**: Context manager `pyphi.config.override(PRECISION=6)` emits a spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` cache invalidation on exit because it restores every config attribute rather than only modified keys.

---

## 5. Reproduction

```bash
python -m org_frontier.studies.supply_chain_bullwhip_cascades_n5.study --quick --jobs 2
python -m org_frontier.studies.supply_chain_bullwhip_cascades_n5.study --jobs 2
python ci/reproduce.py supply-chain-bullwhip-cascades-n5-quick
```
