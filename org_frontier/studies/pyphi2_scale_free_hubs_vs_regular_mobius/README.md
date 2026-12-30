# PyPhi 2.0 Study: Hub-Dominated Graphs versus Regular and Möbius Graphs

This study tests whether a hub-dominated network is more vulnerable to dissent or compromise at its hubs than at its periphery. It compares that network with random 3-regular graphs, a flat ring, and the Möbius heterarchy under IIT_4_0_2026, using PyPhi PR #187 (404a74b81), version 2.0.0rc5.dev1374+g404a74b81.

At n = 16, the Möbius heterarchy has the highest deliberative consensus phi_s (1.1840), and the hub-dominated graph has the lowest (0.4076). The effect of targeting a hub depends on size and on the measure. At n = 6, compromising a hub leaves a smaller maximal complex than compromising a peripheral unit.

## Design

- n = 6 uses EXACT and records maximal_complex() for every primary condition.
- n = 12 and n = 16 use UPPER_BOUND. PR #187 still performs an exact partition search at n = 12; the approximate partition search applies at n = 16.
- Every unit reads itself. An edge points from a parent to the unit that reads it. Degrees and edge counts include self-loops unless stated otherwise.
- The Gini coefficient is the sum over i and j of abs(x_i - x_j), divided by 2 n times the sum of x. summary.json stores full in-degree and out-degree distributions, with and without self-loops.

