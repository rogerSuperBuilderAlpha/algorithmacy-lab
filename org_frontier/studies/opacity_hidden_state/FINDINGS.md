# Does hidden state inside the intermediary pull the main complex into it?

The full system holds more Φ than the visible triad in **212/240** opaque forms in both families. With memory the main complex holds the hidden node and drops a party in **94/232** forms (H3 supported); with a hidden processing step in **31/238** (refuted). The median test for a drop in visible Φ is refuted (both medians 0).

Hypotheses: `hypotheses.md` (pushed as commit 0a567444 before any script). Runs: `results/family_M.txt`
(208 s), `results/family_R.txt` (160 s), scored by `score.py` into `results/score_output.txt`. All 256
rules of each family were run; no cap was needed.

## Setup

Four nodes: worker W, the intermediary's visible part S, counterpart C, and a hidden node H inside the
intermediary. W and C copy S. S' = t(W, C, H) for every 3-input table t (256). Family M: H holds S's
previous output (memory). Family R: H' = W AND C (a hidden processing step). 16 rules ignore H
(transparent); 240 use it (opaque). Visible Φ = IIT 4.0 Φ (`new_big_phi.sia`) of {W, S, C} with H fixed
at its current state as a background condition. Full Φ = the largest Φ over all 15 node subsets (the
major complex). Form level = maximum over the 16 states.

## Results

| | M (memory) | R (hidden stage) |
|---|---|---|
| H1 gate, transparent = 3-node triad | 16/16 | 16/16 |
| median visible Φ, transparent / opaque | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| mean visible Φ, transparent / opaque | 0.562500 / 0.154193 | 0.562500 / 0.341746 |
| opaque rules with visible Φ > 0 | 92/240 | 116/240 |
| main complex holds H and drops a party | 94/232 (0.4052) | 31/238 (0.1303) |
| main complex is the intermediary alone (SH) | 42/232 | 0/238 |
| full Φ > visible Φ | 212/240 (0.8833) | 212/240 (0.8833) |
| full Φ < visible Φ | 0/240 | 0/240 |

Main complex sets among opaque rules with nonzero Φ. M: WS 48, SC 46, SH 42, SCH 26, WSH 26, WSCH 24,
WSC 20. R: WS 110, SC 80, WSH 27, WSC 15, SCH 4, WSCH 2.

## Verdicts

- **H1 SUPPORTED** in both families: with the hidden node ignored, the visible triad's Φ equals the plain
  three-node triad at every reachable state.
- **H2 REFUTED** as written in both families: both medians are 0, so the median test cannot show a drop.
  The means do fall (M 0.5625 to 0.1542, R 0.5625 to 0.3417), and a larger share of opaque rules than
  transparent rules have any visible Φ at all (M 92/240 = 0.383 and R 116/240 = 0.483 against 6/16 = 0.375).
  The pre-registered test failed; the mean drop is a post-hoc description, not a confirmed result.
- **H3 SUPPORTED for memory, REFUTED for the hidden stage.** With memory, 40.5% of opaque forms put the
  main complex on a set that holds H and leaves out a party, and in 42 forms it is the intermediary alone.
  With a hidden processing step, only 13.0% do, and never the intermediary alone; the complex there
  usually shrinks to one party and the visible intermediary (WS or SC).
- **H4 SUPPORTED** in both: in 212 of 240 opaque forms the full system holds more Φ than the visible
  triad, and in none does it hold less.

## Scope

One hidden node, one strict-star wiring, deterministic rules, form level as max over states. The 16
transparent rules are a small comparison group. Not checked: noisy rules, more hidden nodes, or the
state-by-state picture instead of the maximum.
