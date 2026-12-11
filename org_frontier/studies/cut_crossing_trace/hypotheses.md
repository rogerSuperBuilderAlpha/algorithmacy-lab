# cut_crossing_trace — hypotheses (fixed before computing)

**Question.** `or_sign_jump` (#1382) found that the all-off Φ of symmetric OR hubs jumps from positive
to negative at η* (OR3 0.357989, OR4 0.320830). The reported cut changes from "every node apart" (A)
to "hub alone against all parties" (B). We inferred, but did not show, that each cut's own φ is
smooth across η* and only the choice between them jumps. This study traces both cuts.

**Setup.** OR3 and OR4 hubs (quota 1), independent input noise (Probe 464 `input_tpm`), all-off state.
For each η we score cuts A and B with `evaluate_partition` and run `new_big_phi.sia`. The cuts are
matched by their full printed form from #1382.

**Grid (fixed).** OR3: η = 0.30 to 0.40, step 0.005. OR4: η = 0.28 to 0.36, step 0.005.

**Control.** C1: `sia` gives 0.345459 for OR3 at η = 0.34 and 0.379397 for OR4 at η = 0.32 (±5e-7, #1381).

## H1 — each cut is smooth

For both cuts and both hubs, raw φ changes by less than 0.02 between neighbouring grid points.

## H2 — B's normalized φ crosses zero at η*

For each hub, B's normalized φ is positive at the last grid point below η* and negative at the first
one above it.

## H3 — sia is always one of the two

At every grid point, `sia`'s Φ equals A's raw φ below η* and B's raw φ above η* (within 1e-9).

## H4 — B is the larger cut before the flip

At the lowest grid η, B's raw φ is greater than A's. Low confidence.

## Prediction

H1–H3 hold; H4 is a guess.
