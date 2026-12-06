# Holdout test: two three-node findings on fresh four- and five-node forms

Fixed before this study's computation.

## Gap

`three_node_orbits` (BACKLOG item 1) found on all 4,096 three-node forms that (a) no form binds unless its
reads graph is strongly connected, and, post hoc, (b) every strongly connected form with at least one
parity (XOR/XNOR) node binds (992 of 992), while only 1,296 of the 1,584 strongly connected forms without one
do. Post-hoc statements are hypotheses, not results. This study tests them on forms the lab has not scored.

## Calibration (disclosed, not the test set)

Before writing predictions I read the existing `tie_aware_panels` results for the *old* panels (n = 4 seed
40, n = 5 seed 50), which are not the test sample. In them, 0 of 600 (n = 4) and 0 of 371 (n = 5) forms with
a non-strongly-connected reads graph bind under some tie choice. Among strongly connected forms with a
parity node: 180 of 194 bind at n = 4 and 58 of 71 at n = 5; without one: 120 of 206 and 29 of 58. So (b)
is already known to fail at n = 4 and n = 5 in the old panels; this study asks whether the pattern
(parity helps, but does not guarantee) and the necessity of strong connectivity replicate.

## Test samples

Same sampler as `holistic_residual_n4_unconstrained` / `holistic_residual_n5_unconstrained` (each node reads
two random others through a random two-input table): n = 4, N = 600, seed 280; n = 5, N = 300, seed 281.
Scored with `classify_rules_ties` (threshold 1e-9, binds = under some tie choice). A node is "parity" if it
reads exactly two others and its table is XOR or XNOR; the reads graph is the connectivity matrix.

## Predictions

- H1: necessity replicates. No form with a non-strongly-connected reads graph binds under some tie choice,
  at n = 4 or n = 5: 0 exceptions in 600 + 300.
- H2: parity is not sufficient. At n = 4, at least one strongly connected form with a parity node does not
  bind under some tie choice (three-node law (b) refuted at n = 4).
- H3: parity helps. Strongly connected, binding share with a parity node vs without:
  n = 4: with in [0.85, 0.97], without in [0.45, 0.70];
  n = 5: with in [0.70, 0.92], without in [0.35, 0.65].
  The with-parity share exceeds the without-parity share at both sizes.
- H4: overall binding share among strongly connected forms: n = 4 in [0.65, 0.85]; n = 5 in [0.55, 0.80].
- H5: among strongly connected forms, fewer than 5% are tie-dependent (bind under some tie choice but not
  under every one), at each size.
