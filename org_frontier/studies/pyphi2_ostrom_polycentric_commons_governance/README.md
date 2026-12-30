# Ostrom polycentric commons governance

Suppose several villages share a stretch of fishing water. Each village can make rules for its own fishers, but a dispute between two villages needs some way of being heard by both. Elinor Ostrom (1990) described communities that govern shared resources through nested institutions, with local groups resolving everyday problems and larger arrangements resolving disputes across groups. This study asks when such an arrangement forms a single causal system, and how that system compares with separate private users, a central regulator, and one flat organization.

## How the six regimes are built

Each unit is a binary variable, 0 or 1. The study uses 8, 16, and 20 units. A local commons has four members at n = 8 and n = 16, and five members at n = 20, giving two commons at n = 8 and four at each larger size.

Most units update by parity: the next value is 1 if an odd number of its inputs are 1, and 0 otherwise. Each unit's output flips independently with probability 0.05 on every step. A Möbius ring, as used here, gives each member three inputs: itself, the next member around the ring, and the member floor(k / 2) positions ahead, where k is the size of the ring.

1. In `privatized_atomism`, every unit retains its own value and has no connection to another unit.
2. In `centralized_leviathan`, unit 0 retains its own value. Every other unit copies unit 0, and unit 0 receives no input from them.
3. In `monocentric_mobius`, all n units belong to one flat Möbius ring.
4. In `polycentric_nested_b1`, each local commons is its own Möbius ring. The commons themselves form a ring, and each pair of neighboring commons has one reciprocal bridge, meaning that two members read each other's current values.
5. In `polycentric_nested_b2`, each pair of neighboring commons has two reciprocal bridges, using four distinct endpoints.
6. In `polycentric_unaccountable_federation`, the local commons retain their internal rings. Unit 0 sends its value to the first member of every other commons. Unit 0 receives no information from the other commons.

All bridges and federal directives are added to the existing local inputs, so every polycentric commons keeps its internal connections. Every bridge endpoint therefore reads four inputs. At n = 8 there are only two commons, and the two commons count as one neighboring pair. The regimes have different numbers of connections, which is why the results also report integration per connection.

Consensus (d = 0) sets every unit to 1. Single dissent (d = 1) sets unit 1 to 0. With two dissenters (d = 2), one state sets units 1 and 2 to 0, placing both in the first commons. The other sets unit 1 and the second member of the second commons to 0. Every regime uses the same four states. These are four selected states out of 2^n possible states.

## What is measured

The system integrated information, phi_s, measures how much a set of units constrains its own causes and effects as a whole. PyPhi evaluates partitions that divide the units. The partition_score is the integration value divided by the partition's normalization factor. Under IIT 4.0 (2026), phi_s also has an upper limit set by the information the system specifies, so different regimes can have the same 2026 phi_s and different partition scores. Both IIT 4.0 (2026) and IIT 4.0 (2023) are run for every case.

The 48 evaluations at n = 8 use EXACT partition search. The 96 evaluations at n = 16 and n = 20 use UPPER_BOUND, an approximation for larger systems. Efficiency is phi_s divided by the number of directed connections between distinct units. Self-connections are excluded from this count. Atomism has no connections between units, so its efficiency is undefined.

Dissent survival counts the three dissent states in which the whole system has positive phi_s. It concerns the integration observed in those states; the study does not track how long a dissenting opinion persists over later steps.

## Whole-system results

When one value appears in a results column, it applies to all four states. Four values separated by slashes follow the order consensus / single dissenter / two dissenters in the same commons / two dissenters in different commons.

| n | Regime | Edges | 2026 phi_s | phi_s per edge | 2026 partition_score | 2023 phi_s | Dissent states with positive phi_s |
|---|---|---:|---|---|---|---|---|
| 8 | `privatized_atomism` | 0 | 0.0000 | undefined | null | 0.0000 | 0/3 |
| 8 | `centralized_leviathan` | 7 | 0.0000 | 0.0000 | null | 0.0000 | 0/3 |
| 8 | `monocentric_mobius` | 16 | 0.5920 | 0.0370 | 0.06355 | 1.8430 | 3/3 |
| 8 | `polycentric_nested_b1` | 18 | 0.4011 / 0.4011 / 0.0000 / 0.4011 | 0.0223 / 0.0223 / 0.0000 / 0.0223 | 0.01294 / 0.01294 / 0.00000 / 0.01294 | 0.4011 / 0.4011 / 0.0000 / 0.4011 | 2/3 |
| 8 | `polycentric_nested_b2` | 20 | 0.5920 | 0.0296 | 0.03840 | 1.2287 | 3/3 |
| 8 | `polycentric_unaccountable_federation` | 17 | 0.0000 | 0.0000 | null | 0.0000 | 0/3 |
| 16 | `privatized_atomism` | 0 | 0.0000 | undefined | null | 0.0000 | 0/3 |
| 16 | `centralized_leviathan` | 15 | 0.0000 | 0.0000 | null | 0.0000 | 0/3 |
| 16 | `monocentric_mobius` | 32 | 1.1840 | 0.0370 | 0.01132 | 1.6302 | 3/3 |
| 16 | `polycentric_nested_b1` | 40 | 0.8151 | 0.0204 | 0.00637 | 0.8151 | 3/3 |
| 16 | `polycentric_nested_b2` | 48 | unresolved / 0.0000 / 0.0000 / 0.0000 | unresolved / 0.0000 / 0.0000 / 0.0000 | unresolved / 0.00000 / 0.00000 / 0.00000 | unresolved / 0.0000 / 0.0000 / 0.0000 | 0/3 |
| 16 | `polycentric_unaccountable_federation` | 35 | 0.0000 | 0.0000 | null | 0.0000 | 0/3 |
| 20 | `privatized_atomism` | 0 | 0.0000 | undefined | null | 0.0000 | 0/3 |
| 20 | `centralized_leviathan` | 19 | 0.0000 | 0.0000 | null | 0.0000 | 0/3 |
| 20 | `monocentric_mobius` | 40 | 1.3278 | 0.0332 | 0.00582 | 1.3278 | 3/3 |
| 20 | `polycentric_nested_b1` | 48 | unresolved / 0.0000 / 0.0000 / unresolved | unresolved / 0.0000 / 0.0000 / unresolved | unresolved / 0.00000 / 0.00000 / unresolved | unresolved / 0.0000 / 0.0000 / unresolved | 0/3 |
| 20 | `polycentric_nested_b2` | 56 | 1.3278 | 0.0237 | 0.00651 | 1.3278 | 3/3 |
| 20 | `polycentric_unaccountable_federation` | 43 | 0.0000 | 0.0000 | null | 0.0000 | 0/3 |

