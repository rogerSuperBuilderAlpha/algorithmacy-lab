# heavy_light_pair_errors — hypotheses (fixed before computing)

**Question.** In `light_pair_errors` (#1376), shared mistakes between the two *light* parties of
the weighted hub raised whole Φ (+70% at η = 0.2), the opposite of every symmetric hub today. What
if the heavy party shares mistakes with one light party instead?

**Cases (fixed).** Weights (1, 2, 1): P2 is heavy, and P1 and P3 are light. P1 (light) and P2
(heavy) share a mixture shock with weight ρ, and P3 is independent. The TPM is `p_obs`/`pair_tpm`
copied verbatim from `pair_error_jump` (#1370), which shares bits P1, P2.

Quotas 2 ("P2, or P1 and P3") and 3 ("P2 and at least one of P1, P3"). η ∈ {0.1, 0.2},
ρ ∈ {0, 0.001, 0.25, 0.5, 0.75, 1}. That is 24 cases, each in its max-φ_s state. Every partition is
scored, with near-ties within 1e-12.

We also record the cause-side and effect-side φ of the reported partition. These are readings,
not hypotheses.

**Controls.**

- C1: ρ = 0 reproduces #1374's (2, 1, 1) values, 0.017672 and 0.023836 (±5e-7). Relabeling does
  not change Φ.
- C2: each reported partition recomputes to the reported φ.

## H1 — no jump

For each (quota, η), |Φ(0.001) − Φ(0)| < 0.001.

## H2 — the mirror tie breaks at once

At ρ = 0.001, every case has exactly 1 near-tie. Sharing between P1 and P2 makes P1 and P3 unlike.

## H3 — sharing raises Φ here too

For each (quota, η), Φ(ρ = 1) > Φ(ρ = 0).

## H4 — quotas mirror

For each (η, ρ), whole Φ at quota 2 equals quota 3 (±1e-9).

## Prediction

H1–H4 hold.
