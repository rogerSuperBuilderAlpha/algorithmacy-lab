# PyPhi 2.0 Study: Multilayer Network Coupling between Market and Democratic Oversight

This study measures how the direction and density of coupling between two institutional layers affect integrated information under IIT 4.0 (2026), using PyPhi PR #187 (404a74b81). Layer A represents the market or technical infrastructure and contains units {0, ..., m - 1}. Layer B represents democratic oversight or governance and contains units {m, ..., 2m - 1}, where m = n / 2.

## Design

- n = 6 (m = 3) uses EXACT and also records maximal_complex(), complexes(), and separate analyses of each layer as a candidate subsystem.
- n = 16 (m = 8) and n = 20 (m = 10) use UPPER_BOUND.
- Every unit has constant fan-in of 3. At local position i, the decoupled layer uses parents {i, (i + 1) mod m, (i + m // 2) mod m}. For m = 3, the third offset equals the second, so the third parent is (i + 2) mod m. Each cross-layer link replaces the third parent. A unit receiving a cross-layer link therefore retains itself and its forward neighbor at every size.

Coupling architectures:

1. decoupled_layers: two independent layers, with no inter-layer links.
2. one_way_technocratic_capture: Layer A influences Layer B. Units b_0 and b_(m // 2) each receive input from their Layer A counterpart. There are no links from B to A.
3. one_way_regulatory_mandate: Layer B influences Layer A. Units a_0 and a_(m // 2) each receive input from their Layer B counterpart. There are no links from A to B.
4. sparse_reciprocal_oversight: two bidirectional pairs, a_0 with b_0 and a_(m // 2) with b_(m // 2), giving four directed inter-layer links.
5. full_mobius_co_embedded: every unit receives input from its counterpart in the other layer, giving 2m directed inter-layer links.

Each mechanism flips its deterministic output with probability epsilon = 0.05. Deliberative units compute odd parity, conformist units compute majority, and canalizing units compute AND.

- both_deliberative: both layers use parity.
- both_conformist: both layers use majority.
- heterogeneous_market_oversight: Layer A uses majority and Layer B uses parity.
- Supplementary heterogeneous_and_oversight: Layer A uses AND and Layer B uses parity.

An initial probe at n = 16 and n = 20 evaluated both majority and AND for Layer A with a parity Layer B, across all five architectures and both states. Each case returned in under 2 seconds, and neither rule called _escalate_state_tie_to_composition. The primary heterogeneous pairing therefore uses majority at all three sizes. AND is retained as a supplementary comparison at all three sizes. The study itself stops with an error if a large-system evaluation attempts this escalation.

States are d = 0 (all units 1) and d = 1 (unit 0 in Layer A is 0; all other units are 1). These are two selected states, not an average over the full state space.

There are 3 x 5 x 3 x 2 = 90 primary evaluations. Supplementary analyses add 30 AND evaluations and 40 IIT_4_0_2023 comparisons at n = 6. The study runs in a single process with PyPhi parallelism disabled. It does not compute big_phi or relation counts.

## Whole-system results

Each cell lists phi_s at d = 0 / d = 1.

### both_deliberative

| Architecture | n = 6 (EXACT) | n = 16 (UPPER_BOUND) | n = 20 (UPPER_BOUND) |
| --- | --- | --- | --- |
| decoupled_layers | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_technocratic_capture | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_regulatory_mandate | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| sparse_reciprocal_oversight | 0.444003 / 0.444003 | 0.815114 / 0.815114 | 0.663916 / 0.663916 |
| full_mobius_co_embedded | 0.444003 / 0.444003 | 1.184009 / 1.184009 | 1.327831 / 1.327831 |

### both_conformist

| Architecture | n = 6 (EXACT) | n = 16 (UPPER_BOUND) | n = 20 (UPPER_BOUND) |
| --- | --- | --- | --- |
| decoupled_layers | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_technocratic_capture | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_regulatory_mandate | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| sparse_reciprocal_oversight | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| full_mobius_co_embedded | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |

### heterogeneous_market_oversight

| Architecture | n = 6 (EXACT) | n = 16 (UPPER_BOUND) | n = 20 (UPPER_BOUND) |
| --- | --- | --- | --- |
| decoupled_layers | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_technocratic_capture | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_regulatory_mandate | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| sparse_reciprocal_oversight | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| full_mobius_co_embedded | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |

### heterogeneous_and_oversight (supplementary)

| Architecture | n = 6 (EXACT) | n = 16 (UPPER_BOUND) | n = 20 (UPPER_BOUND) |
| --- | --- | --- | --- |
| decoupled_layers | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_technocratic_capture | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| one_way_regulatory_mandate | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| sparse_reciprocal_oversight | 0.015078 / 0.000000 | 0.319505 / 0.000000 | 0.467941 / 0.000000 |
| full_mobius_co_embedded | 0.004202 / 0.000000 | 0.008842 / 0.000000 | 0.011053 / 0.000000 |

At n = 6, sparse and full reciprocal coupling give the same whole-system phi_s when both layers are deliberative (0.444003), but their normalized partition scores differ: 0.07563274 for sparse coupling and 0.10747810 for full coupling. At n = 20, full reciprocal coupling gives twice the phi_s of sparse reciprocal coupling in that pairing (1.327831 versus 0.663916). All both-deliberative phi_s values and partition scores are identical at d = 0 and d = 1.

IIT 4.0 selects the partition with the smallest normalized partition_score. In the supplementary AND pairing, sparse coupling gives a larger raw phi_s than full coupling, while full coupling gives a larger normalized partition_score. Positive whole-system integration occurs only in architectures with connections in both directions.

## Normalized partition scores for integrated systems

| n | Pairing | State | Architecture | phi_s | partition_score | Cut connections | Partition parts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | both_deliberative | 0 | sparse_reciprocal_oversight | 0.444003 | 0.07563274 | 18 | 4 |
| 6 | both_deliberative | 1 | sparse_reciprocal_oversight | 0.444003 | 0.07563274 | 18 | 4 |
| 6 | both_deliberative | 0 | full_mobius_co_embedded | 0.444003 | 0.10747810 | 19 | 5 |
| 6 | both_deliberative | 1 | full_mobius_co_embedded | 0.444003 | 0.10747810 | 19 | 5 |
| 16 | both_deliberative | 0 | sparse_reciprocal_oversight | 0.815114 | 0.00636808 | 128 | 4 |
| 16 | both_deliberative | 1 | sparse_reciprocal_oversight | 0.815114 | 0.00636808 | 128 | 4 |
| 16 | both_deliberative | 0 | full_mobius_co_embedded | 1.184009 | 0.01132103 | 144 | 3 |
| 16 | both_deliberative | 1 | full_mobius_co_embedded | 1.184009 | 0.01132103 | 144 | 3 |
| 20 | both_deliberative | 0 | sparse_reciprocal_oversight | 0.663916 | 0.00331958 | 200 | 4 |
| 20 | both_deliberative | 1 | sparse_reciprocal_oversight | 0.663916 | 0.00331958 | 200 | 4 |
| 20 | both_deliberative | 0 | full_mobius_co_embedded | 1.327831 | 0.00582382 | 228 | 3 |
| 20 | both_deliberative | 1 | full_mobius_co_embedded | 1.327831 | 0.00582382 | 228 | 3 |
| 6 | heterogeneous_and_oversight | 0 | sparse_reciprocal_oversight | 0.015078 | 0.08508683 | 16 | 4 |
| 6 | heterogeneous_and_oversight | 0 | full_mobius_co_embedded | 0.004202 | 0.13613893 | 20 | 3 |
| 16 | heterogeneous_and_oversight | 0 | sparse_reciprocal_oversight | 0.319505 | 0.00646916 | 126 | 4 |
| 16 | heterogeneous_and_oversight | 0 | full_mobius_co_embedded | 0.008842 | 0.01132103 | 144 | 3 |
| 20 | heterogeneous_and_oversight | 0 | sparse_reciprocal_oversight | 0.467941 | 0.00335311 | 198 | 4 |
| 20 | heterogeneous_and_oversight | 0 | full_mobius_co_embedded | 0.011053 | 0.00582382 | 228 | 3 |

## Complexes at n = 6

Layer A is [0, 1, 2] and Layer B is [3, 4, 5]. Complexes below include their phi values. Layer subset values are computed with the other layer held as background; a positive subset value does not mean that the subset survives exclusion.

### both_deliberative

| Architecture | d | Maximal complex | All complexes | Layer A subset phi_s | Layer B subset phi_s |
| --- | --- | --- | --- | --- | --- |
| decoupled_layers | 0 | [3, 4, 5] (0.2220) | [0, 1, 2] (0.2220); [3, 4, 5] (0.2220) | 0.222002 | 0.222002 |
| decoupled_layers | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| one_way_technocratic_capture | 0 | [0, 1, 2] (0.2220) | [0, 1, 2] (0.2220) | 0.222002 | 0.000000 |
| one_way_technocratic_capture | 1 | none | none | 0.000000 | 0.000000 |
| one_way_regulatory_mandate | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| one_way_regulatory_mandate | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| sparse_reciprocal_oversight | 0 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | 0.222002 | 0.222002 |
| sparse_reciprocal_oversight | 1 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | 0.222002 | 0.222002 |
| full_mobius_co_embedded | 0 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | 0.222002 | 0.222002 |
| full_mobius_co_embedded | 1 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | 0.222002 | 0.222002 |

### both_conformist

| Architecture | d | Maximal complex | All complexes | Layer A subset phi_s | Layer B subset phi_s |
| --- | --- | --- | --- | --- | --- |
| decoupled_layers | 0 | none | none | 0.000000 | 0.000000 |
| decoupled_layers | 1 | [1, 2] (0.1480) | [1, 2] (0.1480) | 0.000000 | 0.000000 |
| one_way_technocratic_capture | 0 | none | none | 0.000000 | 0.000000 |
| one_way_technocratic_capture | 1 | [1, 2] (0.1116) | [1, 2] (0.1116); [3] (0.0740) | 0.000000 | 0.000000 |
| one_way_regulatory_mandate | 0 | none | none | 0.000000 | 0.000000 |
| one_way_regulatory_mandate | 1 | [2] (0.0740) | [2] (0.0740) | 0.000000 | 0.000000 |
| sparse_reciprocal_oversight | 0 | none | none | 0.000000 | 0.000000 |
| sparse_reciprocal_oversight | 1 | [2] (0.0740) | [2] (0.0740); [3] (0.0665) | 0.000000 | 0.000000 |
| full_mobius_co_embedded | 0 | none | none | 0.000000 | 0.000000 |
| full_mobius_co_embedded | 1 | [3] (0.0740) | [2] (0.0740); [3] (0.0740) | 0.000000 | 0.000000 |

### heterogeneous_market_oversight

| Architecture | d | Maximal complex | All complexes | Layer A subset phi_s | Layer B subset phi_s |
| --- | --- | --- | --- | --- | --- |
| decoupled_layers | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| decoupled_layers | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [1, 2] (0.1480) | 0.000000 | 0.222002 |
| one_way_technocratic_capture | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| one_way_technocratic_capture | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [1, 2] (0.1480) | 0.000000 | 0.222002 |
| one_way_regulatory_mandate | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| one_way_regulatory_mandate | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [2] (0.0740) | 0.000000 | 0.222002 |
| sparse_reciprocal_oversight | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| sparse_reciprocal_oversight | 1 | [0, 3] (0.1480) | [0, 3] (0.1480); [2] (0.0740); [4] (0.0740); [5] (0.0740) | 0.000000 | 0.000000 |
| full_mobius_co_embedded | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220) | 0.000000 | 0.222002 |
| full_mobius_co_embedded | 1 | [2, 5] (0.1480) | [0, 3] (0.1480); [2, 5] (0.1480); [4] (0.0740) | 0.000000 | 0.000000 |

### heterogeneous_and_oversight (supplementary)

| Architecture | d | Maximal complex | All complexes | Layer A subset phi_s | Layer B subset phi_s |
| --- | --- | --- | --- | --- | --- |
| decoupled_layers | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740); [1] (0.0740); [2] (0.0740) | 0.001472 | 0.222002 |
| decoupled_layers | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740) | 0.000000 | 0.222002 |
| one_way_technocratic_capture | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740); [1] (0.0740); [2] (0.0740) | 0.001472 | 0.222002 |
| one_way_technocratic_capture | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740) | 0.000000 | 0.222002 |
| one_way_regulatory_mandate | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740); [1] (0.0740); [2] (0.0740) | 0.009555 | 0.222002 |
| one_way_regulatory_mandate | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [1] (0.0740); [0] (0.0333) | 0.000000 | 0.222002 |
| sparse_reciprocal_oversight | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740); [1] (0.0740); [2] (0.0740) | 0.009042 | 0.222002 |
| sparse_reciprocal_oversight | 1 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740); [1] (0.0740) | 0.000000 | 0.222002 |
| full_mobius_co_embedded | 0 | [3, 4, 5] (0.2220) | [3, 4, 5] (0.2220); [0] (0.0740); [1] (0.0740); [2] (0.0740) | 0.012805 | 0.222002 |
| full_mobius_co_embedded | 1 | [1, 3, 4, 5] (0.2960) | [1, 3, 4, 5] (0.2960); [0] (0.0740) | 0.000000 | 0.222002 |

