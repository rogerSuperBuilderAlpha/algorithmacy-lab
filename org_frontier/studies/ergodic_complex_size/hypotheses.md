# ergodic_complex_size — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_sparse_presence` (PR #1431) found, on a sparse three-node family with self-input, that
forms with any major complex have 0.7211 more attractors than forms with none, and that the
mediator's place in the complex barely matters (0.0740). Its backlog item 2 asks whether the
complex's **size** matters: is it having *any* complex, or having a *bigger* one?

## Family

The #1431 sparse family on a fresh seed: each of W, S, C draws an input set uniformly from the six
sets of size 1 or 2 out of {W, S, C} (self-input allowed), then a uniformly random truth table over
those inputs, expanded to a full 3-input table. 1,500 forms from `random.Random(41)` (#1431 used 29).

## Measures

`major_complex(rules, ("W","S","C"))` gives the core (None = no complex); complex size = number of
nodes in it (1, 2 or 3). Whole-form Φ = `classify_rules(...).max_phi` (exact PyPhi, IIT 4.0).
Attractors from `_boolean_ergo.find_attractors`. Gate: memoryless triadic Φ = 2 with core WSC;
sticky dyadic Φ = 0. Group tests need ≥ 30 forms per group; one-sided Mann–Whitney.

## Hypotheses

- **H1 (replication).** Forms with a complex have ≥ 0.5 more mean attractors than forms with none, p < 0.05.
- **H2 (any complex).** Forms whose complex has 2 nodes have ≥ 0.5 more mean attractors than
  forms with no complex, p < 0.05.
- **H3 (size).** Forms whose complex has 3 nodes have ≥ 0.25 more mean attractors than forms whose
  complex has 2 nodes, p < 0.05.
- **H4 (size, descriptive bar).** |mean attractors (3-node) − mean attractors (2-node)| <
  0.5 × (mean attractors (2-node) − mean attractors (none)): the step from none to a pair is at
  least twice the step from a pair to all three.

## Verdict rule

- `ANY_COMPLEX_NOT_SIZE` if H2 holds and H3 fails.
- `SIZE_ALSO_MATTERS` if H2 and H3 hold.
- `PAIR_NOT_ENOUGH` if H2 fails.
- `UNTESTABLE` if any group needed for H2 or H3 has < 30 forms.

## Prediction

`ANY_COMPLEX_NOT_SIZE`; H1 holds, H4 holds.
