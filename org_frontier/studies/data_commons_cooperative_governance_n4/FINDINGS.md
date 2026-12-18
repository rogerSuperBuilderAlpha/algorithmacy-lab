# Findings: Data Cooperatives vs. Extractive Platform Hubs (n = 4)

**Study**: `org_frontier/studies/data_commons_cooperative_governance_n4`  
**Date**: 2026-12-18  
**Branch**: `study/dec18-data-commons-n4`  
**Pre-registration**: [`hypotheses.md`](hypotheses.md) (Commit 1: `3fb6a780`)  
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Scale**: 105 exact IIT-4.0 network cells (75 main grid + 30 peer-solidarity controls), 1,680 full-network states, 18,480 `sia` evaluations (runtime 126.3s at `--jobs 2`).

## Executive Summary

**Verdict tally**: `H1 R, H2 R, H3 R, H4 R, H5 R, H6 S` (Controls `C1–C3` all **PASS**).

The experiment uncovered a striking **Platform–Trust Regulatory Capture Paradox**: giving a Collective Data Trust `T` direct, full-strength revocation/veto authority (`v = 1.0`) over Platform `P` does **not** unite the 4-node cooperative `{A, B, P, T}`. Instead, it closes a tight two-node feedback loop between Platform and Steward (`P <-> T`). That `{P, T}` dyad captures the maximal complex and **expels both data contributors `A` and `B`** (`0.0%` unique 4-node survival and `0.0%` joint contributor inclusion at `(v = 1.0, f = 1.0)` across all three governance rules).

Conversely, the full 4-node cooperative `{A, B, P, T}` achieves its highest survival when the Trust has **no direct `T -> P` shortcut** (`v = 0.0`) and instead routes shared feedback/dividends back to contributors (`f = 0.75–1.0` on `XOR`: **50.0% unique 4-node survival**, **0.0% splinter-dyad capture**, `mean max(0, Phi_4) = 0.4167` bits), forcing causal closure to pass through the contributors (`A, B -> P -> T -> A, B`). On `MAJ`, 4-node integration survives *only* along the intermediate dividend ridge `f = 0.5` (`0.1166–0.1196` bits, `12.5%` unique 4-node survival) and vanishes completely (`0.0000` bits) at all four corners.

## Controls

| Control | Description | Measured Value | Status |
|---|---|---|---|
| **C1** | Decoupled Trust at `(v = 0, f = 0, s = 0)` (48 states) | `max Phi_4 = 0.000000`, `max incl(T) = 0.000000` | **PASS** |
| **C2** | Contributor permutation invariance `A <-> B` (75 main cells, 1,200 states) | `max_pos_diff = 0.00e+00`, `incl(A) == incl(B)` in 75/75 cells | **PASS** |
| **C3** | Cyclic node-relabeling invariance `(A,B,P,T)->(B,P,T,A)` at `(0.5, 0.5)` | `6` positive states checked, `max_pos_diff = 2.22e-16` | **PASS** |

All 105 cells also verified `cm == ExplicitTPM(tpm).infer_cm()` (105/105 exact match).

## Pre-registered Hypothesis Verdicts

