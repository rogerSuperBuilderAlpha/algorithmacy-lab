# Algorithmic personalization and filter bubble divergence

Open a news feed and much of what appears will resemble what you have already read or shared. The feed can also show an occasional post from people who disagree with you. Seeing that post gives you information about them, but whether they see anything from you depends on how their own feeds are arranged. This study models both situations: a feed that increasingly reinforces existing views, and recommendations that carry information between two separate groups.

## How the views change

Each unit is a binary variable, 0 or 1, representing one participant's current view. At every step, all participants update together. The output of each update flips independently with probability 0.05. The study uses 6, 16, and 20 units.

In the first arrangement, participants form a ring with an additional connection across it. Participant u reads itself, participant (u + 1) mod n, and participant (u + floor(n / 2)) mod n. For a ring of three participants, each reads all three. This network is called a Möbius ring in the surrounding campaign studies.

The common rule on this ring is parity: the next value is 1 when an odd number of the inputs are 1. Changing any single input therefore changes the result, including when most other participants agree. A feed can replace some of these updates with more familiar information. The parameter gamma is the probability that a participant follows the personalized rule on a given step, so

`P(next = 1) = (1 - gamma) * P_parity(next = 1) + gamma * P_personalized(next = 1)`.

The main grid uses gamma = 0, 0.25, 0.50, 0.75, and 1. Two personalized rules are tested. In `self_echo`, the participant keeps its current value. In `homophilous_majority`, the participant adopts the majority view among the same three inputs. Both rules include the same 0.05 noise. Every transition probability was calculated with exact fractions, and all 19,324 evaluated probability vectors are normalized, with a maximum numerical normalization error of zero. When gamma = 0, the two personalized variants are identical, so the majority variant reuses the 12 corresponding self echo records.

## How the two groups are connected

The remaining arrangements divide the participants into bubble A, consisting of the units numbered from 0 up to, and excluding, n / 2, and bubble B, consisting of the remaining units. Each bubble forms its own ring.

1. In `two_bubble_homophily_unbridged`, the bubbles have no connections between them. One variant uses majority within each bubble, and the other uses parity.
2. In `serendipity_injection_oneway`, both bubbles use parity. Selected members of A also read the corresponding members of B. No member of B reads A. The study tests one recommendation (k = 1) and two recommendations (k = 2).
3. In `serendipity_injection_reciprocal`, the same pairs exchange information in both directions, again with k = 1 or k = 2.

The first bridge connects units 0 and n / 2. The second connects units 1 and n / 2 + 1. Every bridge adds an input and preserves the existing internal connections.

Consensus (d = 0) sets every unit to 1. Single dissent (d = 1) sets unit 1 to 0. Paired dissent (d = 2) sets unit 1 and unit n / 2 + 1 to 0, placing one dissenter in each half. These are three selected states out of the 2^n possible states. The measurements describe each selected state and do not follow opinions through a sequence of updates.

## How integration is measured

Integrated Information Theory (IIT) assigns a value, phi_s, to the degree to which a set of units constrains its causes and effects as a whole. If the units divide into groups that do not affect one another in a closed loop, whole system phi_s is zero. PyPhi searches for the division of the units with the smallest normalized integration. That normalized value is the partition_score.

At n = 6, PyPhi searches partitions exactly (`EXACT`) under both IIT 4.0 (2026) and IIT 4.0 (2023). At n = 16 and n = 20, it uses the `UPPER_BOUND` approximation under IIT 4.0 (2026). The 2026 measure places a limit on phi_s based on the information a system specifies, which can make different partition scores correspond to the same phi_s.

At n = 6, an exhaustive search also identifies the maximal complex, the group of units with the highest integration. In the divided arrangements, PyPhi also measures each bubble as a subsystem at every size.

All runs use PyPhi 2.0.0rc5.dev1374+g404a74b81, commit 404a74b810f2932712740ac0c82c6d6b4fb93b7a. All 192 main evaluations and all 144 bubble subsystem evaluations completed successfully.

## What increasing personalization does

Each cell below gives whole system phi_s, followed by partition_score in parentheses. A null partition score means that PyPhi found no partition to evaluate.

### Personalization toward self echo

