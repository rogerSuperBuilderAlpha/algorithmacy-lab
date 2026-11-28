# Do the three-node "match pattern" findings carry over to four AND-type nodes?

Fixed before any computation of Φ in this study.

## Gap

`three_node_orbits` described, post hoc, the 512 three-node forms made only of AND-type nodes (a node waits
for one specific pair of inputs and outputs one value then, the other value otherwise). For each of the six
reads j -> i, the "match bit" says whether j's special output equals the value i waits for from j. Verdicts
fall in 64 patterns (46 bind, 18 never do), and renaming a node's two values leaves every match bit
unchanged. `holdout_connectivity_parity` BACKLOG item 2 and `three_node_orbits` BACKLOG item 2 ask whether
this carries to four AND-type nodes. Nothing here is a result of the earlier study: it is a post-hoc table.

## Calibration (disclosed)

Before writing predictions I re-read `three_node_orbits/results/posthoc.json` and tabulated the 64
patterns by each node's number of matching out-edges (my own tabulation, not printed by that study's
script). At n = 3: every pattern in which some node has no matching out-edge binds (37 of 37); of the 27
patterns in which every node has at least one matching out-edge, 18 never bind and 9 bind. The H1 and H2 below
are those two statements carried to n = 4; they were found by reading the n = 3 data, so they are the
hypotheses being tested, not established facts. I did not look at any four-node form.

## Test sample

Forms of four AND-type nodes: each node reads two of the other three, chosen at random, through one of the
eight AND-type two-input tables (a truth table with exactly one or exactly three 1s), chosen at random.
N = 800 draws, seed 300 (`numpy.random.default_rng`). Strongly connected = every node reaches every other
in the reads graph. An edge j -> i "matches" when j's special output (the odd-one-out value of j's table)
equals the value that i's table waits for from j. A node's "out-matches" = number of readers i of j for
which j -> i matches. Scored with `classify_rules_ties` (binds = under some tie choice, threshold 1e-9).
Only strongly connected forms are scored (non-strongly-connected forms cannot bind, established at n = 4 in
`holdout_connectivity_parity`).

## Predictions

- H1: among strongly connected forms with at least one node whose out-matches = 0: at least 20 such forms
  occur, and every one of them binds (0 exceptions).
- H2: among strongly connected forms in which every node has at least one out-match, the binding share is in
  [0.20, 0.60] (n = 3 pattern share: 9/27 = 0.33).
- H3: the binding share over all strongly connected forms is in [0.55, 0.85].
- H4: at most 5% of the scored forms are tie-dependent (bind under some but not every tie choice).
- H5: renaming control. For the first 30 scored forms, swapping the two values of a randomly chosen subset
  of nodes (all of one node's values: its output and every reader's expectation of it) leaves the verdict
  and Φ (to 1e-9) unchanged in 30 of 30.

A refuted H1 means the zero-out-match statement is a feature of the three-node family and is reported as
such; a refuted H2 would say the n = 3 balance is not a stable fraction.
