# pair_error_jump — hypotheses (fixed before computing)

**Question.** In `quorum_pair_errors` (#1364), the three-party OR hub has whole Φ 1.854569 at
η = 0.1 with independent errors (ρ = 0). Its core is the full group. As soon as P1 and P2 share any
part of their errors (ρ = 0.001 already, post hoc in #1364), whole Φ drops to about 0.618 and the
core shrinks to {S,P1,P2}. What changes inside the whole-system analysis at that jump?

Nothing about this jump has been examined beyond the numbers #1364 printed.

**Cases (fixed).** OR (1,1,1) quota 1, #1364's `pair_tpm` (copied verbatim). η ∈ {0.1, 0.2},
ρ ∈ {0, 0.001, 0.25}. 6 cases, every reachable state.

**Readings per state (from `new_big_phi.sia`).** φ_s, `cause.phi`, `effect.phi`, the partition
(first line), and the number of tied MIPs (`len(sia.ties)`, when available).

**Control.** C1: the max φ_s over states reproduces #1364's whole Φ (ρ = 0: 1.854569 and 1.041518;
ρ = 0.25: 0.635362 and 0.368871) and #1364's post hoc value at ρ = 0.001, η = 0.1 (0.618258),
±5e-7.

## H1 — the cut changes at the jump

At both η, the partition reported in the max-φ_s state at ρ = 0.001 differs from the one at ρ = 0.

## H2 — the new cut isolates P3

At ρ = 0.001 and ρ = 0.25, at both η, the reported partition separates P3 alone from the rest.
P3 is the party whose errors stay independent.

## H3 — symmetry gives ties at ρ = 0

At ρ = 0, at both η, the max-φ_s state reports more than one tied MIP. At ρ = 0.001 it reports
fewer than at ρ = 0.

## H4 — which side sets the value does not change

The side (cause or effect) whose φ equals φ_s in the max-φ_s state is the same at ρ = 0 and
ρ = 0.001, at both η.

## Prediction

H1 and H2 hold. H3 and H4 are guesses.