| n | IIT | Gamma | Consensus (d = 0) | Single dissent (d = 1) | Paired dissent (d = 2) |
|---:|---|---:|---:|---:|---:|
| 6 | 2026 | 0.00 | 0.4440 (0.09724) | 0.4440 (0.09724) | 0.4440 (0.09724) |
| 6 | 2026 | 0.25 | 0.4440 (0.04480) | 0.7258 (0.03456) | 0.6086 (0.02898) |
| 6 | 2026 | 0.50 | 0.4440 (0.02991) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2026 | 0.75 | 0.3595 (0.01712) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2026 | 1.00 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 6 | 2023 | 0.00 | 2.0421 (0.09724) | 2.0421 (0.09724) | 2.0421 (0.09724) |
| 6 | 2023 | 0.25 | 0.9407 (0.04480) | 0.7258 (0.03456) | 0.6086 (0.02898) |
| 6 | 2023 | 0.50 | 0.6281 (0.02991) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2023 | 0.75 | 0.3595 (0.01712) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2023 | 1.00 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 16 | 2026 | 0.00 | 1.1840 (0.01132) | 1.1840 (0.01132) | 1.1840 (0.01132) |
| 16 | 2026 | 0.25 | 0.3840 (0.00267) | 0.2270 (0.00164) | 0.1983 (0.00138) |
| 16 | 2026 | 0.50 | 0.2833 (0.00197) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 16 | 2026 | 0.75 | 0.2359 (0.00164) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 16 | 2026 | 1.00 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 20 | 2026 | 0.00 | 1.3278 (0.00582) | 1.3278 (0.00582) | 1.3278 (0.00582) |
| 20 | 2026 | 0.25 | 0.2397 (0.00105) | 0.1416 (0.00063) | 0.1237 (0.00054) |
| 20 | 2026 | 0.50 | 0.1849 (0.00081) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 20 | 2026 | 0.75 | 0.1780 (0.00078) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 20 | 2026 | 1.00 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |

### Personalization toward majority

| n | IIT | Gamma | Consensus (d = 0) | Single dissent (d = 1) | Paired dissent (d = 2) |
|---:|---|---:|---:|---:|---:|
| 6 | 2026 | 0.00 | 0.4440 (0.09724) | 0.4440 (0.09724) | 0.4440 (0.09724) |
| 6 | 2026 | 0.25 | 0.4440 (0.05263) | 0.0753 (0.01507) | 0.5457 (0.02599) |
| 6 | 2026 | 0.50 | 0.4440 (0.02565) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2026 | 0.75 | 0.1414 (0.00707) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2026 | 1.00 | 0.0000 (0.00000) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2023 | 0.00 | 2.0421 (0.09724) | 2.0421 (0.09724) | 2.0421 (0.09724) |
| 6 | 2023 | 0.25 | 1.1052 (0.05263) | 0.0753 (0.01507) | 0.5457 (0.02599) |
| 6 | 2023 | 0.50 | 0.5129 (0.02565) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2023 | 0.75 | 0.1414 (0.00707) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 6 | 2023 | 1.00 | 0.0000 (0.00000) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 16 | 2026 | 0.00 | 1.1840 (0.01132) | 1.1840 (0.01132) | 1.1840 (0.01132) |
| 16 | 2026 | 0.25 | 0.3333 (0.00231) | 0.1323 (0.00092) | 0.1787 (0.00124) |
| 16 | 2026 | 0.50 | 0.0800 (0.00056) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 16 | 2026 | 0.75 | 0.0091 (0.00006) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 16 | 2026 | 1.00 | 0.0000 (0.00000) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 20 | 2026 | 0.00 | 1.3278 (0.00582) | 1.3278 (0.00582) | 1.3278 (0.00582) |
| 20 | 2026 | 0.25 | 0.2007 (0.00088) | 0.0797 (0.00035) | 0.1076 (0.00047) |
| 20 | 2026 | 0.50 | 0.0381 (0.00017) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 20 | 2026 | 0.75 | 0.0030 (0.00001) | 0.0000 (0.00000) | 0.0000 (0.00000) |
| 20 | 2026 | 1.00 | 0.0000 (0.00000) | 0.0000 (0.00000) | 0.0000 (0.00000) |

Under IIT 4.0 (2026), a small amount of self echo raises integration during dissent at n = 6. With one dissenter, gamma = 0.25 raises phi_s from 0.4440 to 0.7258. The partition_score nevertheless falls from 0.09724 to 0.03456. Consensus can conceal this change: the 2026 consensus value at n = 6 remains 0.4440 through gamma = 0.50 under both personalized rules, while its partition_score declines. Under the 2023 measure, consensus integration falls from 2.0421 to 0.9407 for self echo and to 1.1052 for majority already at gamma = 0.25.

Could the 2026 limit on phi_s account for the later collapse? Both versions agree on whether integration is positive or zero in all 48 comparisons at n = 6, even though their numerical values differ by as much as 1.5981. The collapse therefore appears under both versions.

The larger systems lose integration sooner. At n = 20, self echo with gamma = 0.25 reduces phi_s from 1.3278 to 0.2397 at consensus and to 0.1416 with one dissenter. At gamma = 0.50, all tested dissent states under both personalized rules have zero whole system integration at every size. At gamma = 1, no main evaluation has positive whole system integration.

