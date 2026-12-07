# zero_crossing_prediction — hypotheses (fixed before computing)

**Question.** `negative_phi_anatomy` (#1368) found that, for the 3-of-5 hub with three readings
sharing errors (k = 3), whole Φ changes sign where two straight lines in ρ cross. One line is the
uncut probability of the specified effect state, the other its probability under the cut
{P1} | rest. Extrapolating the printed values (post hoc there) puts the crossing at ρ* ≈ 0.490 for
η = 0.2 and ρ* ≈ 0.351 for η = 0.1. Does that prediction hold at ρ values it was not fitted to?

**Model (fixed).** #1367's `block_tpm` (copied verbatim), 3-of-5, k = 3.

**Grid (fixed).** η = 0.2: ρ ∈ {0.45, 0.48, 0.50, 0.53}. η = 0.1: ρ ∈ {0.31, 0.34, 0.36, 0.39}.
8 cases. Each pair straddles the predicted ρ* at distances of about 0.01 and 0.04.

**Predicted lines (from #1368, fixed here).**
- η = 0.2: uncut = 0.94208 − 0.14208 ρ; cut = 0.896 − 0.048 ρ.
- η = 0.1: uncut = 0.99144 − 0.09144 ρ; cut = 0.972 − 0.036 ρ.

**Readings.** Whole Φ = max over reachable states (`classify`). From `new_big_phi.sia` at state
000000: the effect side's `repertoire` and `partitioned_repertoire`, and the partition.

**Control.** C1: Probe 457 `gate_c1`.

## H1 — sign below the crossing

Whole Φ > PHI_EPS at every ρ below the predicted ρ* (0.45 and 0.48 at η = 0.2; 0.31 and 0.34 at
η = 0.1).

## H2 — sign above the crossing

Whole Φ < −PHI_EPS at every ρ above the predicted ρ* (0.50 and 0.53 at η = 0.2; 0.36 and 0.39 at
η = 0.1).

## H3 — the lines are exact

At state 000000, the effect `repertoire` and `partitioned_repertoire` match the predicted lines
within 1e-9 in all 8 cases.

## H4 — the same cut

The partition at state 000000 is {P1} | rest in all 8 cases.

## Prediction

H1–H4 hold. The ±0.01 points are the riskiest: Φ there is tiny, and PHI_EPS could swallow it.
