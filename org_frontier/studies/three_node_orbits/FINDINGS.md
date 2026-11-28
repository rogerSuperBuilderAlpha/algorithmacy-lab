# In the three-node family the verdict is a property of structure: 112 orbits, one verdict each

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9, scored by
`org_frontier.tie_aware.classify_rules_ties` (default, under every tie choice, under some tie choice). The
hypotheses file names `org_frontier/classifier/classifier.py`, where the option was first committed; it was
moved to `org_frontier/tie_aware/` because an edit under `classifier/` triggers the full CI reproduce set.
Hypotheses were pushed before computation (`hypotheses.md`, first commit on this branch). Controls: the family
reproduces `tie_audit`'s 2,288 binding forms under the default, and the instrument controls pass.

## Setup

Family: W' = f(S, C), S' = h(W, C), C' = g(W, S), each a two-input Boolean function (16^3 = 4,096 forms; the
strict-mediation slice of 256 is inside it). Symmetry group: the 6 relabelings of the three nodes times the 8
ways of renaming each node's two values, 48 maps, which send the family to itself. The reads graph has an
edge j → i when node i's rule depends on node j.

## Results

| | count |
|---|---:|
| orbits under the 48 symmetries | 112 (sizes 2, 6, 8, 12, 16, 24, 48) |
| orbits where some / every verdict or Φ (1e-6) differs between members | 0 |
| forms binding under the default / under some tie choice / under every tie choice | 2,288 / 2,288 / 2,288 |
| tie-dependent forms; forms whose Φ moves with the tie choice | 0; 0 |
| strongly connected reads graphs | 2,576 |
| binding forms whose reads graph is not strongly connected | 0 |
| strongly connected forms that do not bind | 288 |
| orbits that bind | 61 of 112 (51 do not: 44 not strongly connected, 7 strongly connected) |
| distinct max-Φ values among binders | 7: 0.415037, 0.5, 0.830075, 1.0, 1.5, 2.0, 6.0 |

Binding orbits by value: 0.830075 in 21 orbits, 0.415037 in 19, 2.0 in 15, 1.0 in 2, 1.5 in 2, 6.0 in 1,
0.5 in 1.

| hypothesis | verdict |
|---|---|
| H1: 112 orbits, sizes 2, 6, 8, 12, 16, 24, 48 | SUPPORTED |
| H2: verdict and Φ constant on every orbit under some and every | SUPPORTED (0 disagreements) |
| H3: binding needs a strongly connected reads graph; 288 strongly connected non-binders | SUPPORTED |
| H4: 0 tie-dependent forms, 2,288 binders, phi_some = phi_every everywhere | SUPPORTED |
| H5: 3 to 12 distinct binding Φ values | SUPPORTED (7) |

## Post hoc (found after H1-H5 were scored; hypotheses for a new sample, not results here)

From `posthoc.py` and `results.json`:

- The 288 strongly connected non-binders form 7 orbits (sizes 24, 24, 48, 48, 48, 48, 48). Classing each
  node's rule as constant, one-input, AND-type (AND/OR/NAND/NOR and their negated-input variants) or
  XOR-type: none of the 288 has an XOR-type node. All 992 strongly connected forms with at least one
  XOR-type node bind. The non-binders are 144 of the 512 forms with three AND-type nodes, 96 of the 768 with
  two AND-type and one one-input node, and 48 of the 288 with one AND-type and two one-input nodes. All 16
  strongly connected forms of three one-input nodes (the two directed 3-cycles with any polarity) bind.
- Among the 512 forms with three AND-type nodes, six yes/no values per form (does node j's special output
  match what node i's rule waits for from j, for the six reads) survive every renaming of values, and they
  fix the verdict: the 512 forms fall in 64 patterns with 0 patterns of mixed verdicts; 46 patterns bind, 18
  never do. Patterns with 0, 1, 2, 5 or 6 matching edges always bind; the 18 non-binding patterns all have 3
  or 4 matching edges (6 of 20 with 3, 12 of 15 with 4). Φ by pattern: 0.830075 (43 patterns), 0.415037 (2),
  6.0 (1, all six matching).

## What it means

For the 4,096 three-node forms, verdicts and values depend only on structure: forms related by relabeling
nodes or renaming a node's two values always agree once PyPhi's tie choice is counted (and in this family no
tie choice ever matters). A reads graph that is not strongly connected never binds, and strong
connectivity is not enough: 288 forms, all built from AND-type and one-input nodes, still factor. The
alignment-symmetry rule of `lockstep_symmetry` does not obviously extend as stated, since here nodes can
read each other; the post-hoc match-pattern table is a candidate replacement, untested outside this family.

## Limits

Three nodes, deterministic Boolean rules. The post-hoc statements are descriptions of one enumerated family;
none has been tested on forms outside it. The match-pattern account covers only the 512 all-AND forms.

## Reproduce

```sh
python org_frontier/studies/three_node_orbits/run.py --quick
python org_frontier/studies/three_node_orbits/run.py --write
python org_frontier/studies/three_node_orbits/posthoc.py
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by the scripts or stored in `results/`. No human review is claimed.