| Hypothesis | Verdict | Exact Numbers & Mechanistic Explanation |
|---|---|---|
| **H1** (Fiduciary Trust `(1,1)` restores `Phi_4 > 0.10`, joint `{A,B}` inclusion, and `u4` over `(0,0)`) | **Refuted (R)** | `mean_phi4_pos` at `(1,1)`: `AND = 0.102578`, `XOR = 0.416703`, `MAJ = 0.000000`. Unique 4-node survival `u4 = 0.0%` and joint `{A,B}` inclusion `= 0.0%` at `(1,1)` in all 3 rules because the tight `{P, T}` dyad captures the maximal complex (`XOR: [PT:8, NONE:8]`, `AND: [AT:2, BT:2, PT:4, NONE:8]`, `MAJ: [AT:2, BT:2, PT:4, TIE:4, NONE:4]`). |
| **H2** (Pure veto `(1,0)` > pure dividend `(0,1)` on `Phi_4` and `u4` in >= 2/3 rules) | **Refuted (R)** | Veto wins `0/3` rules. `AND`: `0.102578 vs 0.102561` (`u4: 0.0% vs 0.0%`). `XOR`: tied on `Phi_4` (`0.416703 vs 0.416703`), but **pure dividend crushes pure veto on 4-node survival**: `u4 = 50.0%` (`[ABPT:8, NONE:8]`) at `(0,1)` vs `0.0%` (`[PT:8, NONE:8]`) at `(1,0)`! `MAJ`: `0.000000 vs 0.000000`. |
| **H3** (Mid-governance trough: `(0.5,0.5)` drops > 40% vs `(1,1)` in all 3 rules) | **Refuted (R)** | Holds sharply for `XOR` (`0.048760 vs 0.416703`, **-88.3%**), fails for `AND` (`0.094279 vs 0.102578`, **-8.1%**), and **inverts** for `MAJ` (`0.116583 vs 0.000000`, where partial governance is the *only* regime with positive `Phi_4`). |
| **H4** (Rule hierarchy `XOR > MAJ > AND` on both `Phi_4` and `u4` over 24 non-decoupled main cells) | **Refuted (R)** | Unique 4-node survival follows `XOR (16.41%) > MAJ (2.60%) > AND (2.08%)` (order holds), but `mean_phi4_pos` orders `XOR (0.201708) > AND (0.076624) > MAJ (0.037377)` (`AND` beats `MAJ` by 2.05×). |
| **H5** (Peer solidarity `s = 0.5` lifts `{A,B}` at `(0,0)` in all 3 rules & drops `u4` at `(1,1)` in >= 2/3 rules) | **Refuted (R)** | At extractive `(0,0)`, `s = 0.5` lifts joint `{A,B}` inclusion in `AND` (`12.5% -> 75.0%`) and `MAJ` (`0.0% -> 37.5%`), but leaves `XOR` unchanged at `50.0%` (converting `[ABP:8]` into `[AB:7, AP:4, BP:4, ABP:1]`). At `(1,1)`, `u4` is already `0.0%` at `s = 0.0`, so `0/3` rules drop; instead `s = 0.5` rescues contributors from `{P, T}` capture in `AND` (`0% -> 75.0%`) and `MAJ` (`0% -> 50.0%`). At `s = 1.0`, contributors exit into an autonomous `{A,B}` dyad (`100%`, `Phi_4 = 0`). |
| **H6** (PyPhi 4.0 upstream audit logs >= 3 concrete issues) | **Supported (S)** | **5 concrete, reproducible PyPhi 4.0 issues** logged in [`results/pyphi_audit.json`](results/pyphi_audit.json) with exact source file/line citations. |

## Canonical Regime Comparison (`s = 0.0`)

| Rule | Regime `(v, f)` | `mean max(0, Phi_4)` | Unique 4-node `u4` | Joint `{A,B}` Incl. | Splinter Dyad | Dominant Winners (of 16 states) |
|---|---|---:|---:|---:|---:|---|
| `AND` | Extractive `(0, 0)` | `0.0000` | `0.0%` | `12.5%` | `50.0%` | `AP:4, BP:4, ABP:2, TIE:2, NONE:4` |
| `AND` | Pure Dividend `(0, 1)` | `0.1026` | `0.0%` | `0.0%` | `25.0%` | `AT:2, BT:2, TIE:2, NONE:10` |
| `AND` | Balanced `(0.5, 0.5)` | `0.0943` | `6.3%` | `6.3%` | `50.0%` | `AP:3, BP:3, AT:1, BT:1, ABPT:1, TIE:3, NONE:4` |
| `AND` | Pure Veto `(1, 0)` | `0.1026` | `0.0%` | `0.0%` | `50.0%` | `PT:4, AP:2, BP:2, NONE:8` |
| `AND` | Full Trust `(1, 1)` | `0.1026` | `0.0%` | `0.0%` | `50.0%` | `PT:4, AT:2, BT:2, NONE:8` |
| `XOR` | Extractive `(0, 0)` | `0.0000` | `0.0%` | `50.0%` | `0.0%` | `ABP:8, NONE:8` |
| `XOR` | Pure Dividend `(0, 1)` | `0.4167` | **`50.0%`** | **`50.0%`** | **`0.0%`** | **`ABPT:8, NONE:8`** |
| `XOR` | Balanced `(0.5, 0.5)` | `0.0488` | `6.3%` | `43.8%` | `56.3%` | `PT:9, ABT:5, ABP:1, ABPT:1` |
| `XOR` | Pure Veto `(1, 0)` | `0.4167` | `0.0%` | `0.0%` | `50.0%` | `PT:8, NONE:8` |
| `XOR` | Full Trust `(1, 1)` | `0.4167` | `0.0%` | `0.0%` | `50.0%` | `PT:8, NONE:8` |
| `MAJ` | Extractive `(0, 0)` | `0.0000` | `0.0%` | `0.0%` | `0.0%` | `TIE:16` (100% `AP/BP` ties) |
| `MAJ` | Pure Dividend `(0, 1)` | `0.0000` | `0.0%` | `0.0%` | `50.0%` | `AT:4, BT:4, TIE:4, NONE:4` |
| `MAJ` | Balanced `(0.5, 0.5)` | **`0.1166`** | **`12.5%`** | `12.5%` | `50.0%` | `PT:4, AP:2, BP:2, ABPT:2, TIE:6` |
| `MAJ` | Pure Veto `(1, 0)` | `0.0000` | `0.0%` | `0.0%` | `50.0%` | `PT:4, AP:2, BP:2, TIE:4, NONE:4` |
| `MAJ` | Full Trust `(1, 1)` | `0.0000` | `0.0%` | `0.0%` | `50.0%` | `PT:4, AT:2, BT:2, TIE:4, NONE:4` |

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

