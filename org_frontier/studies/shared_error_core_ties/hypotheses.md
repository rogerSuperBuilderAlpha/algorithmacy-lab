# shared_error_core_ties — hypotheses (fixed before computing)

**Question.** Two of today's studies report a lopsided core when reading errors are fully shared
(ρ = 1):

- `quorum_correlated_errors` (#1361): the weighted hubs (1,1,2,2) at quotas 2 and 5 report
  {S, P4} (φ 1.8 at η = 0.1, 1.6 at η = 0.2).
- `quorum_pair_errors` (#1364): OR and AND with P1/P2 errors shared report {S, P2} (φ 1.62 at
  η = 0.1, 1.28 at η = 0.2).

P3 and P4 carry the same weight, and P1 and P2 are interchangeable in #1364. So each lopsided core
may really be one pick from a tie, which `maximal_complex` (a plain `max`) breaks silently. This
study lists every subset's φ to check.

**Cases (fixed, 8).** η ∈ {0.1, 0.2} for each of:

- weighted-2 and weighted-5, with all four readings sharing one flip coin (#1361's `correlated_tpm`
  at ρ = 1);
- OR and AND, with the P1/P2 readings sharing a coin and P3 independent (#1364's `pair_tpm` at
  ρ = 1).

The two TPM builders are copied verbatim into this study, because neither PR is merged into
contrib.

**Reading.** For every reachable state, take `new_big_phi.all_complexes`: the SIA φ of every
reachable subsystem. The *top tie set* is every subset whose φ is within PHI_EPS of the largest φ
over all reachable states and subsets.

**Controls (abort if any fails).** C1: Probe 457 `gate_c1`. C2: the largest φ in each case equals
the core φ reported by #1361 or #1364 (±5e-7):

| case | η = 0.1 | η = 0.2 |
|---|---|---|
| weighted | 1.8 | 1.6 |
| OR/AND | 1.62 | 1.28 |

## H1 — the lopsided cores are ties

In every case the top tie set contains both mirror partners: {S,P3} and {S,P4} for weighted;
{S,P1} and {S,P2} for OR and AND.

## H2 — nothing else ties

In every case the top tie set is exactly those two subsets.

## H3 — the heavy pair together is below the top

For weighted, {S,P3,P4} is not in the top tie set (its best φ is below the top by more than PHI_EPS).

## Prediction

H1, H2 and H3 hold.
