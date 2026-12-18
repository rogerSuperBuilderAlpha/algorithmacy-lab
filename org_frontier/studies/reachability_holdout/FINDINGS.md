# reachability_holdout — findings

**Question.** In `fixed_point_states` (PR #1436) a triad was integrated (Φ > 0) only at states that some other state leads
to. That rule was found after the fact. Does it hold on forms #1436 never ran?

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.1, every present state, threshold 1e-9. Hypotheses (`hypotheses.md`,
commit `460c1574` on `study/dec13-reachability-holdout`) were pushed before `run.py` existed and were not edited afterwards.
Results: `results/part_a.csv`, `results/part_b.csv`, `results/run_output.txt` (scored run, 497 s, 2 workers),
`results/score_output.txt` (`score.py`, deterministic from the saved CSVs).

**Control C1 passed:** AND mediator, straight readouts, η = 0.1, largest Φ over the 8 states = 1.155438 (#1407's value).

**Panels.** Part A: 1,024 random 3-node forms with asymmetric parties (S' = f(W, C), W' = h1(S, W), C' = h2(S, C), h1 ≠ h2)
× 8 states = 8,192 cells. Part B: 512 random 4-node forms (S' = g(W, C, D), each party reads S straight or negated)
× 16 states = 8,192 cells. Seed 20261213 for both.

## Results

| Part | forms | cells | positive | binding forms | unreachable cells | unreachable and positive | positive whose cause is a predecessor | positive with ≥ 4 predecessors | effect = noiseless next state |
|---|---|---|---|---|---|---|---|---|---|
| A (3 nodes) | 1,024 | 8,192 | 169 | 106 | 3,401 | 0 | 169/169 | 0 | 8,184/8,192 (99.90%) |
| B (4 nodes) | 512 | 8,192 | 120 | 95 | 6,150 | 0 | 120/120 | 39 (27 with 4, 12 with 5) | 8,192/8,192 (100.00%) |

Binder cells (cells in forms with at least one positive state) by number of predecessors, positive/total:

| predecessors | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Part A | 0/266 | 132/382 | 37/144 | 0/46 | 0/10 | – | – | – |
| Part B | 0/1140 | 11/22 | 24/44 | 46/92 | 27/64 | 12/92 | 0/44 | 0/22 |

| Prediction | Part A | Part B | Verdict |
|---|---|---|---|
| H1 no cell with zero predecessors has Φ > 0 | holds: 0/3,401 | holds: 0/6,150 | **SUPPORTED** |
| H2 in every positive cell the specified cause is a predecessor | holds: 169/169 | holds: 120/120 | **SUPPORTED** |
| H3 one-predecessor binder share strictly between 0 and 1 | holds: 132/382 | holds: 11/22 | **SUPPORTED** |
| H4 no positive cell has 4 or more predecessors | holds: 0 | fails: 39 | **REFUTED** |
| H5 binder share at 2 predecessors > share at 1, and > share at 3 or more | fails: 37/144 = 0.2569 < 132/382 = 0.3455 | holds: 24/44 = 0.5455 > 11/22 = 0.5 and > 85/314 = 0.2707 | **REFUTED** |
| H6 specified effect = noiseless next state in ≥ 98% of cells | holds: 99.90% | holds: 100.00% | **SUPPORTED** |

## After the fact (post hoc, `posthoc.py`, `results/posthoc_output.txt`; not pre-registered)

- Part A: positive Φ takes 6 values: 1.155438 (62 cells), 0.618190 (70), 0.408856 (8), 0.376945 (8), 0.373303 (8),
  0.359413 (13). Largest Φ 1.155438 at A f=NOR h1=NOT_X h2=NOT_X_OR_Y, state 010. Largest predecessor count among positive
  cells: 2 of 8 states. Binding forms by number of positive states: 1: 81, 2: 16, 4: 4, 8: 5. Binding forms by mediator rule
  f: XOR 29, XNOR 15, X_AND_NOT_Y 13, AND 9, OR 9, NAND 8, NOT_X_OR_Y 8, NOT_X_AND_Y 6, X_OR_NOT_Y 6, NOR 3.
- Part B: positive Φ takes 6 values: 1.218911 (11 cells), 0.593547 (4), 0.328591 (46), 0.317563 (20), 0.190538 (27),
  0.109530 (12). Largest Φ 1.218911 at B g=1 pol=000, state 0100. Largest predecessor count among positive cells: 5 of 16
  states. Binding forms by number of positive states: 1: 76, 2: 16, 4: 3.
- In Part B, binder cells with 1, 2 or 3 predecessors are positive about half the time (11/22, 24/44, 46/92), then less
  often at 4 (27/64) and 5 (12/92), and never at 6 or 7. In Part A the share falls from 1 to 2 predecessors and is zero
  from 3 on.

## What this means

The post-hoc rule from #1436 holds out of sample: across 9,551 unreachable cells in two new families, none integrates.
Reachability is necessary. It is not sufficient: only 132 of 382 one-predecessor binder cells in Part A and 11 of 22 in
Part B are positive. The two guesses about how the number of predecessors shapes integration did not survive. "Crowding"
(H4) fails with four nodes: 39 positive four-node cells have 4 or 5 predecessors, so a cap of 3 is a three-node feature,
not a general one. "Rise then fall" (H5) fails with three nodes: among asymmetric party rules, states with one predecessor
integrate more often (0.3455) than states with two (0.2569). What remains is the necessary condition on the past: a triad
integrates only at a state something leads to, and its specified cause is one of those pasts.

## CI

`run.py --quick` runs the control plus four forms and takes about 3 s; `score.py` re-scores the saved CSVs in well under
a second. Both are registered in `ci/reproduce.json`. **The `--quick` form selection is for CI only**: two of the four
forms (A f=NOR h1=NOT_X h2=NOT_X_OR_Y and B g=1 pol=000) were picked because they are binding forms in the scored run, so
that the check covers positive Φ values; no hypothesis depends on it.

## Limits

Binary nodes, η = 0.1 only, random panels (1,024 of 3,840 Part A forms; 512 of 2,048 Part B forms), not exhaustive.
Part B parties only copy or invert S, so they carry no memory of their own. Negative Φ values are PyPhi's reported values on
this pin (early stop); they count as not positive. The necessary-condition result says nothing about *which* reachable
states integrate; that is open (`BACKLOG.md`).