1. **`PYPHI-DATA-01`** (`pyphi/network.py:94-106`, *high*): Omitting `cm` defaults to an all-ones connectivity matrix, bypassing `is_strong()` pruning at the decoupled extractive hub `(0, 0)`. This causes a **20.5×–53.7× slowdown** across the 3 rules (`AND: 21.2×, XOR: 20.5×, MAJ: 53.7×`) and emits **28/48 spurious negative `sia.phi` states** (worst `-0.875435` bits on `AND`).
2. **`PYPHI-DATA-02`** (`pyphi/tpm.py:446-476; pyphi/new_big_phi/__init__.py:381-405`, *high*): Exact floating-point `!=` in `ExplicitTPM.infer_edge()` causes a ghost veto `v = 1e-6` to bypass `is_strong()` for a **38.5×–76.3× slowdown** (`MAJ: 38.5×, AND: 49.2×, XOR: 76.3×`) while returning `<= 3.39e-7` bits. Temporarily setting PyPhi's default `PRECISION = 6` produces up to `7.27e-7` error on `XOR` (`0` MIP flips and `0` false positives at `eps = 0.05`).
3. **`PYPHI-DATA-03`** (`pyphi/new_big_phi/__init__.py:381-405`, *high*): Short-circuiting `MapReduce` on the first falsy partition produces negative `sia.phi` on **12.69% (`2,346 / 18,480`)** of all study evaluations (worst `-1.377277` bits).
4. **`PYPHI-DATA-04`** (`pyphi/new_big_phi/__init__.py:519-526, 578-582`, *medium*): `maximal_complex()` has a return-type mismatch—defaulting to `NullPhiStructure()` (which lacks `.node_indices`) instead of `NullSystemIrreducibilityAnalysis()` on **78/240 (32.5%)** direct calls—and silently drops tied complexes in a way that **deterministically breaks `A <-> B` contributor symmetry**: on **33/33 (100%)** symmetric tied states, `maximal_complex()` picked contributor `B` over `A` (**33 vs. 0**).
5. **`PYPHI-DATA-05`** (`pyphi/new_big_phi/__init__.py:350-360`, *low*): Unreachable dead-code check `if partitions == "GENERAL":` nested directly inside `if partitions is None:` in `sia()`, preventing `is_disconnecting_partition` from attaching when `partition_scheme="GENERAL"` is passed with `partitions=None`.

## Reproduction

```bash
python -m org_frontier.studies.data_commons_cooperative_governance_n4.study --quick --jobs 2
python -m org_frontier.studies.data_commons_cooperative_governance_n4.study --jobs 2
python ci/reproduce.py data-commons-cooperative-governance-n4-quick
```
