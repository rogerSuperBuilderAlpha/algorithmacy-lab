# ergodic_sparse_presence — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_complex_presence` (#1363, `NO_PRESENCE_LINK`) could not test its main claim — forms with
any major complex have more attractors than forms with none — because only 13 of 3,000 dense
self-input forms had no complex (floor 30). Its backlog item 1 asks for a family where no-complex
forms are common; item 3 asks for a second seed on its Φ–attractor-count link (0.1955, just
under 0.20). `ergodic_phi_ladder` (#1402) found the Φ–richness link is the triadic/dyadic split;
H5 checks the same on the sparse family.

## Families

**Sparse (new).** Three nodes W, S, C. Each node draws an input set uniformly from the six sets of
size 1 or 2 out of {W, S, C} (self-input allowed), then a uniformly random truth table over those
inputs, expanded to a full 3-input table. 1,500 forms from `random.Random(29)`.

**Dense replication.** The #1363 family exactly (each node a uniform 8-bit table over all three
nodes, self-input included), 1,500 forms from `random.Random(31)` (#1363 used seed 13).

This design was first written on 7 Dec 2026 (3,000 forms per family, commit `9304cd3f` on a branch
later deleted, never run to completion). It is re-registered here with 1,500 forms per family
and H5 added.

## Measures

Whole-form Φ = `classify_rules(...).max_phi` (exact PyPhi, IIT 4.0); `major_complex(rules,
("W","S","C"))` gives the core (None = no complex); attractors and basins from
`_boolean_ergo.find_attractors`; basin entropy in bits. Gate: memoryless triadic Φ = 2 with S in
core; sticky dyadic Φ = 0. Permutation p: 2,000 permutations (seed 7), one-sided.

## Hypotheses

- **H1 (sparse).** With ≥ 30 forms in each group, forms with a complex have at least 0.5 more
  attractors on average than forms without one, one-sided Mann–Whitney p < 0.05.
- **H2 (sparse).** Among forms with a complex (≥ 30 with S in and ≥ 30 with S out),
  |mean attractors S in − S out| < 0.25.
- **H3 (sparse).** Spearman ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H4 (dense, seed 31).** Spearman ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H5 (sparse).** Among triadic forms only (Φ > 1e-6, ≥ 30 forms), ρ(Φ, attractor count) < 0.20.

## Verdict rule

- `COMPLEX_PRESENCE_NOT_MEDIATOR` if H1 and H2 hold.
- `COMPLEX_PRESENCE_AND_MEDIATOR` if H1 holds and H2 fails.
- `NO_PRESENCE_LINK` if H1 fails.

H3–H5 are reported alongside and do not enter the verdict.

## Prediction

`COMPLEX_PRESENCE_NOT_MEDIATOR`; H3 holds; H4 fails; H5 holds.