### Where the integration is lost

The threshold gamma* is the first point along the sampled sweep at which a specified loss occurs. Two losses are recorded: whole system phi_s falling below half of its own value at gamma = 0, and whole system phi_s reaching zero during dissent (defined numerically as phi_s of at most 0.000000001). Starting from the first interval of the main grid in which the loss occurs, the study repeatedly halves that interval: seven times at n = 6, four times at n = 16, and three times at n = 20.

| n | IIT | Personalization | Consensus half | Single dissent half | Single dissent zero | Paired dissent half | Paired dissent zero |
|---:|---|---|---|---|---|---|---|
| 6 | 2026 | Self echo | 0.8516 to 0.8535 | 0.3262 to 0.3281 | 0.3770 to 0.3789 | 0.3125 to 0.3145 | 0.3125 to 0.3145 |
| 6 | 2026 | Majority | 0.6719 to 0.6738 | 0.2129 to 0.2148 | 0.3770 to 0.3789 | 0.3750 to 0.3770 | 0.3770 to 0.3789 |
| 6 | 2023 | Self echo | 0.2090 to 0.2109 | 0.1816 to 0.1836 | 0.3770 to 0.3789 | 0.1504 to 0.1523 | 0.3125 to 0.3145 |
| 6 | 2023 | Majority | 0.2910 to 0.2930 | 0.1191 to 0.1211 | 0.3770 to 0.3789 | 0.1406 to 0.1426 | 0.3770 to 0.3789 |
| 16 | 2026 | Self echo | 0.1250 to 0.1406 | 0.1094 to 0.1250 | 0.3750 to 0.3906 | 0.1094 to 0.1250 | 0.3125 to 0.3281 |
| 16 | 2026 | Majority | 0.1250 to 0.1406 | 0.0938 to 0.1094 | 0.3750 to 0.3906 | 0.1094 to 0.1250 | 0.3750 to 0.3906 |
| 20 | 2026 | Self echo | 0.0312 to 0.0625 | 0.0625 to 0.0938 | 0.3750 to 0.4062 | 0.0312 to 0.0625 | 0.3125 to 0.3438 |
| 20 | 2026 | Majority | 0.0312 to 0.0625 | 0.0312 to 0.0625 | 0.3750 to 0.4062 | 0.0312 to 0.0625 | 0.3750 to 0.4062 |

Bisection gives a numerical interval for each threshold. The search assumes a single crossing inside the initial interval. None of the 40 curves returned above its threshold at a later point of the main grid.

At n = 6, dissent under self echo reaches zero near gamma = 0.378 for one dissenter and near gamma = 0.313 for two dissenters. These zero crossings are much less sensitive to system size than the loss of half the integration. At n = 20, every tested state falls below half between gamma = 0.0312 and gamma = 0.0938. In this larger system, measuring only complete collapse would miss a substantial earlier loss.

The maximal complexes show the accompanying fragmentation. At n = 6 and gamma = 0, all six units form one complex in every state and under both versions of IIT. With self echo at gamma = 0.50 and one dissenter, the 2026 maximal complex contains only units 2 and 5, with phi_s = 0.1013. With pure self echo, each maximal complex is a single unit.

## Whether recommendations reconnect two bubbles

Each cell below gives whole system phi_s, followed in parentheses by the integration of bubble A and bubble B as separate subsystems.

