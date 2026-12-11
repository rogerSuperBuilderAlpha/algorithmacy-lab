# symmetric_hub_near_ties — hypotheses (fixed before computing)

**Question.** PyPhi picks the minimum-information partition (MIP) by the key
(normalized φ, −φ), using exact float comparison (`new_big_phi.sia_minimization_key`). `cut_ties`
on main showed that normalized-φ ties are common, and that the tie-break reports the largest raw φ.

In `pair_error_jump` (#1370), the symmetric three-party OR hub at ρ = 0 reported the 4-part
partition with raw φ 1.854569 = 3 × the single-party cut value. Yet `sia.ties` listed no tie.
That suggests the "tie" is equal only up to float round-off, so the winner may be decided by
round-off.

This study scores every partition in the symmetric baseline hubs that today's PRs rely on.

**Cases (fixed).** Independent input noise (Probe 464 `input_tpm`), unit weights:

- three parties: OR (quota 1) and AND (quota 3), η ∈ {0.1, 0.2};
- five parties: OR (quota 1) and AND (quota 5), η = 0.2 (the k = 0 baselines in #1366).

6 cases. Each is read in its max-φ_s reachable state.

**Readings.** For every partition PyPhi considers (`system_partitions` with the configured scheme),
`evaluate_partition` gives raw φ and normalized φ. The *near-tie set* is every partition whose
normalized φ is within 1e-12 of the minimum. Also recorded: the partition `sia` reports, and
`len(sia.ties)`.

**Control.** C1: `sia`'s reported φ equals the raw φ of the reported partition as recomputed by
`evaluate_partition`. The max φ_s matches the known values (#1361/#1364 OR/AND at ρ = 0: 1.854569
at η = 0.1 and 1.041518 at η = 0.2; #1366 q = 1 and q = 5 at k = 0: 1.110953), ±5e-7.

## H1 — near-ties exist

In every case the near-tie set has more than one partition.

## H2 — PyPhi reports the largest raw φ among the near-ties

In every case the reported partition's raw φ equals the largest raw φ in the near-tie set (±1e-9).

## H3 — the spread equals the party count

In every case, the largest raw φ in the near-tie set divided by the smallest equals the number of
parties (3 or 5), ±1e-6.

## H4 — `sia.ties` misses near-ties

In at least one case, `len(sia.ties)` is smaller than the size of the near-tie set.

## Prediction

H1–H4 hold.
