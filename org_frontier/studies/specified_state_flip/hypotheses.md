# specified_state_flip — hypotheses (fixed before computing)

**Question.** `cut_crossing_trace` (#1383) showed that the competing cuts of the all-off OR hubs share
one raw φ, and that this shared value jumps sign at η* (#1382). Something shared by every cut must
change at η*. The candidate is the system's specified cause or effect state, chosen by
`system_intrinsic_information` as an argmax. Does it change at η*?

**Setup.** OR2, OR3 and OR4 hubs (quota 1), independent input noise (Probe 464 `input_tpm`), all-off state.
At the two bisection ends a (Φ > 0) and b (Φ < 0) from #1382 `results/results.json` (copied as
reprs), record the specified cause and effect states and their intrinsic information II_c and II_e.
Also run `sia` at a and b.

**Control.** C1: `sia` at a and b reproduces #1382's Φ(a) and Φ(b) to 5e-7.

## H1 — a specified state changes

For every n, the specified cause state or the specified effect state at b differs from the one at a.

## H2 — it is the effect side

For every n, the effect state changes and the cause state does not. Low confidence.

## H3 — intrinsic information is continuous

For every n, |II_c(b) − II_c(a)| < 1e-4 and |II_e(b) − II_e(a)| < 1e-4. II is a maximum over states, so
it should be continuous even when the argmax state switches.

## Prediction

H1 and H3 hold; H2 is a coin flip.
