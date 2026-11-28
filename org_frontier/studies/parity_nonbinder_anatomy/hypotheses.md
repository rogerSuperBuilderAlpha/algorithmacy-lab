# Why do 27 strongly connected parity forms not bind? Anatomy of the non-binders

Fixed before any computation in this study.

## Gap

`holdout_connectivity_parity` (BACKLOG item 1) scored 900 fresh random forms. Among strongly connected forms
with a parity (XOR/XNOR) node, 12 of 105 at n = 4 and 15 of 52 at n = 5 did not bind under any tie choice
(`results.json`, `parity_non_binders`). The three-node pattern "parity always binds" therefore fails; nobody
has looked at what the 27 failures have in common.

## What I have and have not seen

I have read only the counts above (12, 15, and the binding shares in that study's FINDINGS). I have not opened
the reads graphs, tables or reachable states of any of the 27. This study reuses the stored scores from that
study's `results.json` (no new Φ computation); only structure is computed here, from the same seeds
(n = 4: seed 280, 600 forms; n = 5: seed 281, 300 forms). The comparison group is the strongly connected
parity forms that do bind (93 at n = 4, 37 at n = 5).

## Features (all computed from the form's rules; defined here before computing)

- `frozen`: some node has the same value in every reachable state (a reachable state is one with at least one
  predecessor, the classifier's own definition).
- `n_reach`: number of reachable states.
- `n_parity`: number of nodes that read exactly two others through XOR or XNOR.
- `one_input`: some node depends on exactly one other node (a copy or a negation).
- `n_edges`: number of 1s in the connectivity matrix.

## Predictions

- H1: frozen nodes mark the failures. At least 20 of the 27 non-binders have a frozen node, and at most 19 of
  the 130 binders do (at most 15%).
- H2: failures have fewer reachable states. At each size the median `n_reach` of the non-binders is at least 2
  below the median of the binders.
- H3: failures have fewer parity nodes. Pooled over both sizes, the share of non-binders with exactly one
  parity node is higher than the share among binders.
- H4: failures lean on copy/negate nodes. Pooled, the share with a `one_input` node is at least 0.15 higher
  among non-binders than among binders.
- H5: structure alone nearly sorts them. The best single yes/no feature from the battery {`frozen`,
  `n_parity` = 1, `one_input`, `n_reach` <= t for any t, `n_edges` <= t for any t} sorts the 157 parity forms
  (non-binder vs binder) with accuracy at least 0.90. The always-say-"binds" baseline is 130/157 = 0.828.
  (Scanning t is a small amount of fitting; it is reported as such.)

A refuted H5 means whatever separates the failures is not in this battery; the study then says so and stops
there rather than inventing a post-hoc rule.
