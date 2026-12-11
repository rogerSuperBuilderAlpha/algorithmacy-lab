# threshold_hub_near_ties — hypotheses (fixed before computing)

**Question.** `symmetric_hub_near_ties` (#1371) found that in symmetric OR and AND hubs many
partitions tie on normalized φ. PyPhi reports the largest raw φ among them, n times the cheapest
single cut. Does the same inflation happen in symmetric *intermediate-threshold* hubs (majority
and the like)? Does it happen in their maximal complexes (cores), which are smaller than the
whole system?

**Cases (fixed).** Independent input noise (Probe 464 `input_tpm`), unit weights, each in its
max-φ_s reachable state:

- three parties, quota 2, η ∈ {0.1, 0.2} (whole Φ 0.026981 and 0.036624 in #1364);
- five parties, quota 2, 3 and 4, η = 0.2 (whole Φ 0.032322, 0.004260 and 0.032322 in #1366,
  k = 0).

5 cases.

**Readings.** For the whole system and for the maximal complex (`new_big_phi.maximal_complex`), we
score every partition PyPhi considers with `evaluate_partition`. The near-tie set is every partition
within 1e-12 of the minimum normalized φ. *Ratio* is the largest raw φ in that set divided by the
smallest.

**Control.** C1: whole Φ matches the values above, ±5e-7. The reported partition, matched by its
full printed form, recomputes to the same raw φ.

**Prior look (disclosed).** `negative_phi_early_stop` (#1372) already showed, for five parties,
quota 3, η = 0.2, that the whole system's full-search minimum is a single-party cut with the
reported raw φ. So H1 is partly known for that one case.

## H1 — no inflation in the whole system

In all 5 cases, the whole-system ratio is 1 (±1e-6).

## H2 — inflation in some core

In at least one case, the maximal complex's ratio is above 1 + 1e-6.

## H3 — mirror single cuts

In all 5 cases, the whole-system near-tie set holds exactly n partitions, where n is the number of
parties.

## Prediction

H1–H3 hold.
