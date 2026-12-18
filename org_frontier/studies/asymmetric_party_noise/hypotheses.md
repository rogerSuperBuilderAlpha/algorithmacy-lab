# asymmetric_party_noise — hypotheses (fixed before computing)

**Gap.** Noise studies so far put the same noise on every party, or compare party noise with
mediator noise (`party_vs_mediator_noise`). None asks what happens when one party is much
noisier than the other, which is the usual case (a reliable platform user facing an unreliable
one).

**Form (fixed).** The canonical triad: W = 0, S = 1, C = 2; `S' = W ∧ C`, `W' = S`, `C' = S`.
Flip noise on each party's output, η_W and η_C, each from {0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4,
0.5} (64 cells). Mediator noise η_S = 0, plus a second pass of the full grid at η_S = 0.1.
`p = (1 − 2η)·rule + η` per node.

**Readings.** Exact IIT-4.0. Whole Φ = largest `sia` Φ over reachable states; core = maximal
complex with the largest Φ over reachable states.

**Control.** C1: η_W = η_C = η_S = 0 gives whole Φ 2.0, core W+S+C (atlas A22, ±1e-6).

## H1 — mirror
Φ(η_W, η_C) = Φ(η_C, η_W) (±1e-9), whole and core, at both η_S.

## H2 — a pure-noise party breaks the whole
If η_W = 0.5 or η_C = 0.5, whole Φ = 0 (< 1e-9).

## H3 — spread noise is better than piled noise
On the lines η_W + η_C = 0.2 and = 0.4 (cells in the grid), whole Φ is largest at the equal
split, at η_S = 0.

## H4 — more noise never helps
Holding one party's noise fixed, whole Φ does not rise (beyond 1e-9) as the other party's
noise rises, at η_S = 0.

## H5 — the core drops the noisy party
At (η_W, η_C) = (0, 0.4) and η_S = 0, the core is W+S (the noisy party C is left out).

## Prediction
H1–H5 hold.
