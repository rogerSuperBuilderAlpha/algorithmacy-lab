# or_state_switch — hypotheses (fixed before computing)

**Question.** In `or_size_fraction` (#1380), OR3's whole Φ fell from 0.368922 at η = 1/3 to
0.026429 at η = 0.36, and its max-φ state moved from all-off (0000) to 0111. At every other point
in #1375, #1379 and #1380 the max state was all-off. When does the all-off state lose, and is the
drop sudden?

**Setup.** Symmetric OR hubs (quota 1), independent input noise (Probe 464 `input_tpm`), exact
`new_big_phi.sia` over every reachable state. For each (n, η) we record Φ of the all-off state,
the max over states, and the argmax state.

**Grid (fixed).** n = 2, 3, 4; η = 0.30, 0.32, 0.34, 0.36, 0.38, 0.40, 0.45.

**Control.** C1: OR3 at η = 0.30 gives 0.499504 and OR2 at 0.36 gives 0.291753 (±5e-7), as in #1380.

## H1 — OR2 keeps all-off

For n = 2 the argmax is all-off at every grid η.

## H2 — OR3 all-off collapses between 1/3 and 0.36

For n = 3, all-off Φ at η = 0.34 is below 0.1, and at η = 0.32 it is above 0.3.

## H3 — OR4 collapses earlier

For n = 4, all-off Φ is below 0.1 at every grid η ≥ 0.30 (guess: the collapse point falls as n grows,
near η = 1/n or below).

## H4 — max Φ is not monotone for n = 3

For n = 3, the max over states is lower at η = 0.36 than at η = 0.40 (a non-all-off state recovers).
Low confidence.

## Prediction

H1–H3 hold; H4 is a coin flip.
