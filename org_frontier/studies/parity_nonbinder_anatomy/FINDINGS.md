# Parity non-binders: structure does not sort them; the parity-node count is the only lead

Scores come from `holdout_connectivity_parity/results/results.json` (Φ by exact IIT 4.0, PyPhi pin
`b78d0e342`, binds = `phi_some > 1e-9`); this study adds structure only. Population: the strongly connected
forms with at least one parity node, 105 at n = 4 and 52 at n = 5, 157 in all: 27 do not bind, 130 do.
Hypotheses (`hypotheses.md`) were pushed before the script was run. Disclosure: before writing them I had read
only counts (12, 15 and the binding shares), not any form's structure; the script was run in full once, with
no quick or calibration run.

## Results

| prediction | what the run gave | verdict |
|---|---|---|
| H1: at least 20 of 27 non-binders have a frozen node, at most 19 of 130 binders | 0 of 27 and 0 of 130 | REFUTED |
| H2: median reachable states at least 2 lower for non-binders at each size | n = 4: 10 vs 10; n = 5: 14 vs 17 | REFUTED (n = 4 gap is 0) |
| H3: share with exactly one parity node higher for non-binders | 25/27 = 0.9259 vs 83/130 = 0.6385 | SUPPORTED |
| H4: share with a one-input node at least 0.15 higher for non-binders | 0.6667 vs 0.5769, difference 0.0897 | REFUTED |
| H5: best single feature sorts the 157 parity forms with accuracy at least 0.90 | best 0.8280 = baseline 130/157 | REFUTED |

"Frozen" cannot sort anything here: in these samples no strongly connected parity form has a node with a
constant value over its reachable states. The H5 scan covered `frozen`, `n_parity` = 1, `one_input`,
`n_reach` <= t for t = 1..32 and `n_edges` <= t for t = 1..20, in both polarities; no member beat the baseline.
Per the plan in `hypotheses.md`, no post-hoc rule was fitted to the battery.

## Post-hoc, descriptive only (not predicted, not tested)

The only feature that moved was the parity-node count, so I tabulated it (`results.json`, `post_hoc`):

| parity nodes | n = 4 binds / fails | n = 5 binds / fails |
|---|---:|---:|
| 1 | 60 / 12 | 23 / 13 |
| 2 | 28 / 0 | 10 / 2 |
| 3 | 5 / 0 | 4 / 0 |

Forms with two or more parity nodes: 49, of which 2 fail to bind (both at n = 5). "Non-binder iff exactly one
parity node" is a poor classifier (accuracy 0.4586) because most single-parity forms bind; the pattern runs the
other way: a second parity node almost always rescues the form. This is a description of 157 forms, found after
the fact, and needs a fresh sample before it is a result.

## What it means

The 27 failures are not forms with a stuck node, a short list of reachable states, or a leaning on copy and
negate nodes. In this battery, the one thing they share is having a single parity node. That tells us where to
look, not why.

## Limits

157 forms from two seeds; five features chosen by me; one reading of "structure" (reads graph, node types,
reachable states), not the contents of the non-parity nodes' tables, which this study never examines.

## Reproduce

```sh
python org_frontier/studies/parity_nonbinder_anatomy/run.py
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by the script or stored in `results/results.json`. No human review is claimed.
