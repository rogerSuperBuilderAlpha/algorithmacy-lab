# listening_vs_speaking_noise — hypotheses (fixed before computing)

**Gap.** Every noise study on the canonical triad so far puts noise on a node's output: a party
copies the mediator wrongly, or the mediator outputs wrongly. In a platform the mediator can also
*mishear* a party — read its signal wrongly — while the party itself is reliable. That is noise on
one directed link (party → mediator), not on a node. `asymmetric_party_noise` (PR #1419) found an
equal-noise ridge for output noise; this study asks whether listening noise behaves like speaking
noise, and whether the ridge survives when the two parties suffer different *kinds* of noise.

**Form (fixed).** Canonical AND triad: W = 0, S = 1, C = 2; `S' = W̃ ∧ C̃`, `W' = S`,
`C' = S`, where W̃ is W's state as the mediator reads it (flipped with probability u_W) and C̃
likewise with u_C. Party output ("speaking") noise d_W, d_C flips the party's copy of S:
`P(W' = 1) = (1 − 2d_W)·S + d_W`. Since each party reads only S, d_W is also the S → W link noise.
So u is noise on party → mediator ("the mediator mishears"), d is noise on mediator → party
("the party mis-copies").

**Grids.** Levels L = {0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5}; 64 cells each, 192 in all.
- A: (u_W, u_C) — the mediator mishears both parties, unequally.
- B: (u_W, d_C) — the mediator mishears W; C mis-copies.
- C: (u_W, d_W) — both kinds on the same party, W.

**Readings.** Exact IIT-4.0 (PyPhi pin b78d0e342). Whole Φ = largest `sia` Φ over reachable
states; core = maximal complex with the largest Φ over reachable states.

**Controls.** C1: (0, 0) whole Φ 2.000000, core W+S+C. C2: grid B with u_W = 0 reproduces #1419's
output-noise row: d_C = 0.05 → 0.879699, d_C = 0.1 → 0.763197 (±1e-6). The run stops if either
fails.

## H1 — mirror
In grid A, Φ(u_W, u_C) = Φ(u_C, u_W) (±1e-9), whole and core.

## H2 — a pure-noise link breaks the whole
Any cell (any grid) with u_W = 0.5, u_C = 0.5 or d = 0.5 has whole Φ 0 (< 1e-9).

## H3 — mishearing is cheaper than mis-copying
For every level x ∈ {0.05, 0.1, 0.15, 0.2, 0.3, 0.4}, whole Φ with only u_W = x is larger than with
only d_W = x (grid C edges).

## H4 — the ridge holds for listening noise
In grid A, for each row u_W ∈ {0.05, …, 0.4}, the largest whole Φ over u_C (< 0.5) is at
u_C = u_W (ties within 1e-9 count).

## H5 — the ridge is about matched *levels*, whatever the kind
In grid B, for each row u_W ∈ {0.05, …, 0.4}, the largest whole Φ over d_C (< 0.5) is at
d_C = u_W. **We expect this to fail**: if H3 holds the two kinds have different costs, so the peak
should sit off the diagonal.

## H6 — two noises on one party never help
In grid C, holding one noise fixed, whole Φ does not rise (beyond 1e-9) as the other rises.

## Prediction
H1–H4 and H6 hold; H5 fails.