## Interpretation

When both layers are deliberative, decoupled layers form two separate complexes at d = 0. At d = 1, only Layer B survives. One-way coupling leaves the sending layer as the sole complex, unless that sending layer is Layer A at d = 1, in which case no complex remains. Both reciprocal architectures unify all six units at both states.

When both layers follow majority, no state or architecture unifies the system. At d = 0 there is no complex. At d = 1 only small complexes within individual layers survive.

Deliberative oversight does not rescue a conformist market layer as a whole. With majority in Layer A and parity in Layer B, whole-system phi_s is zero in all 30 primary evaluations. At n = 6 and d = 0, Layer B survives as [3, 4, 5] in every architecture and excludes Layer A. Reciprocal coupling at d = 1 produces only partial cross-layer complexes: [0, 3] under sparse coupling, and [0, 3] together with [2, 5] under full coupling. In those two cases Layer B itself loses its internal integration (its subset phi_s falls from 0.222002 to 0).

The supplementary AND layer behaves differently. Reciprocal coupling makes whole-system phi_s positive at d = 0 in all six supplementary AND evaluations across the three sizes, but a single dissent at d = 1 reduces it to zero. At n = 6, positive whole-system phi_s still does not produce a unified complex: the AND cases with positive whole-system phi_s retain Layer B as the maximal complex, alongside three Layer A singletons.

