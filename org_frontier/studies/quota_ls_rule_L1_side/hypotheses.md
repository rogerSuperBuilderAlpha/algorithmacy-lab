# The learner-to-mediator rule when the learner is on

Fixed before this study's computation (Nov 28, 2026).

## Gap

`quota_equality_cause` and `quota_ls_rule_other_pairs` only looked at states with the learner L off, where the mediator S uses the first quota and the second quota can matter only if a cut turns L into a coin (cuts L → S).
Both backlogs ask about the L = 1 side: when L is on, S uses the second quota, so the second quota should matter even for partitions that do not cut L → S.

## What I did before writing this (disclosure, not blind)

I read the stored `other_quota_pairs` states: for (2,1), (2,3), (3,1), (3,2) at r = 0.1 no cell has a state with L = 1 and positive full-group φ (so full-group φ is 0 at every L = 1 state; that part is known).
I have not computed any partition at an L = 1 state, for any pair.

## Model

Exactly the `noisy_readers` model (S, P1–P3, latch learner L; r = 0.1), code from `quota_equality_cause.run` and `quota_ls_rule_other_pairs.run`. Cells: "and" and "or" readers × e = 0.0 and 0.5 (4 cells).
In each cell the state is the first reachable state with L = 1 in the stored (2,1) row's list ordered by the stored `top` value (ties by list order), required reachable for all six pairs (2,1), (2,3), (3,1), (3,2), (1,2), (2,2).
For each pair, PyPhi's `sia` and the φ of all 1,061 partitions at that state are computed. Cells with no state reachable for all pairs are skipped and counted.

Controls (a gate; the run stops as written otherwise): at the L = 0 best state of (2,1) in "or" e = 0.0 (state 01110) `sia` gives the stored full-group φ 0.022785 (1e-6) — checks the harness.

## Outcomes (1e-12 for "equal" partition φ, 1e-9 for whole φ)

"No-LS partitions" are the 323 of 1,061 that do not cut L → S.

- H1 (fresh): for (2,1) vs (2,3) and for (3,1) vs (3,2) (same first quota, different second quota), in every analysed cell at least one no-LS partition has a different φ.
- H2 (fresh, risky): for (2,1) vs (3,1) (same second quota, different first quota), in every analysed cell all no-LS partitions have the same φ. (At L = 1 the effect side only uses the second quota; the cause side may still see L = 0 pasts, so this can fail.)
- H3 (partly known): full-group φ from `sia` is at most 1e-9 for all six pairs in every analysed cell.

Scored as stated. A refuted outcome is reported as refuted. Post-hoc findings are labelled.
