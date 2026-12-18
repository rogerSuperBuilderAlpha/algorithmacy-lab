# O03 n=4 construct boundary — findings

A pre-registered exact IIT-4.0 follow-up to Wave 1 (`org_frontier/studies/o03_construct_boundary/`, PR #1569),
testing whether the construct boundary between **algorithmacy** (irreducible whole-system `Φ_MIP > 1e-9` over
reachable states with the full 4-node set in tie-aware `top_ties`) and **directive algorithmic management**
persists at **`n = 4`** across two organizational architectures:

- **Architecture A (152 systems):** 3 parties + 1 platform `(P1, P2, P3, S)` across 6 families
  (`A-D3`, `A-D2`, `A-D1`, `A-ND-Auto`, `A-ND-Peer`, `A-ND-Cycle`).
- **Architecture B (124 systems):** 2 parties + 2 bidirectionally coupled mediators `(W, S1, S2, C)` across 4
  families (`B-Dir-Facing`, `B-Dir-Broadcast`, `B-ND-Auto`, `B-ND-Peer`).

All 276 deterministic `n = 4` systems were evaluated with exact IIT-4.0 PyPhi pinned at `b78d0e342`
(`/workspace/obgs-venv/bin/python`, one-file stub `graphillion` disclosed) in **290.67 s** (`--jobs 2`).
Both `n = 3` validation controls passed (`C1 PASS`, `C2 PASS`: `directive_AND_phi = 2.000000`,
`transparent_CMC_phi = 0.000000`). **Five of seven pre-registered hypotheses were supported and two were refuted**
(`tally: H1 S, H2 R, H3 S, H4 S, H5 S, H6 S, H7 R`).

Reproduce full study: `python -m org_frontier.studies.o03_n4_nondirective_boundary.study --jobs 2 --write`
Fast deterministic CI check (~23 s): `python -m org_frontier.studies.o03_n4_nondirective_boundary.study --quick --jobs 2`

## Family summary (276 systems)

| Family | Arch | N | `max Φ_whole > 0` | `full_in_best_top_ties` | `full_unique_best_core` | `raw_mc_is_full` | `any_state_tie_drops_full` | `{S1,S2}` strict capture | Max `Φ` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **A-D3** | A | 12 | 5 | 5 | 5 | 5 | 0 | 0 | 3.000000 |
| **A-D2** | A | 16 | 7 | 3 | 3 | 3 | 0 | 0 | 3.000000 |
| **A-D1** | A | 16 | 7 | 3 | 3 | 3 | 0 | 0 | 3.000000 |
| **A-ND-Auto** | A | 48 | 25 | 15 | 15 | 15 | 0 | 0 | 3.000000 |
| **A-ND-Peer** | A | 48 | 46 | 17 | 13 | 17 | 0 | 0 | 5.000000 |
| **A-ND-Cycle-Pure** | A | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 2.000000 |
| **A-ND-Cycle-Joint** | A | 8 | 7 | 3 | 1 | 3 | 0 | 0 | 2.000000 |
| **B-Dir-Facing** | B | 36 | 22 | 2 | 0 | 1 | 0 | 20 | 2.000000 |
| **B-Dir-Broadcast** | B | 16 | 11 | 7 | 1 | 4 | 0 | 3 | 2.000000 |
| **B-ND-Auto** | B | 36 | 14 | 8 | 4 | 7 | 0 | 6 | 2.000000 |
| **B-ND-Peer** | B | 36 | 23 | 11 | 6 | 8 | 0 | 8 | 4.000000 |

## Hypothesis verdicts

| ID | Verdict | Observed | Pre-registered threshold |
| --- | --- | --- | --- |
| **H1** | **SUPPORTED** | `A-D3`: **7/12** collapse to `Φ = 0`; **5/12** retain `Φ > 0` | `>= 6/12` collapse and `<= 6/12` positive |
| **H2** | **REFUTED** | `A-D2`: **3/16** (18.75%); `A-D1`: **3/16** (18.75%) full-core | `>= 4/16` (25%) in both `A-D2` and `A-D1` |
| **H3** | **SUPPORTED** | `A-ND-Auto`: **15/48** (31.25%) full-core (all 15 unique) | `>= 8/48` full-core |
| **H4** | **SUPPORTED** | `A-ND-Peer`: **46/48** `Φ > 0`, **13/46** (28.26%) unique full-core | `>= 24/48` `Φ > 0` and `< 50%` unique full-core |
| **H5** | **SUPPORTED** | Arch B: **37/70** (52.86%) `Φ > 0` systems strictly captured by `{S1, S2}` (**51/70** in `top_ties`) | `>= 15%` strict `{S1, S2}` capture |
| **H6** | **SUPPORTED** | Arch B non-directive: **19/72** full-core; Arch B directive: **19/52** collapse to `Φ = 0` | `>= 10` ND full-core and `>= 10` Dir collapse |
| **H7** | **REFUTED** | **0/276** per-state full-core drops (despite **192/276** systems having ties and **8** cross-state `FullTie != RawMC` divergences in Arch B) | `>= 10/276` per-state drops |

## Key scientific findings

### 1. Construct-boundary non-equivalence holds cleanly at `n = 4` in both architectures (H1, H3, H6)
- **Architecture A:** Under all-sided directive command (`A-D3`), **7 of 12** rules collapse to `whole_phi = 0`
  (`CONST_0`, `PROJ_P1`, `PAIR_AND`, `PAIR_XOR`, `MAJ3`, `VETO_12_NOT3`, `WEIGHTED_211_Q2`). Only extreme-quorum
  symmetric gates (`AND3`, `OR3`, `NAND3`, `Φ = 3.0000`) and parity gates (`XOR3`, `XNOR3`, `Φ = 0.2500`) survive
  directive synchronization. Conversely, **39** non-directive Architecture A systems (`A-ND-Auto`: 15/48;
  `A-ND-Peer`: 17/48; `A-ND-Cycle-Joint`: 3/8; `A-ND-Cycle-Pure`: 4/4) achieve full 4-node core algorithmacy
  without `P1'=P2'=P3'=S`.
- **Architecture B:** Splitting the platform into two coupled mediators `{S1, S2}` does not collapse the construct
  boundary: **19/72** non-directive systems (`B-ND-Auto`: 8/36, `B-ND-Peer`: 11/36, peaking at `Φ = 4.0000` on
  `B-ND-Peer:f=AND:g=AND` and `f=OR:g=OR`) achieve full `{W, S1, S2, C}` core, while **19/52** directive stacks
  (`14/36` `B-Dir-Facing`, `5/16` `B-Dir-Broadcast`) collapse to `Φ = 0`.

### 2. Why H2 was refuted: parity gates lose the maximal complex under partial binding
In both `A-D2` and `A-D1`, **7/16** systems achieve `whole_phi > 0` (`AND3:g=AND`, `OR3:g=XOR`, `NAND3:g=AND`,
plus all 4 `XOR3`/`XNOR3` × `{AND, XOR}` combinations), **but** only the 3 monotone extreme-quorum combinations
keep `{P1, P2, P3, S}` in `best_top_ties` (`Φ = 3.0000`). The 4 parity combinations have positive whole-system
`Φ` (`0.5` to `1.0`) that is strictly outscored by smaller sub-cores, dropping full-core prevalence from the
expected `>= 25%` to **18.75% (3/16)**.

### 3. Peer-ring competition (H4) and coupled dual-mediator `{S1, S2}` capture (H5)
- In `A-ND-Peer`, adding a direct party peer ring raises whole-system `Φ > 0` prevalence to **46/48** (peaking at
  `Φ = 5.0000` on `AND3:g=AND`, `OR3:g=OR`, `NAND3:g=A_AND_NOT_B`), yet only **13/46 (28.26%)** keep the full
  4-party system as their unique maximal complex.
- In Architecture B, coupling two mediators creates an autonomous algorithmic sub-core: across all 70 Architecture B
  systems with `whole_phi > 0`, `{S1, S2}` **strictly captures** the maximal complex (beating `{W, S1, S2, C}`) in
  **37/70 (52.86%)** systems and ties for top complex in **51/70 (72.86%)**. In `B-Dir-Facing` (`W'=S1, C'=S2`),
  capture is nearly total: **20 of 22** `Φ > 0` systems are strictly captured by `{S1, S2}`, and **0 of 36** keep
  `{W, S1, S2, C}` as a unique maximal complex.

### 4. Why H7 was refuted: PyPhi's hidden largest-first tie bias in `reachable_subsystems`
Across all 276 systems, **192/276 (69.6%)** exhibit multi-way `maximal_complex()` ties within at least one reachable
state — yet `any_state_tie_drops_full` was **0/276**. Inspection of PyPhi's source explains why:
`reachable_subsystems` (`pyphi/new_big_phi/__init__.py:17-27`) iterates `utils.powerset(indices, nonempty=True, reverse=True)`
(largest-to-smallest), and `maximal_complex` (`lines 578-582`) calls Python's `max()`, which preserves the **first**
maximum in generator order. Thus within a single state, `maximal_complex()` silently prefers the largest tied
subsystem (protecting the 4-node core when tied in-state, while still silently dropping tied equal-cardinality
sub-cores in reverse lexicographic order). Across states, however, **8** Architecture B systems (`B-Dir-Facing:AND:AND`,
`B-Dir-Broadcast:AND:XOR`, `XOR:AND`, `XOR:A_AND_NOT_B`, `B-ND-Auto:f=AND:g=XNOR`, `B-ND-Peer:f=AND:g=XNOR`,
`f=XNOR:g=AND`, `f=XNOR:g=A_AND_NOT_B`) had `full_in_best_top_ties = True` while `best_raw_core` picked a strict
subset from an earlier reachable state hitting the same `best_core_phi`.

## PyPhi upstream issue audit (standing rule)

Logged in `results/pyphi_audit.json` (PyPhi `b78d0e342`, 276 systems, 0 unhandled exceptions, 0 warnings):

1. **Confirmed `n = 4` silent zero-Φ bug in `partition_scheme="GENERAL"` (`pyphi/new_big_phi/__init__.py:350-360`):**
   Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` instead of
   `if partition_scheme == "GENERAL":`. On `A-D3:AND3` at state `(1, 1, 1, 1)`, default `new_big_phi.sia(sub)`
   returns **`Φ = 3.000000`**, whereas `new_big_phi.sia(sub, partition_scheme="GENERAL")` silently returns
   **`Φ = 0.000000`** because the all-zeros no-op cut leaks into `shortcircuit_func=utils.is_falsy`.
2. **Confirmed `AttributeError` return-type mismatch in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`):**
   `irreducible_complexes()` yields `SystemIrreducibilityAnalysis` objects (with `.node_indices`), but
   `maximal_complex()` uses `default=NullPhiStructure()`. On `A-D3:CONST_0` at `(0, 0, 0, 0)`,
   `maximal_complex()` returns `NullPhiStructure` with `hasattr(..., "node_indices") == False`. Fix:
   `default=NullSystemIrreducibilityAnalysis()`.