## Comparison with IIT 4.0 (2023)

At n = 6, IIT_4_0_2023 and IIT_4_0_2026 agree on whether whole-system phi_s is zero in all 40 compared conditions, although positive magnitudes differ.

| Pairing | Architecture | d | phi_s, IIT_4_0_2023 | phi_s, IIT_4_0_2026 |
| --- | --- | --- | --- | --- |
| both_deliberative | sparse_reciprocal_oversight | 0 | 1.361389 | 0.444003 |
| both_deliberative | sparse_reciprocal_oversight | 1 | 1.361389 | 0.444003 |
| both_deliberative | full_mobius_co_embedded | 0 | 2.042084 | 0.444003 |
| both_deliberative | full_mobius_co_embedded | 1 | 2.042084 | 0.444003 |
| heterogeneous_and_oversight | sparse_reciprocal_oversight | 0 | 1.361389 | 0.015078 |
| heterogeneous_and_oversight | full_mobius_co_embedded | 0 | 2.722779 | 0.004202 |

All other compared conditions have phi_s = 0 under both formalisms.

## Verification

None of the 160 whole-system evaluations returned specified_state_certified = False. The raw field is null in every record, which PyPhi uses when all specified states were compared or the analysis is null. The n = 16 and n = 20 evaluations recorded zero calls to _escalate_state_tie_to_composition. Some n = 6 analyses resolved ties through composition. No Python warnings were emitted.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_multilayer_network_coupling/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_multilayer_network_coupling
```
