# light_pair_errors — hypotheses (fixed before computing)

**Question.** In the symmetric OR hub, sharing mistakes between two parties made whole Φ drop by a
factor of three at the smallest ρ (`pair_error_jump`, #1370). That drop was a tie being broken.
In the weighted hub (`weighted_hub_tie_split`, #1374), the near-ties at quotas 2 and 3 are only the
two mirror-image light-party cuts, with equal raw φ. What happens when the two *light* parties
share mistakes?

**Cases (fixed).** Weights (1, 1, 2): P3 is heavy, and P1, P2 are light. Quotas 2 ("P3, or P1 and
P2") and 3 ("P3 and at least one of P1, P2"). η ∈ {0.1, 0.2}, ρ ∈ {0, 0.001, 0.25, 0.5, 0.75, 1}.
That is 24 cases.

P1 and P2 share a mixture shock with weight ρ, and P3 is independent. The TPM is `p_obs`/`pair_tpm`
copied verbatim from `pair_error_jump` (#1370), which took them from `quorum_pair_errors` (#1364).
Each case is read in its max-φ_s reachable state. Every partition is scored with
`evaluate_partition`, and near-ties are within 1e-12 of the minimum normalized φ.

**Controls.**

- C1: at ρ = 0, whole Φ equals #1374's (2, 1, 1) values: 0.017672 at η = 0.1 and 0.023836 at
  η = 0.2, ±5e-7. Relabeling the parties does not change Φ.
- C2: each reported partition recomputes to the reported φ.

## H1 — no jump

For each (quota, η), |Φ(ρ = 0.001) − Φ(ρ = 0)| < 0.001.

## H2 — the mirror tie survives

In every case with ρ < 1, the near-tie set has exactly 2 partitions with equal raw φ (±1e-9).

## H3 — sharing lowers Φ

For each (quota, η), whole Φ is strictly decreasing over ρ = 0, 0.25, 0.5, 0.75, 1.

## H4 — quotas mirror

For each (η, ρ), whole Φ at quota 2 equals whole Φ at quota 3 (±1e-9).

## Prediction

H1–H4 hold.