3. **New `n = 4` finding — undocumented reverse-size & reverse-lexicographic tie bias in `maximal_complex()`
   (`pyphi/new_big_phi/__init__.py:17-27, 578-582`):**
   **192/276 (69.6%)** of our `n = 4` systems have per-state ties in `irreducible_complexes()`. Because
   `reachable_subsystems` uses `utils.powerset(indices, nonempty=True, reverse=True)` ("to optimize parallel
   resource usage") and `maximal_complex()` applies plain `max()`, the tie-break silently depends on generator
   order: larger subsets beat smaller subsets in-state (e.g., `B-Dir-Facing:AND:AND` at `(1,1,1,1)` has a 6-way tie
   at `Φ = 2.0`), and among equal-cardinality subsets `('S2', 'C')` beats `('S1', 'S2')` beats `('W', 'S1')`,
   breaking node-relabeling invariance without exposing a `.ties` field or warning.
4. **Runtime profile (`n = 4` `irreducible_complexes` overhead):**
   Median system time was **996.24 ms**, p95 was **7,355.71 ms**, and the 5 slowest systems (all 16-reachable-state
   parity-coupled systems: `A-ND-Peer:XNOR3:g=XNOR` at 9.63 s, `XNOR3:g=XOR` at 9.20 s, `A-ND-Cycle-Joint:XOR3` at
   8.68 s, `XOR3:g=XNOR` at 8.35 s, `XOR3:g=XOR` at 8.33 s) reflect repeated `Subsystem` construction across all
   15 non-empty subsets in `reachable_subsystems` (even disconnected ones) plus subsystem cache clearing after each
   `sia` call.
