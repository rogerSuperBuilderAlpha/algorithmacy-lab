# Does the learner-to-mediator rule explain other quota pairs?

Fixed before this study's computation (Nov 28, 2026).

## Gap

`quota_equality_cause` explained why quota (3,2) gives the same Φ as (3,1): the cut PyPhi picks never cuts the connection L → S, which is the only place the second quota can matter
(when the state has L = 0 the mediator S uses the first quota). Its backlog item 1 asks whether the same rule explains (2,1) versus (2,2), (2,3), and the equal pairs.

## What I did before writing this (disclosure, not blind)

From `quota_equality_cause` I know the results for the (3,x) and (1,x) cells (not new). I printed PyPhi's connectivity matrix for the "or" model at r = 0.1, e = 0.1 for the pairs (2,1), (2,2), (2,3), (1,1), (3,3): L → S is a real edge for (2,1) and (2,3)
and **not** an edge for the equal pairs (2,2), (1,1), (3,3) (S never looks at L's value). I have not run PyPhi's `sia` or any partition for the new pairs, and I have not looked at the stored whole Φ of (2,2), (2,3) or (1,1).

## Model

Exactly the `noisy_readers` model (S, P1–P3, latch learner L; r = 0.1; "and" and "or" readers; reading flip e ∈ {0.0, 0.1, 0.5, 0.9}), code imported from `noisy_readers.run` and
`quota_equality_cause.run`. Two groups, each with a base pair and the other pairs evaluated at the base pair's best state (the state with the largest stored full-group φ, as in `quota_equality_cause`):
- Group C: base (2,1); others (2,2) and (2,3). The equal pair is (2,2).
- Group D: base (1,2); others (1,1) and (1,3). The equal pair is (1,1).
For every cell, PyPhi's `sia` and the φ of every one of the 1,061 partitions are computed for all three pairs. Cells whose base pair has no positive state, or where the state is unreachable for another pair, are skipped and counted.

Controls (a gate; the run stops as written otherwise): `sia` of the base pair at its stored best state reproduces the stored full-group φ in every analysed cell (1e-9).

## Outcomes (1e-12 for "equal" partition φ, 1e-9 for whole φ)

"L = 0 cells" are cells whose best state has L = 0.

- H1 (fresh): in the L = 0 cells of group C, the base and (2,3) full-group φ are equal exactly when neither picked cut cuts L → S (equal ⇒ neither cuts; different ⇒ at least one cuts).
- H2 (fresh): in the L = 0 cells of both groups, every partition that does not cut L → S has the same φ for all three pairs.
- H3 (fresh): for each equal pair ((2,2) and (1,1)), any two partitions whose cut matrices differ only in the L → S entry have identical φ, in every analysed cell.
- H4 (fresh, risky): for the equal pairs, the picked cut cuts L → S (the entry [L][S] is 1) in every analysed cell. Reason: that entry is not a real edge, so it only adds to the cut-matrix size, which lowers the normalised φ.

Scored as stated; if there are no L = 0 cells in a group the H1/H2 clause for that group is reported as not testable. A refuted outcome is reported as refuted. Post-hoc findings are labelled.
