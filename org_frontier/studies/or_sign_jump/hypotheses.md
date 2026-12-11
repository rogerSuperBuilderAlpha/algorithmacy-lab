# or_sign_jump — hypotheses (fixed before computing)

**Question.** In `or_state_switch` (#1381), the all-off state's whole Φ of a symmetric OR hub jumped
from positive to negative between neighbouring grid points: OR2 between η 0.40 and 0.45, OR3 between
0.34 and 0.36, OR4 between 0.32 and 0.34. Is it a true jump, which cut causes it, and is it the
`sia` early stop found in #1372?

**Setup.** Symmetric OR hubs (quota 1), independent input noise (Probe 464 `input_tpm`), state all-off,
exact `new_big_phi.sia`. Bisect each bracket on the sign of Φ for 20 steps (final width below 5e-8).
At the two final ends a (Φ > 0) and b (Φ < 0), record the reported partition. At b, also score every
system partition with `evaluate_partition` and take PyPhi's key (min normalized φ, then max raw φ,
tie 1e-12).

**Control.** C1: the bracket ends reproduce #1381 (OR3 0.345459 at 0.34 and −0.181471 at 0.36; ±5e-7).

## H1 — true jump

For every n, Φ(a) > 0.2 and Φ(b) < −0.1.

## H2 — the cut changes

For every n, the reported partition at a differs from the one at b.

## H3 — not an early-stop artefact

For every n, the full-search minimum normalized φ at b equals the reported one (within 1e-12), as in #1372.

## H4 — the jump points follow a pattern

η*(n) · (n + 1) is the same for n = 2, 3 and 4 to within 0.02. Low confidence: the grid gives
roughly 1.27, 1.40 and 1.65, so this probably fails.

## Prediction

H1–H3 hold; H4 fails.
