# PyPhi 2.0 Study: Community Modularity and Bridges

This study measures how directed Newman modularity Q relates to system integrated information phi_s as isolated communities are connected by reciprocal bridges. Every unit has exactly three distinct inputs. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81, version 2.0.0rc5.dev1374+g404a74b81).

## Design

| n | Fixed communities | Whole-system solver | Complex analysis |
|---|---|---|---|
| 6 | {0..2}, {3..5} | EXACT | maximal_complex() and complexes() |
| 8 | {0..3}, {4..7} | EXACT | skipped |
| 16 | {0..3}, {4..7}, {8..11}, {12..15} | UPPER_BOUND | not computed |
| 20 | {0..4}, {5..9}, {10..14}, {15..19} | UPPER_BOUND | not computed |

The n = 6 case provides fast exact complex analysis. At n = 8, a probe of maximal_complex() for deliberative parity on the full Möbius ring at d = 1 took 3.28 seconds, exceeding the 2-second threshold, so complex analysis is skipped for all n = 8 conditions.

Within a community of size m, local unit i initially reads itself, (i + 1) mod m, and the antipodal unit (i + m // 2) mod m. For n = 6, each community has m = 3 and no distinct antipode, so it reads all three members. A reciprocal bridge between units a and b in different communities makes a read b and b read a. Each endpoint replaces its antipodal input, or its local (i + 2) mod 3 input when m = 3. No unit is an endpoint of more than one bridge.

- b0_isolated: no cross-community links.
- b1_minimal_ring_bridges: one reciprocal pair between each adjacent pair of communities. At n = 16 and 20, the boundaries are C0 and C1, C1 and C2, C2 and C3, and C3 and C0. For boundary c, local unit 0 of Cc pairs with local unit 1 of C((c + 1) mod 4). At n = 6 and 8, local unit 0 of each community pairs with local unit 0 of the other.
- b2_double_ring_bridges: b1 plus a second reciprocal pair on every boundary. The second pair uses local indices 2 and 3 at n = 16 and 20, and local index 2 in both communities at n = 6 and 8.
- b3_all_pairs_bridges: one reciprocal pair between every pair of communities. At n = 16 and 20 this is b1 plus the diagonals C0 and C2, and C1 and C3, using local index 2 at each endpoint. At n = 6 and 8 there is only one pair of communities, so b3 is exactly the same graph as b1. It is retained and marked duplicate_of in the JSON.
- b4_full_mobius: unit u reads (u, (u + 1) mod n, (u + n // 2) mod n), across the whole system.

Mechanisms use independent output flips with epsilon = 0.05. deliberative_parity outputs the XOR of its three inputs. conformist_majority outputs the majority of its three inputs. At d = 0 every unit is 1. At d = 1 unit 0 is 0 and every other unit is 1. These are two selected states, not an enumeration of the state space.

The primary experiment has 80 whole-system evaluations (4 sizes x 5 architectures x 2 mechanisms x 2 states). All 80 are repeated under IIT_4_0_2023 because epsilon < 0.1. Under the primary formalism, the script also evaluates each fixed community as a subsystem with the other units conditioned on the current state. A community subsystem value does not by itself establish a maximal complex, because exclusion can remove overlapping subsystems. big_phi is not computed. The script runs in a single process and clears PyPhi caches after each evaluation.

At n = 16 and 20, the script stops before a specified-state tie escalates to composition and records null. It also records null if a large-system evaluation exceeds 10 seconds. For connected conformist-majority graphs at n = 20, it first seeks a witness partition whose effect integration is zero for every specified effect. Such a partition proves that phi_s is zero; the stored certificate lists the checked effects. If no witness is found, the script falls back to a direct evaluation.

The stored field certified_or_exhaustive follows the convention of earlier campaign studies: it is true when the evaluation completed and PyPhi's specified_state_certified field is not false. In the direct evaluations here, PyPhi returns None for specified_state_certified.

## Directed Newman Modularity

Let A[i, j] = 1 when unit i influences unit j, that is, when j reads i, and let A[i, j] = 0 otherwise. All self-loops are removed: A[i, i] = 0. The partition c is the fixed set of contiguous communities defined above; it is never reoptimized.

    E       = sum_i sum_j A[i, j]
    out[i]  = sum_j A[i, j]
    in[j]   = sum_i A[i, j]
    Q       = (1 / E) * sum_i sum_j (A[i, j] - out[i] * in[j] / E) * delta(c_i, c_j)

Here delta(c_i, c_j) is 1 when i and j belong to the same community and 0 otherwise. This is the directed modularity of Leicht and Newman (2008), "Community Structure in Directed Networks", Physical Review Letters 100, 118703. Self-loops are excluded from A, E, and both degree sequences. Because each unit has three inputs including itself, E = 2n for every graph. Q is computed exactly with fractions and stored both as a fraction and as a decimal. Both mechanisms use the same declared graph, so Q is shared by both mechanisms and both states.

An equivalent community-level expression is

    Q = sum_c [ B[c, c] / E - Out[c] * In[c] / E^2 ]

where B[c, e] counts edges from community c to community e, Out[c] sums row c, and In[c] sums column c.

| n | Architecture | Internal edges | Cross-community edges | Exact Q | Q | Q including self-loops |
|---|---|---|---|---|---|---|
| 6 | b0_isolated | 12 | 0 | 1/2 | 0.500000 | 0.500000 |
| 6 | b1_minimal_ring_bridges | 10 | 2 | 1/3 | 0.333333 | 0.388889 |
| 6 | b2_double_ring_bridges | 8 | 4 | 1/6 | 0.166667 | 0.277778 |
| 6 | b3_all_pairs_bridges | 10 | 2 | 1/3 | 0.333333 | 0.388889 |
| 6 | b4_full_mobius | 4 | 8 | -1/6 | -0.166667 | 0.055556 |
| 8 | b0_isolated | 16 | 0 | 1/2 | 0.500000 | 0.500000 |
| 8 | b1_minimal_ring_bridges | 14 | 2 | 3/8 | 0.375000 | 0.416667 |
| 8 | b2_double_ring_bridges | 12 | 4 | 1/4 | 0.250000 | 0.333333 |
| 8 | b3_all_pairs_bridges | 14 | 2 | 3/8 | 0.375000 | 0.416667 |
| 8 | b4_full_mobius | 6 | 10 | -1/8 | -0.125000 | 0.083333 |
| 16 | b0_isolated | 32 | 0 | 3/4 | 0.750000 | 0.750000 |
| 16 | b1_minimal_ring_bridges | 24 | 8 | 1/2 | 0.500000 | 0.583333 |
| 16 | b2_double_ring_bridges | 16 | 16 | 1/4 | 0.250000 | 0.416667 |
| 16 | b3_all_pairs_bridges | 20 | 12 | 3/8 | 0.375000 | 0.500000 |
| 16 | b4_full_mobius | 12 | 20 | 1/8 | 0.125000 | 0.333333 |
| 20 | b0_isolated | 40 | 0 | 3/4 | 0.750000 | 0.750000 |
| 20 | b1_minimal_ring_bridges | 32 | 8 | 11/20 | 0.550000 | 0.616667 |
| 20 | b2_double_ring_bridges | 24 | 16 | 7/20 | 0.350000 | 0.483333 |
| 20 | b3_all_pairs_bridges | 28 | 12 | 9/20 | 0.450000 | 0.550000 |
| 20 | b4_full_mobius | 16 | 24 | 3/20 | 0.150000 | 0.350000 |

The last column is a sensitivity check only; all subsequent analysis uses Q without self-loops. The architecture labels are not ordered by Q: at n = 16 and 20, b3 has 12 cross-community edges and a higher Q than b2, which has 16. For every size, b0 has the highest Q and b4 the lowest.

## Primary Results under IIT_4_0_2026

PyPhi selects the partition with the smallest normalized partition_score. The raw phi_s and the normalized score therefore need not change together. A null partition_score on a computed row means that PyPhi returned no partition because the system is structurally reducible. "unresolved" means that the evaluation stopped before tie escalation, and both values are stored as null.

### n = 6, deliberative parity, EXACT

| Architecture | Q | d = 0 phi_s | d = 0 partition_score | d = 1 phi_s | d = 1 partition_score |
|---|---|---|---|---|---|
| b0_isolated | 0.500000 | 0.00000000 | null | 0.00000000 | null |
| b1_minimal_ring_bridges | 0.333333 | 0.20777591 | 0.0122221124 | 0.20777591 | 0.0122221124 |
| b2_double_ring_bridges | 0.166667 | 0.44400349 | 0.0756327404 | 0.44400349 | 0.0756327404 |
| b3_all_pairs_bridges | 0.333333 | 0.20777591 | 0.0122221124 | 0.20777591 | 0.0122221124 |
| b4_full_mobius | -0.166667 | 0.44400349 | 0.0972420948 | 0.44400349 | 0.0972420948 |

### n = 8, deliberative parity, EXACT

| Architecture | Q | d = 0 phi_s | d = 0 partition_score | d = 1 phi_s | d = 1 partition_score |
|---|---|---|---|---|---|
| b0_isolated | 0.500000 | 0.00000000 | null | 0.00000000 | null |
| b1_minimal_ring_bridges | 0.375000 | 0.59200465 | 0.0198169979 | 0.59200465 | 0.0198169979 |
| b2_double_ring_bridges | 0.250000 | 0.59200465 | 0.0383954334 | 0.59200465 | 0.0383954334 |
| b3_all_pairs_bridges | 0.375000 | 0.59200465 | 0.0198169979 | 0.59200465 | 0.0198169979 |
| b4_full_mobius | -0.125000 | 0.59200465 | 0.0635510621 | 0.59200465 | 0.0635510621 |

### n = 16, deliberative parity, UPPER_BOUND

| Architecture | Q | d = 0 phi_s | d = 0 partition_score | d = 1 phi_s | d = 1 partition_score |
|---|---|---|---|---|---|
| b0_isolated | 0.750000 | 0.00000000 | null | 0.00000000 | null |
| b1_minimal_ring_bridges | 0.500000 | unresolved | unresolved | 0.00000000 | 0.0000000000 |
| b2_double_ring_bridges | 0.250000 | 1.18400930 | 0.0142502461 | 1.18400930 | 0.0142502461 |
| b3_all_pairs_bridges | 0.375000 | 1.18400930 | 0.0104501805 | 1.18400930 | 0.0104501805 |
| b4_full_mobius | 0.125000 | 1.18400930 | 0.0113210289 | 1.18400930 | 0.0113210289 |

### n = 20, deliberative parity, UPPER_BOUND

| Architecture | Q | d = 0 phi_s | d = 0 partition_score | d = 1 phi_s | d = 1 partition_score |
|---|---|---|---|---|---|
| b0_isolated | 0.750000 | 0.00000000 | null | 0.00000000 | null |
| b1_minimal_ring_bridges | 0.550000 | 0.66391551 | 0.0033195776 | 0.66391551 | 0.0033195776 |
| b2_double_ring_bridges | 0.350000 | 1.32783102 | 0.0065089756 | 1.32783102 | 0.0065089756 |
| b3_all_pairs_bridges | 0.450000 | 1.32783102 | 0.0059014712 | 1.32783102 | 0.0059014712 |
| b4_full_mobius | 0.150000 | 1.32783102 | 0.0058238203 | 1.32783102 | 0.0058238203 |

### Unresolved tie and conformist majority

At n = 16, deliberative parity, b1, d = 0, two specified cause states tie before composition. Both candidates have phi_s = 0.68768471 and partition_score = 0.0053725368. These candidates are stored separately and are not used as final values or in correlations. The same tie occurs under IIT_4_0_2023. The remaining 39 of 40 primary UPPER_BOUND evaluations completed.

Conformist majority gives whole-system phi_s = 0 in all 40 primary conditions and all 40 comparison conditions. Its partition_score is null for isolated communities and 0 for every connected graph.

### Complexes at n = 6

| Mechanism | Architecture | d = 0 complexes (phi) | d = 1 complexes (phi) |
|---|---|---|---|
| deliberative_parity | b0_isolated | [0, 1, 2] (0.222002); [3, 4, 5] (0.222002) | [3, 4, 5] (0.222002) |
| deliberative_parity | b1_minimal_ring_bridges | [0, 1, 2, 3, 4, 5] (0.207776) | [0, 1, 2, 3, 4, 5] (0.207776) |
| deliberative_parity | b2_double_ring_bridges | [0, 1, 2, 3, 4, 5] (0.444003) | [0, 1, 2, 3, 4, 5] (0.444003) |
| deliberative_parity | b3_all_pairs_bridges | [0, 1, 2, 3, 4, 5] (0.207776) | [0, 1, 2, 3, 4, 5] (0.207776) |
| deliberative_parity | b4_full_mobius | [0, 1, 2, 3, 4, 5] (0.444003) | [0, 1, 2, 3, 4, 5] (0.444003) |
| conformist_majority | b0_isolated | none | [1, 2] (0.148001) |
| conformist_majority | b1_minimal_ring_bridges | none | [1] (0.074001); [2] (0.074001); [3] (0.073479) |
| conformist_majority | b2_double_ring_bridges | none | [3] (0.074001); [1] (0.067731); [2] (0.066528) |
| conformist_majority | b3_all_pairs_bridges | none | [1] (0.074001); [2] (0.074001); [3] (0.073479) |
| conformist_majority | b4_full_mobius | none | [3] (0.074001); [5] (0.074001) |

### Community subsystems

Mean phi_s of the fixed community subsets under deliberative parity and IIT_4_0_2026. Each cell lists d = 0 / d = 1. "unresolved" means that at least one community evaluation stopped at a specified-state tie. Across all 240 community evaluations, 23 are unresolved; individual community values remain in the JSON.

| n | b0 | b1 | b2 | b3 | b4 |
|---|---|---|---|---|---|
| 6 | 0.222002 / 0.111001 | 0.000000 / 0.000000 | 0.222002 / 0.222002 | 0.000000 / 0.000000 | 0.000000 / 0.000000 |
| 8 | 0.296002 / 0.296002 | 0.296002 / 0.296002 | 0.296002 / 0.296002 | 0.296002 / 0.296002 | 0.000000 / 0.000000 |
| 16 | 0.296002 / 0.296002 | 0.000000 / 0.000000 | unresolved / unresolved | 0.151408 / 0.151408 | 0.000000 / 0.000000 |
| 20 | 0.370003 / 0.370003 | unresolved / unresolved | 0.156600 / 0.156600 | unresolved / unresolved | 0.000000 / 0.000000 |

## Correlations

Pearson correlations compare Q with phi_s within each size, mechanism, and state. Spearman correlations use average ranks for ties. Unresolved evaluations are excluded. Correlations are undefined when phi_s is constant, as it is for conformist majority. At n = 6 and 8, the unique-graph column removes the duplicate b3 graph.

| n | d | Observations | Pearson Q, phi_s | Spearman Q, phi_s | Pearson, unique graphs | Pearson Q, partition_score | Pearson Q, phi_s (2023) |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 5 | -0.8734 | -0.9733 | -0.8707 | -0.9361 | -0.9588 |
| 6 | 1 | 5 | -0.8734 | -0.9733 | -0.8707 | -0.9361 | -0.9588 |
| 8 | 0 | 5 | -0.5231 | -0.7255 | -0.6172 | -0.9743 | -0.9575 |
| 8 | 1 | 5 | -0.5231 | -0.7255 | -0.6172 | -0.9743 | -0.9575 |
| 16 | 0 | 4 | -0.9258 | -0.7746 | -0.9258 | -0.9152 | -0.9286 |
| 16 | 1 | 5 | -0.8542 | -0.8660 | -0.8542 | -0.8521 | -0.8694 |
| 20 | 0 | 5 | -0.8750 | -0.8944 | -0.8750 | -0.8547 | -0.8750 |
| 20 | 1 | 5 | -0.8750 | -0.8944 | -0.8750 | -0.8547 | -0.8750 |
| all | all | 39 | -0.3675 | -0.3980 | -0.3745 | -0.7751 | -0.7939 |

The partition-score correlation in this table assigns a score of zero to computed structurally reducible systems, whose phi_s is zero. The JSON also stores a separate correlation that excludes those null scores. The pooled row combines different system sizes and both states; the within-size rows are the primary comparison. With only four or five graphs per condition, these correlations are descriptive.

## Comparison with IIT_4_0_2023

Each cell lists deliberative-parity phi_s at d = 0 / d = 1 under IIT_4_0_2023.

| n | b0 | b1 | b2 | b3 | b4 |
|---|---|---|---|---|---|
| 6 | 0.000000 / 0.000000 | 0.207776 / 0.207776 | 1.361389 / 1.361389 | 0.207776 / 0.207776 | 2.042084 / 2.042084 |
| 8 | 0.000000 / 0.000000 | 0.614327 / 0.614327 | 1.228654 / 1.228654 | 0.614327 / 0.614327 | 1.842981 / 1.842981 |
| 16 | 0.000000 / 0.000000 | unresolved / 0.000000 | 2.037785 / 2.037785 | 1.222671 / 1.222671 | 1.630228 / 1.630228 |
| 20 | 0.000000 / 0.000000 | 0.663916 / 0.663916 | 1.327831 / 1.327831 | 1.327831 / 1.327831 | 1.327831 / 1.327831 |

The two formalisms agree on whether each completed evaluation has positive phi_s. All partition scores are identical between the two formalisms, while phi_s differs in 18 of the 80 paired evaluations.

## Interpretation

Isolated deliberative communities preserve locally integrated groups, but the whole system has phi_s = 0. At n = 6 and consensus, the two isolated communities form two separate complexes. Every bridged deliberative graph at n = 6 forms one complex containing all six units, at both states.

Under IIT_4_0_2026, lowering Q raises whole-system deliberative integration and then reaches a plateau. At n = 8, one reciprocal bridge already reaches the plateau value of 0.59200465. At n = 20, one reciprocal bridge per boundary gives 0.66391551, and b2, b3, and b4 all give 1.32783102. At n = 6, 8, and 16 under IIT_4_0_2023, phi_s varies among graphs that share the same 2026 plateau.

The relationship between Q and local integration differs by size. At n = 8, local community integration is positive for every graph except the full Möbius ring. At n = 20, all four isolated communities are integrated, and no community remains integrated on the full Möbius ring. Intermediate b2 at n = 20 retains both maximal whole-system integration and some local integration. At n = 16, b3 has higher Q than b2, the same whole-system phi_s, and positive community values.

Minimal bridging can also leave the system vulnerable to dissent. At n = 16, b1 at d = 1 has whole-system phi_s = 0, whereas b2, b3, and b4 retain their consensus values. Conformist majority never integrates the whole system on any of these graphs, regardless of Q.

## Reproduction

    /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_modular_community_density_vs_bridges/study.py
    /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_modular_community_density_vs_bridges
