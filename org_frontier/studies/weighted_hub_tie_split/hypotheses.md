# weighted_hub_tie_split — hypotheses (fixed before computing)

**Question.** In symmetric OR and AND hubs, several partitions tie on normalized φ. PyPhi then
reports the largest raw φ, three times the cheapest cut with three parties (`symmetric_hub_near_ties`,
#1371). Symmetric majority hubs show no such inflation (`threshold_hub_near_ties`, #1373). What
happens when one party carries double weight?

**Cases (fixed).** Weights (2, 1, 1), independent input noise (Probe 464 `input_tpm`),
η ∈ {0.1, 0.2}, quotas 1–4, each in its max-φ_s reachable state. 8 cases.

- Quota 1 is "anyone says yes" (OR) and quota 4 is "everyone says yes" (AND). They are the same
  rules as the symmetric OR and AND.
- Quota 2 is "P1, or both P2 and P3".
- Quota 3 is "P1 and at least one of P2, P3".

**Readings.** We score every partition with `evaluate_partition`. The near-tie set is every
partition within 1e-12 of the minimum normalized φ. *Ratio* is the largest raw φ in the near-tie
set divided by the smallest.

**Controls.**

- C1: the reported partition, matched by its full printed form, recomputes to the reported φ.
- C2: quotas 1 and 4 reproduce the symmetric OR/AND values (1.854569 at η = 0.1 and 1.041518 at
  η = 0.2, ±5e-7) with ratio 3.

## H1 — no inflation when the weights are uneven

At quotas 2 and 3, both η, the ratio is 1 (±1e-6).

## H2 — the light parties tie

At quotas 2 and 3, both η, the near-tie set holds exactly 2 partitions.

## H3 — quotas 2 and 3 mirror each other

At each η, whole Φ at quota 2 equals whole Φ at quota 3 (±1e-9).

## Prediction

H1–H3 hold.
