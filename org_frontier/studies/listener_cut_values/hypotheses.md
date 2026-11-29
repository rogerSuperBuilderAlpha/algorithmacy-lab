# Hypotheses: read the cut values of each listener isolation

Fixed before any isolation partition of these systems is scored one by one. Written 2026-11-28.

## Gap

`listener_cost_derivation` explained a listener's price as the cheaper of cutting its outputs (cost 1) or its inputs (cost −log2 of the chance it stays at 1 when its inputs are fair coins), and tested only whole φ and the chosen
cut. It did not read the individual cut values that the derivation talks about. This study reads them.

## Model

For every listener E in the system, take every partition whose parts are {E} alone and everything else together (the "isolate E" partitions; they differ in which direction of E's links is cut). Score each with
`new_big_phi.evaluate_partition` and classify it from its cut matrix: outputs only (E's row cut, E's column intact), inputs only (E's column cut), or both. Record raw φ, cause value and effect value.
Systems (all-ones state, as in `listener_cost_derivation`): Sa = listeners (AND, OR, XNOR) on 7 nodes; Sb = listeners (OR3, AND, AND) plus the A-copying listener on 8 nodes (OR3 = OR(P1, A, P2)).
Control: m = 2 AND-rule listeners, whole φ 2.0; stop as written if it fails.

## Predictions

- H1: for every listener in both systems the outputs-only isolation has raw φ, cause value and effect value all equal to 1.0.
- H2: the inputs-only isolation has raw φ equal to −log2 of the stay-at-1 chance with fair-coin inputs: AND 2.0, OR 0.415037, XNOR 1.0, OR3 0.192645, copy 1.0 (to 1e-6).
- H3: the both-directions isolation has raw φ equal to the sum of the outputs-only and inputs-only values of that listener.
- H4: there is exactly one isolation partition of each of the three kinds per listener.

Which of these were visible before: the AND, OR and copy values in H1 and H2 and the sum in H3 can be seen in the post hoc tables of `a_copy_listener_cuts`; XNOR and OR3 are new.
