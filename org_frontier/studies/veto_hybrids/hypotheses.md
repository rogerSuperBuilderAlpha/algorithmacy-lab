# Veto-plus-quorum votes at five parties: does the counting ratio hold, and where does the binding go?

Fixed before this study's computation (committed before `run.py` existed).

## Gap

`weighted_ratio_law`, `weighted_equivalence` and `drifting_ratio` found that when one voter can settle the vote
alone (a heavy voter who wins alone, e.g. (1,1,1,2) q2, or by the complement quota who loses it alone), the largest
part's φ is not a fixed multiple of the whole's Φ: the strongest part is the coordinator S with that heavy voter,
{S, P_heavy}, and the ratio falls as input noise η rises. A **veto** vote is the same thing seen from the other side:
one voter must say "yes" and a quorum of the others must also say "yes". Veto-plus-quorum votes at five parties
(six nodes) have never been run.

## Values already seen (disclosed)

- (1,1,2,2,2) quota 4 at η = 0.2 was computed while choosing this design: whole Φ 0.002900, largest part φ 0.152879,
  ratio 52.7177, generalized R = 13, tie set {S,P3}, {S,P4}, {S,P5}. Not part of this study's scored cases.
- Everything at four parties in the three studies above (all disclosed in their FINDINGS).
- Nothing about the rules below has been computed.

## Model

As in `weighted_ratio_law`: node 0 = S, nodes 1..5 = parties; parties copy S; S's next state is 1 iff the weighted
sum of parties reaches the quota; probe 464 `input_tpm` at input noise η ∈ {0.05, 0.2}. Whole Φ = largest full-group
raw φ over reachable states (IIT 4.0, PyPhi pin `b78d0e342`); top φ = largest raw φ of any reachable subset over reachable
states; ratio = top φ / whole Φ; tie set = subsets within 1e-9 of the top (at the first state reaching it). R = generalized
count of groups too small to settle the vote alone ("yes" if weight ≥ q, "no" if weight ≥ W − q + 1).

A weighted rule is a veto rule when it is "P1 says yes AND k of the other four say yes":

| name | weights | quota | meaning | W | R |
|---|---|---:|---|---:|---:|
| V1 | 4,1,1,1,1 | 5 | P1 AND at least 1 of 4 | 8 | 15 |
| V2 | 3,1,1,1,1 | 5 | P1 AND at least 2 of 4 | 7 | 11 |
| V3 | 2,1,1,1,1 | 5 | P1 AND at least 3 of 4 | 6 | 5 |
| AND5 | 1,1,1,1,1 | 5 | all five (P1 AND all 4 others) | 5 | 1 |
| D1 | 3,3,1,1,1 | 7 | P1 AND P2 AND at least 1 of 3 | 9 | 7 |
| D2 | 2,2,1,1,1 | 6 | P1 AND P2 AND at least 2 of 3 | 7 | 4 |

Twelve cases: six rules × η = 0.05 and 0.2.

## Outcomes (relative tolerance 1e-6 where equalities are stated)

- **H1.** AND5 has ratio 1 and the full group in its top tie set at both η (the extreme-rule law).
- **H2.** For V1, V2, V3 the ratio is not R at either η (relative difference > 1e-6).
- **H3.** For V1, V2, V3 the top tie set is exactly {S, P1} (the coordinator and the vetoer) at both η.
- **H4.** For V1, V2, V3 the ratio at η = 0.05 is larger than at η = 0.2 (falling with noise).
- **H5.** For D1 and D2 the top tie set is exactly {S, P1, P2} (coordinator and both vetoers) at both η.
- **H6.** For D1 and D2 the ratio is not R at either η.
- **H7.** Whole Φ > 1e-9 for all twelve cases (otherwise the ratio is undefined and the case is reported as such).