| n | IIT | Arrangement | Consensus (d = 0) | Single dissent (d = 1) | Paired dissent (d = 2) |
|---:|---|---|---:|---:|---:|
| 6 | 2026 | Separate, majority | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) |
| 6 | 2026 | Separate, parity | 0.0000 (0.2220, 0.2220) | 0.0000 (0.0000, 0.2220) | 0.0000 (0.0000, 0.0000) |
| 6 | 2026 | One way, k = 1 | 0.0000 (0.0000, 0.2220) | 0.0000 (0.0000, 0.2220) | 0.0000 (0.0000, 0.0000) |
| 6 | 2026 | One way, k = 2 | 0.0000 (0.2220, 0.2220) | 0.0000 (0.0000, 0.2220) | 0.0000 (0.2220, 0.0000) |
| 6 | 2026 | Reciprocal, k = 1 | 0.2078 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) |
| 6 | 2026 | Reciprocal, k = 2 | 0.4440 (0.2220, 0.2220) | 0.4440 (0.0000, 0.0000) | 0.4440 (0.2220, 0.2220) |
| 6 | 2023 | Separate, majority | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) |
| 6 | 2023 | Separate, parity | 0.0000 (0.6944, 0.6944) | 0.0000 (0.0000, 0.6944) | 0.0000 (0.0000, 0.0000) |
| 6 | 2023 | One way, k = 1 | 0.0000 (0.0000, 0.6944) | 0.0000 (0.0000, 0.6944) | 0.0000 (0.0000, 0.0000) |
| 6 | 2023 | One way, k = 2 | 0.0000 (0.3945, 0.6944) | 0.0000 (0.0000, 0.6944) | 0.0000 (0.3945, 0.0000) |
| 6 | 2023 | Reciprocal, k = 1 | 0.2078 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) |
| 6 | 2023 | Reciprocal, k = 2 | 1.3614 (0.3945, 0.3945) | 1.3614 (0.0000, 0.0000) | 1.3614 (0.3945, 0.3945) |
| 16 | 2026 | Separate, majority | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) |
| 16 | 2026 | Separate, parity | 0.0000 (0.5920, 0.5920) | 0.0000 (0.5920, 0.5920) | 0.0000 (0.5920, 0.5920) |
| 16 | 2026 | One way, k = 1 | 0.0000 (0.5920, 0.5920) | 0.0000 (0.5920, 0.5920) | 0.0000 (0.5920, 0.5920) |
| 16 | 2026 | One way, k = 2 | 0.0000 (0.5920, 0.5920) | 0.0000 (0.5920, 0.5920) | 0.0000 (0.5920, 0.5920) |
| 16 | 2026 | Reciprocal, k = 1 | 0.4076 (0.5920, 0.5920) | 0.4076 (0.5920, 0.5920) | 0.4076 (0.5920, 0.5920) |
| 16 | 2026 | Reciprocal, k = 2 | 0.8151 (0.2537, 0.2537) | 0.8151 (0.2537, 0.2537) | 0.8151 (0.2537, 0.2537) |
| 20 | 2026 | Separate, majority | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) | 0.0000 (0.0000, 0.0000) |
| 20 | 2026 | Separate, parity | 0.0000 (0.7400, 0.7400) | 0.0000 (0.7400, 0.7400) | 0.0000 (0.7400, 0.7400) |
| 20 | 2026 | One way, k = 1 | 0.0000 (0.7400, 0.7400) | 0.0000 (0.7400, 0.7400) | 0.0000 (0.7400, 0.7400) |
| 20 | 2026 | One way, k = 2 | 0.0000 (0.7400, 0.7400) | 0.0000 (0.7400, 0.7400) | 0.0000 (0.7400, 0.7400) |
| 20 | 2026 | Reciprocal, k = 1 | 0.3320 (0.7400, 0.7400) | 0.3320 (0.7400, 0.7400) | 0.3320 (0.7400, 0.7400) |
| 20 | 2026 | Reciprocal, k = 2 | 0.6639 (0.7400, 0.7400) | 0.6639 (0.7400, 0.7400) | 0.6639 (0.7400, 0.7400) |

Separate bubbles have zero whole system integration in all 24 evaluations. When their internal rule is majority, neither complete bubble is integrated either, although smaller groups sometimes form complexes at n = 6. When their internal rule is parity at n = 16 or n = 20, each separate bubble retains phi_s of 0.5920 or 0.7400, respectively.

One way recommendations leave whole system integration at zero in all 24 evaluations, with either one or two recommendations. Information then travels from B to A and never returns. The receiving bubble can still be integrated internally. For example, at n = 20 both bubbles retain an internal value of 0.7400 even though the twenty units together have zero integration.

Reciprocal recommendations restore positive whole system integration in 20 of 24 evaluations. One reciprocal bridge succeeds in 8 of 12, and two reciprocal bridges succeed in all 12. All four failures with one reciprocal bridge occur at n = 6: single dissent and paired dissent, under each version of IIT. At n = 6, two reciprocal bridges give a parity transformation in which all six output coordinates vary independently (rank 6 over binary arithmetic); the rank is 4 with one reciprocal bridge.

At n = 16, whole system phi_s is 0.4076 with one reciprocal bridge and 0.8151 with two. At n = 20, the corresponding values are 0.3320 and 0.6639. Doubling the bridges therefore doubles whole system integration at these larger sizes. Even with two bridges, however, integration remains below that of the fully shared parity ring, which gives 1.1840 at n = 16 and 1.3278 at n = 20. At n = 20 with one reciprocal bridge, each individual bubble also has a higher value (0.7400) than the combined system (0.3320), so a positive whole system value does not by itself imply that all participants belong to one maximal group.

These results apply to the binary update rules and selected states tested here. Within this model, showing members of one group what another group thinks leaves the two groups causally divided unless information also returns. With two reciprocal connections, every tested state has positive whole system integration.

## Running the study

From the repository root, run:

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_algorithmic_personalization_filter_bubble_divergence/study.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_algorithmic_personalization_filter_bubble_divergence
```

The first command writes `results/summary.json`. The second recomputes the results and compares them with that file.
