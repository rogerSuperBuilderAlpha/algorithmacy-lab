# Match patterns at four nodes: "no matching out-edge always binds" does not carry; "all matched rarely binds" does

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9, scored by
`org_frontier.tie_aware.classify_rules_ties`; "binds" means binds under some tie choice (`phi_some > 1e-9`).
Hypotheses (`hypotheses.md`) were pushed before the runner was written. Disclosures: (1) H1 and H2 came from my
own tabulation of the 64 three-node patterns by out-matches, which I read before writing predictions
(`hypotheses.md`, "Calibration"); (2) `--quick` (first 40 draws: 35 strongly connected, 25 with a node of
zero out-matches) was run once to test the script before the full run; it computes structure only and no
prediction changed.

## Setup

800 draws (seed 300) of four nodes, each reading two random others through one of the eight AND-type tables.
666 are strongly connected and were scored. An edge j -> i "matches" when j's special output equals the value
i waits for from j; a node's out-matches are its matching edges to the nodes that read it.

## Results

| | count |
|---|---:|
| strongly connected forms scored | 666 |
| binding | 345 (0.5180) |
| with a node of zero out-matches | 310 of 505 bind |
| every node has at least one out-match | 35 of 161 bind (0.2174) |
| tie-dependent | 9 (0.0135) |
| renaming control (30 forms) | 30 of 30 identical (verdict and Φ to 1e-9) |

| hypothesis | verdict |
|---|---|
| H1: at least 20 zero-out-match forms, all bind | REFUTED (505 forms, 195 do not bind) |
| H2: all-have-an-out-match binding share in [0.20, 0.60] | SUPPORTED (0.2174) |
| H3: overall binding share in [0.55, 0.85] | REFUTED (0.5180) |
| H4: at most 5% tie-dependent | SUPPORTED (1.35%) |
| H5: renaming control 30 of 30 | SUPPORTED |

## Post hoc (found after H1-H5 were scored; descriptions, not results)

From `posthoc.py` and `results/posthoc.json`:

- By the number of nodes with zero out-matches: 0 nodes: 35 bind, 126 fail; 1: 153 / 124; 2: 131 / 65; 3: 25 / 6;
  4: 1 / 0. The binding share rises from 0.2174 (none) to 0.5523 (one), 0.6684 (two), 0.8065 (three).
- By total matched edges (0 to 8): binds / fails = 1/0, 15/5, 58/21, 86/59, 101/94, 46/83, 24/51, 11/8, 3/0.
  The share dips in the middle (5 or 6 matched edges bind in 0.3566 and 0.3200) and recovers at 7 and 8, the
  same dip-in-the-middle shape the three-node table had (3 or 4 of 6 matched edges fail).

## What it means

At three nodes, every pattern with a node whose output matches nobody bound. That was a statement about
37 patterns of one complete family; at four nodes it is only a tendency: more nodes with no out-match means
more binding, but not always. What survives is the other side: when every node feeds some reader the way
that reader waits for it, binding is rare (35 of 161), and the share moves with the number of non-matching
nodes. The three-node "patterns determine the verdict" fact came from renaming symmetry (all forms with the
same six bits are renamings of each other); at four nodes the reads graph also varies, and this study did not
test whether graph plus match bits fix the verdict.

## Limits

One random sample of 800 draws, one seed; not an exhaustive census of four-node all-AND forms (331,776
forms); AND-type nodes only; no test of whether (reads graph, match bits) determines the verdict.

## Reproduce

```sh
python org_frontier/studies/match_pattern_four_nodes/run.py --quick
python org_frontier/studies/match_pattern_four_nodes/run.py --write
python org_frontier/studies/match_pattern_four_nodes/posthoc.py
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by the script or stored in `results/results.json` and `results/posthoc.json`. No human
review is claimed.