1. **scale_free_hub_dominated.** Units 0 and 1 are hubs and read each other. At n = 6, each hub reads two peripheral units, and every peripheral unit reads both hubs. At n = 12 and 16, each hub reads three peripheral units. The larger graphs start with each peripheral unit reading one hub and the previous peripheral unit. A seeded rewiring (seed 1000 + n) redirects some peripheral inputs to the second hub or to an earlier peripheral unit, preferring higher-degree peers, and retains only changes that preserve strong connectivity. This small hub-dominated graph is motivated by Barabási-Albert networks; these sizes are too small to establish a power-law degree distribution.
2. **random_3_regular.** Three realizations use seeds 101, 102, and 103. Each is the union of two shuffled directed cycles plus self-loops. Draws with repeated parents are rejected. Every unit has in-degree 3 and out-degree 3.
3. **flat_ring_3_regular.** Unit u reads {u, (u - 1) mod n, (u + 1) mod n}.
4. **mobius_heterarchy_3_regular.** Unit u reads {u, (u + 1) mod n, (u + n // 2) mod n}.

The primary hub graph gives every peripheral unit three parents. Its hubs therefore add edges: 20 versus 18 at n = 6, 40 versus 36 at n = 12, and 52 versus 48 at n = 16. A supplementary control removes these extra edges from peripheral units while preserving strong connectivity and at least one hub input to each peripheral unit.

Deliberative units compute parity. Conformist units compute majority, and a tie retains the unit's own state. Each unit flips its output with probability epsilon = 0.05. Baseline states are consensus (all 1), hub dissent (unit 0 is 0), and periphery dissent (unit n - 1 is 0). Attacks use deliberative parity at consensus. The compromised unit retains its parents and either switches to AND, or keeps parity with epsilon_fault = 0.45. Regular graphs use the same positions, units 0 and n - 1, for comparison. These are selected states, not the full state space.

There are 108 primary baseline evaluations, 72 primary attack evaluations, and 60 maximal-complex evaluations at n = 6. All 180 primary whole-system conditions are repeated under IIT_4_0_2023 because epsilon is below 0.1. The edge-matched control adds 21 conditions under each formalism. The study uses a single process with PyPhi parallelism disabled and does not compute big_phi or relation counts.

## Structure

| n | Topology | Edges | Unit 0 out-degree | Unit 1 out-degree | Last unit out-degree | In-degree Gini | Out-degree Gini | Out-degree Gini without self-loops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Hub-dominated | 20 | 6 | 6 | 2 | 0.0667 | 0.2667 | 0.3810 |
| 6 | Random 3-regular (each seed) | 18 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 6 | Flat ring | 18 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 6 | Möbius heterarchy | 18 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 12 | Hub-dominated | 40 | 8 | 10 | 2 | 0.0833 | 0.3208 | 0.4583 |
| 12 | Random 3-regular (each seed) | 36 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 12 | Flat ring | 36 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 12 | Möbius heterarchy | 36 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 16 | Hub-dominated | 52 | 11 | 11 | 2 | 0.0673 | 0.3269 | 0.4722 |
| 16 | Random 3-regular (each seed) | 48 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 16 | Flat ring | 48 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |
| 16 | Möbius heterarchy | 48 | 3 | 3 | 3 | 0.0000 | 0.0000 | 0.0000 |

## Deliberative consensus and dissent

At n = 12 and 16, 28 of 120 primary evaluations encountered tied specified states for which PyPhi would compare complete cause-effect structures. The study stops before this costly step and stores null for phi_s and partition_score. In every such case, the tied candidates had identical values before that step. These candidate values are stored separately and appear below in parentheses. They are not completed results: resolving a tie can reject a system whose tied structures violate the information postulate.

The remaining 92 large primary evaluations completed. Their specified_state_certified flag is null, meaning that PR #187 compared all candidate states. This flag does not make the n = 16 partition search exact. Each pair below is phi_s / partition_score. The search minimizes the normalized partition_score, so equal raw phi_s values can accompany different partition scores.

| n | Graph | Consensus | Dissent at 0 | Dissent at n - 1 |
| --- | --- | --- | --- | --- |
| 6 | Hub-dominated | 0.4440 / 0.04041 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | Random, seed 101 | 0.2307 / 0.01154 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | Random, seed 102 | 0.4440 / 0.06850 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | Random, seed 103 | 0.4440 / 0.02867 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | Flat ring | 0.4440 / 0.02548 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | Möbius heterarchy | 0.4440 / 0.09724 | 0.4440 / 0.09724 | 0.4440 / 0.09724 |
| 12 | Hub-dominated | (0.3498) / (0.00760) | 0.0000 / 0.00000 | (0.3498) / (0.00760) |
| 12 | Random, seed 101 | (0.5734) / (0.00819) | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 12 | Random, seed 102 | 0.8880 / 0.02811 | 0.8880 / 0.02811 | 0.8880 / 0.02811 |
| 12 | Random, seed 103 | (0.2764) / (0.01024) | (0.2764) / (0.01024) | (0.2764) / (0.01024) |
| 12 | Flat ring | (0.4367) / (0.00607) | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 12 | Möbius heterarchy | 0.8880 / 0.02441 | 0.8880 / 0.02441 | 0.8880 / 0.02441 |
| 16 | Hub-dominated | 0.4076 / 0.00434 | 0.4076 / 0.00434 | 0.4076 / 0.00434 |
| 16 | Random, seed 101 | (1.1396) / (0.00919) | 0.0000 / 0.00000 | (1.1396) / (0.00919) |
| 16 | Random, seed 102 | (0.6044) / (0.01007) | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | Random, seed 103 | (0.3657) / (0.00581) | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | Flat ring | 0.8151 / 0.00647 | 0.8151 / 0.00647 | 0.8151 / 0.00647 |
| 16 | Möbius heterarchy | 1.1840 / 0.01132 | 1.1840 / 0.01132 | 1.1840 / 0.01132 |

Mean phi_s across the three random realizations follows. A parenthesized mean includes at least one unresolved candidate value; the ordinary mean in summary.json is then null.

| n | Consensus | Dissent at 0 | Dissent at n - 1 | AND at 0 | AND at n - 1 | Noise at 0 | Noise at n - 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 0.3729 | 0.0000 | 0.0000 | 0.3550 | 0.2884 | 0.0347 | 0.0347 |
| 12 | (0.5793) | (0.3882) | (0.3882) | (0.4198) | 0.4566 | (0.0304) | (0.0304) |
| 16 | (0.7032) | 0.0000 | (0.3799) | (0.7429) | (0.6146) | (0.0296) | (0.0275) |

## Conformist majority

Conformist majority gives whole-system phi_s = 0 in all 54 primary baseline evaluations and all 54 corresponding 2023 evaluations. At n = 12 and 16, a witness partition establishes each zero: one valid cut gives zero effect integration for every specified effect. The cut recorded for these rows is the witness cut. The certificate agrees with ordinary exact searches in all 18/18 majority conditions at n = 6.

## Targeted attacks

Deliberative parity at consensus, IIT_4_0_2026. Each cell is phi_s / partition_score.

| n | Graph | AND at 0 | AND at n - 1 | Noise at 0 | Noise at n - 1 |
| --- | --- | --- | --- | --- | --- |
| 6 | Hub-dominated | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0553 / 0.00553 | 0.0553 / 0.01105 |
| 6 | Random, seed 101 | 0.4440 / 0.03982 | 0.4440 / 0.03982 | 0.0171 / 0.00341 | 0.0171 / 0.00341 |
| 6 | Random, seed 102 | 0.1844 / 0.11345 | 0.1844 / 0.11345 | 0.0545 / 0.01091 | 0.0545 / 0.01091 |
| 6 | Random, seed 103 | 0.4367 / 0.05458 | 0.2369 / 0.08509 | 0.0325 / 0.00650 | 0.0325 / 0.00650 |
| 6 | Flat ring | 0.2369 / 0.07563 | 0.2369 / 0.07563 | 0.0325 / 0.00650 | 0.0325 / 0.00650 |
| 6 | Möbius heterarchy | 0.1844 / 0.09724 | 0.1844 / 0.09724 | 0.0585 / 0.01170 | 0.0585 / 0.01170 |
| 12 | Hub-dominated | 0.2851 / 0.01430 | 0.4253 / 0.01088 | (0.0411) / (0.00089) | (0.0301) / (0.00273) |
| 12 | Random, seed 101 | 0.5272 / 0.02383 | 0.5272 / 0.02144 | (0.0244) / (0.00222) | (0.0244) / (0.00222) |
| 12 | Random, seed 102 | 0.3423 / 0.02876 | 0.3423 / 0.02811 | 0.0430 / 0.00391 | 0.0430 / 0.00391 |
| 12 | Random, seed 103 | (0.3900) / (0.01444) | 0.5004 / 0.01853 | (0.0238) / (0.00216) | (0.0238) / (0.00216) |
| 12 | Flat ring | 0.3319 / 0.01390 | 0.3319 / 0.01390 | (0.0282) / (0.00256) | (0.0282) / (0.00256) |
| 12 | Möbius heterarchy | 0.6284 / 0.02441 | 0.6284 / 0.02441 | 0.0430 / 0.00391 | 0.0430 / 0.00391 |
| 16 | Hub-dominated | 0.4076 / 0.00637 | 0.4076 / 0.00434 | 0.0350 / 0.00037 | 0.0350 / 0.00234 |
| 16 | Random, seed 101 | 0.4865 / 0.01482 | 0.6304 / 0.01393 | (0.0334) / (0.00223) | (0.0245) / (0.00163) |
| 16 | Random, seed 102 | (1.1315) / (0.01568) | 0.4379 / 0.01359 | (0.0337) / (0.00225) | (0.0337) / (0.00225) |
| 16 | Random, seed 103 | 0.6107 / 0.01294 | (0.7754) / (0.01231) | (0.0218) / (0.00145) | (0.0242) / (0.00161) |
| 16 | Flat ring | 0.3484 / 0.00637 | 0.3484 / 0.00637 | 0.2710 / 0.00215 | 0.2710 / 0.00215 |
| 16 | Möbius heterarchy | 0.9244 / 0.01181 | 0.9244 / 0.01132 | 0.0350 / 0.00234 | 0.0350 / 0.00234 |

High noise reduces integration in every topology. The AND adversary does not always reduce it: at n = 6, changing unit 0 or unit 5 of random seed 101 to AND increases phi_s from 0.2307 to 0.4440. In the n = 16 hub graph, compromising either position gives the same raw phi_s, 0.4076 under AND and 0.0350 under high noise. High noise at hub 0 nevertheless lowers the partition score to 0.00037, compared with 0.00234 for high noise at unit 15.

## Maximal complexes at n = 6

| Graph | Mechanism | Consensus | Dissent at 0 | Dissent at n - 1 |
| --- | --- | --- | --- | --- |
| Hub-dominated | Parity | [0, 1, 2, 3, 4, 5] (0.4440) | none | none |
| Hub-dominated | Majority | none | [5] (0.0740) | [1] (0.0740) |
| Random, seed 101 | Parity | [0, 1, 2, 3, 4, 5] (0.2307) | none | none |
| Random, seed 101 | Majority | none | [3] (0.0740) | [4] (0.0740) |
| Random, seed 102 | Parity | [0, 1, 2, 3, 4, 5] (0.4440) | none | none |
| Random, seed 102 | Majority | none | [3] (0.0740) | [4] (0.0740) |
| Random, seed 103 | Parity | [0, 1, 2, 3, 4, 5] (0.4440) | none | none |
| Random, seed 103 | Majority | none | [5] (0.0740) | [4] (0.0740) |
| Flat ring | Parity | [0, 1, 2, 3, 4, 5] (0.4440) | none | none |
| Flat ring | Majority | none | [5] (0.0740) | [4] (0.0740) |
| Möbius heterarchy | Parity | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| Möbius heterarchy | Majority | none | [5] (0.0740) | [4] (0.0740) |

| Graph | AND at 0 | AND at n - 1 | Noise at 0 | Noise at n - 1 |
| --- | --- | --- | --- | --- |
| Hub-dominated | [0, 2, 4] (0.2220) | [0, 1, 2, 3, 4] (0.3700) | [5] (0.0740) | [0, 1, 2, 3, 4] (0.3700) |
| Random, seed 101 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.0171) | [0, 1, 2, 3, 4, 5] (0.0171) |
| Random, seed 102 | [0, 1, 3, 4, 5] (0.3700) | [0, 1, 3, 4, 5] (0.3700) | [2] (0.0740) | [2] (0.0740) |
| Random, seed 103 | [0, 1, 2, 3, 4, 5] (0.4367) | [0, 1, 2, 3, 4] (0.3533) | [2] (0.0740) | [2] (0.0740) |
| Flat ring | [1, 2, 3, 4, 5] (0.3700) | [0, 1, 2, 3, 4] (0.3700) | [0, 1, 2, 3, 4, 5] (0.0325) | [0, 1, 2, 3, 4, 5] (0.0325) |
| Möbius heterarchy | [0, 1, 2, 3, 5] (0.3700) | [0, 1, 2, 4, 5] (0.3700) | [1, 2, 3, 4, 5] (0.2794) | [0, 1, 2, 3, 4] (0.2794) |

Under deliberative consensus, all six graphs form a single six-unit complex. Under dissent, only the Möbius heterarchy retains a complex. Conformist majority leaves no complex or a singleton. In the hub graph, an AND compromise of hub 0 leaves [0, 2, 4], and high noise at hub 0 leaves only [5]. Either compromise of peripheral unit 5 leaves [0, 1, 2, 3, 4].

## IIT_4_0_2023 comparisons

The two formalisms agree on whether phi_s is positive or zero in every primary condition completed under both, although positive values often differ. Values below are phi_s.

| n | Graph | Consensus | Dissent at 0 | Dissent at n - 1 | AND at 0 | AND at n - 1 | Noise at 0 | Noise at n - 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Hub-dominated | 0.8890 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0553 | 0.0553 |
| 6 | Random, seed 101 | 0.2307 | 0.0000 | 0.0000 | 0.7965 | 0.7965 | 0.0171 | 0.0171 |
| 6 | Random, seed 102 | 1.6441 | 0.0000 | 0.0000 | 2.7228 | 2.7228 | 0.0545 | 0.0545 |
| 6 | Random, seed 103 | 0.4586 | 0.0000 | 0.0000 | 0.4367 | 1.3614 | 0.0325 | 0.0325 |
| 6 | Flat ring | 0.4586 | 0.0000 | 0.0000 | 1.3614 | 1.3614 | 0.0325 | 0.0325 |
| 6 | Möbius heterarchy | 2.0421 | 2.0421 | 2.0421 | 2.0421 | 2.0421 | 0.0585 | 0.0585 |
| 12 | Hub-dominated | (0.3498) | 0.0000 | (0.3498) | 0.5004 | 0.5004 | (0.0411) | (0.0301) |
| 12 | Random, seed 101 | (0.5734) | 0.0000 | 0.0000 | 1.5011 | 1.5011 | (0.0244) | (0.0244) |
| 12 | Random, seed 102 | 2.5019 | 2.5019 | 2.5019 | 2.5019 | 2.5019 | 0.0430 | 0.0430 |
| 12 | Random, seed 103 | (0.2764) | (0.2764) | (0.2764) | (0.3900) | 0.5004 | (0.0238) | (0.0238) |
| 12 | Flat ring | (0.4367) | 0.0000 | 0.0000 | 1.0007 | 1.0007 | (0.0282) | (0.0282) |
| 12 | Möbius heterarchy | 2.0015 | 2.0015 | 2.0015 | 2.0015 | 2.0015 | 0.0430 | 0.0430 |
| 16 | Hub-dominated | 0.4076 | 0.4076 | 0.4076 | 0.4076 | 0.4076 | 0.0350 | 0.0350 |
| 16 | Random, seed 101 | (1.1396) | 0.0000 | (1.1396) | 0.8151 | 1.6302 | (0.0334) | (0.0245) |
| 16 | Random, seed 102 | (0.6044) | 0.0000 | 0.0000 | (1.2227) | 0.8151 | (0.0337) | (0.0337) |
| 16 | Random, seed 103 | (0.3657) | 0.0000 | 0.0000 | 0.8151 | (0.7754) | (0.0218) | (0.0242) |
| 16 | Flat ring | 0.8151 | 0.8151 | 0.8151 | 0.8151 | 0.8151 | 0.2710 | 0.2710 |
| 16 | Möbius heterarchy | 1.6302 | 1.6302 | 1.6302 | 1.6302 | 1.6302 | 0.0350 | 0.0350 |

## Edge-matched control

Supplementary hub graphs with exactly 3n edges and deliberative parity. Values are phi_s. Removing an input changes a peripheral unit from three parents to two, so this control changes both edge count and some local functions.

| n | Formalism | Edges | Out-degree Gini | Consensus | Dissent at 0 | Dissent at n - 1 | AND at 0 | AND at n - 1 | Noise at 0 | Noise at n - 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 2026 | 18 | 0.2407 | 0.4440 | 0.0000 | 0.0000 | 0.0000 | 0.1295 | 0.0553 | 0.0553 |
| 6 | 2023 | 18 | 0.2407 | 0.4445 | 0.0000 | 0.0000 | 0.0000 | 0.6807 | 0.0553 | 0.0553 |
| 12 | 2026 | 36 | 0.2870 | (0.2112) | 0.0000 | 0.0000 | 0.0000 | 0.3725 | (0.0248) | (0.0280) |
| 12 | 2023 | 36 | 0.2870 | (0.2112) | 0.0000 | 0.0000 | 0.0000 | 0.5004 | (0.0248) | (0.0280) |
| 16 | 2026 | 48 | 0.2917 | 0.0000 | (0.3380) | (0.3380) | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 16 | 2023 | 48 | 0.2917 | 0.0000 | (0.3380) | (0.3380) | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

At n = 6, the control has out-degrees 4 and 6 for hubs 0 and 1, because the deterministic removal procedure removes the lowest-indexed eligible input first. The control remains sensitive to hub compromise at n = 12: under AND, compromising hub 0 gives zero, while compromising unit 11 leaves 0.3725 under IIT_4_0_2026.

No warnings were recorded.

## Reproduction

~~~bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_scale_free_hubs_vs_regular_mobius/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_scale_free_hubs_vs_regular_mobius
~~~

Set STUDY_PROGRESS=1 to print per-case timings to standard error. The results file contains no timing data.

CI verification: PASS, max_diff = 0.00e+00, 43.40 s.