The partition scores are identical under the two formalisms in every case where both were computed. A null partition score means PyPhi returned no partition.

Atomism, centralized Leviathan, and the unaccountable federation have zero whole-system integration in all 72 of their evaluations, including consensus at every size. In the Leviathan regime, the regulator never reads the users. In the federal regime, the commons receive directives and send none back. In neither case can information travel from every unit to every other unit.

The flat Möbius ring has the highest integration per connection at every size. At n = 8, its 2026 phi_s per connection is 0.0370, compared with 0.0296 for two reciprocal bridges and 0.0223 for one bridge in the states where one bridge integrates. Under 2026, two bridges tie the flat ring on whole-system phi_s at n = 8 (0.5920) and n = 20 (1.3278). The 2023 values distinguish them at n = 8: 1.8430 for the flat ring and 1.2287 for two bridges.

## When does a second bridge help?

Going from one bridge to two changes whole-system integration differently at each size. At n = 8, one bridge gives 0.4011 except when units 1 and 2 both dissent, where it falls to zero. Two bridges give 0.5920 in all four states. At n = 20, two bridges give 1.3278 throughout, and their partition score, 0.00651, exceeds the flat ring's 0.00582.

At n = 16 the ordering reverses. One bridge integrates the whole system in all four states at 0.8151, while two bridges give zero in all three dissent states.

The location of dissent matters less than whether the resulting state can be produced by the network. If a binary state cannot result from applying the deterministic parity rule to any previous state, it lies outside the image of that rule. Among the 66 computed whole-system evaluations of strongly connected regimes, in which every unit can influence every other unit through some path, every state inside the image had positive phi_s and every state outside it had zero phi_s. The parity map with one bridge at n = 8 has rank 7 out of 8. With two bridges at n = 16, its rank is 12 out of 16. These deficient maps lose information because different previous states produce the same next state. Adding symmetric bridges can introduce such losses, which helps explain why more bridges do not always increase integration.

Six whole-system evaluations remain unresolved because several candidate past and future states tied and the study stops before the expensive tie-breaking calculation at n = 16 and n = 20. Two are consensus with two bridges at n = 16, and four occur with one bridge at n = 20. All six states lie inside the parity image. Before tie-breaking, the candidate values were 0.2260 and 0.3793 respectively, but these preliminary values are excluded from the counts of resolved results.

## What survives locally?

A whole system can have zero integration while a subset retains it. In the unaccountable federation, every individual local commons remains positively integrated in all evaluated states. Under 2026, each local commons has phi_s of 0.2960 at n = 8 and n = 16, and 0.3700 at n = 20. The federation thus preserves separate local groups without integrating the federation as a whole.

At n = 8 with two reciprocal bridges, each local commons has 2026 phi_s of 0.2960, while the whole system has 0.5920. The flat ring integrates all eight units, but the same contiguous groups of four have zero phi_s when evaluated as local subsystems within it.

PyPhi selects complexes by excluding overlapping groups in favor of those with greater integrated information. At n = 8, the study applies this selection to a restricted set: the whole system, the local commons, pairs of adjacent commons, all users excluding unit 0, and individual units. Under 2026 atomism, the selected complexes are eight singletons, each with phi_s of 0.0740. Under centralized Leviathan, only the regulator remains, with the same value. Under 2023, one bridge at n = 8 produces positive whole-system phi_s in three states, yet individual units 3 and 7 have a higher value, 0.7499, and are selected instead. At n = 16 and n = 20, the study records direct values for each local commons and two individual units, without applying complex selection.

## Limits of the comparison

The model represents reciprocal accountability and one-way directives through connections and a parity rule. It does not represent resource depletion, monitoring costs, sanctions, or the other institutional features Ostrom studied. Because the experiment uses one placement of bridges and four states per size, its results apply to these networks. Moving the bridges or changing the update rule could change the rank losses observed here.

## Reproduction

The reference output is `results/summary.json`, generated with PyPhi 2.0.0rc5.dev1374+g404a74b81 at commit `404a74b810f2932712740ac0c82c6d6b4fb93b7a`. Run both commands from the repository root with single-threaded numerical libraries.

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_ostrom_polycentric_commons_governance/study.py
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_ostrom_polycentric_commons_governance

## Reference

Ostrom, E. (1990). *Governing the commons: The evolution of institutions for collective action*. Cambridge University Press.
