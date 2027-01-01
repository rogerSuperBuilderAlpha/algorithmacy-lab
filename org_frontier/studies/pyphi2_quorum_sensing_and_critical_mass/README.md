# PyPhi 2.0 Study: Quorum Sensing and the Critical Mass of Deliberation

This study measures how many deliberative reformers are needed before whole-system integrated information rises, and whether that integration survives disagreement by one reformer. The primary formalism is IIT_4_0_2026 on PyPhi 2.0.0rc5.dev1374+g404a74b81, PR #187 commit 404a74b810f2932712740ac0c82c6d6b4fb93b7a.

## Design

Deliberative reformers compute the odd parity of their three parents. Background units compute either the conjunction (AND) of their three parents, which is canalizing and biased toward 0, or the majority of their three parents. Every unit flips its deterministic output with probability epsilon = 0.05. The AND and parity rules are the same as in the Byzantine fault-tolerance study. Here the parity units are the added population.

- mobius_heterarchy: unit u reads (u, (u+1) mod n, (u+n//2) mod n).
- flat_ring: unit u reads (u, (u-1) mod n, (u+1) mod n).
- spaced_distributed: reformers occupy round(i*n/m_delib) for i = 0, ..., m_delib-1. Python rounds exact halves to the nearest even integer. For example, n = 6 and m_delib = 4 gives [0, 2, 3, 4].
- contiguous_vanguard: reformers occupy [0, 1, ..., m_delib-1].

The state d = 0 is all units at 1, a deterministic fixed point under all three rules. The state d = 1 flips unit 0 to 0. Unit 0 is a reformer under both placements whenever m_delib > 0; at m_delib = 0 it is a background unit. These are two selected states, and the results are not averaged over the full state space.

- n = 6, EXACT: m_delib = 0, 1, 2, 3, 4, 5, 6, with AND and majority backgrounds.
- n = 16, UPPER_BOUND: m_delib = 0, 2, 4, 6, 8, 10, 12, 14, 16, with AND background.
- n = 20, UPPER_BOUND: m_delib = 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, with AND background.

Both topologies, both placements, and both states are evaluated at every size. The endpoints m_delib = 0 and m_delib = n are identical across placements and are retained in both curves. Identical conditions reuse one computation within the same run.

There are 272 primary whole-system evaluations: 112 at n = 6 and 160 at n = 16 and 20. All 112 n = 6 conditions also record maximal_complex(). For every nonempty reformer set, the script records the phi_s of the reformer subset treated as a candidate subsystem, with the remaining units as background. A positive subset value does not by itself mean that the subset survives exclusion. Another 112 evaluations repeat the n = 6 whole-system analysis under IIT_4_0_2023. The study runs in a single process with PyPhi parallelism disabled and does not compute big_phi or relation counts.

The sweep compares fixed assignments of rules. It does not simulate units adopting a new rule over time.

## Whole-system integration

Cells show phi_s at d = 0 / d = 1.

### n = 6, AND background, EXACT

| m_delib | m_delib / n | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0% | 0.0013 / 0.0000 | 0.0013 / 0.0000 | 0.0013 / 0.0000 | 0.0013 / 0.0000 |
| 1 | 16.7% | 0.0016 / 0.0000 | 0.0016 / 0.0000 | 0.0018 / 0.0000 | 0.0018 / 0.0000 |
| 2 | 33.3% | 0.0062 / 0.0000 | 0.0023 / 0.0000 | 0.0023 / 0.0000 | 0.0059 / 0.0000 |
| 3 | 50.0% | 0.0042 / 0.0000 | 0.0042 / 0.0000 | 0.0042 / 0.0000 | 0.0114 / 0.0000 |
| 4 | 66.7% | 0.0280 / 0.0000 | 0.0280 / 0.0000 | 0.0244 / 0.0000 | 0.0281 / 0.0000 |
| 5 | 83.3% | 0.1844 / 0.1844 | 0.1844 / 0.0000 | 0.2369 / 0.0000 | 0.2369 / 0.0000 |
| 6 | 100.0% | 0.4440 / 0.4440 | 0.4440 / 0.4440 | 0.4440 / 0.0000 | 0.4440 / 0.0000 |

### n = 6, majority background, EXACT

| m_delib | m_delib / n | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 1 | 16.7% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 2 | 33.3% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 3 | 50.0% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 4 | 66.7% | 0.0000 / 0.2866 | 0.2760 / 0.2866 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 5 | 83.3% | 0.1731 / 0.1731 | 0.1731 / 0.0000 | 0.4440 / 0.4440 | 0.4440 / 0.0000 |
| 6 | 100.0% | 0.4440 / 0.4440 | 0.4440 / 0.4440 | 0.4440 / 0.0000 | 0.4440 / 0.0000 |

### n = 16, AND background, UPPER_BOUND

| m_delib | m_delib / n | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0% | 0.0035 / 0.0000 | 0.0035 / 0.0000 | 0.0036 / 0.0000 | 0.0036 / 0.0000 |
| 2 | 12.5% | 0.0084 / 0.0000 | 0.0044 / 0.0000 | 0.0044 / 0.0000 | 0.0081 / 0.0000 |
| 4 | 25.0% | 0.0132 / 0.0000 | 0.0057 / 0.0000 | 0.0053 / 0.0000 | 0.0178 / 0.0000 |
| 6 | 37.5% | 0.0186 / 0.0000 | 0.0071 / 0.0000 | 0.0066 / 0.0000 | 0.0358 / 0.0000 |
| 8 | 50.0% | 0.0248 / 0.0000 | 0.0088 / 0.0000 | 0.0088 / 0.0000 | 0.0595 / 0.0000 |
| 10 | 62.5% | 0.3175 / 0.0000 | 0.1828 / 0.0000 | 0.0246 / 0.0000 | 0.0892 / 0.0000 |
| 12 | 75.0% | 0.6073 / 0.0000 | 0.4766 / 0.4766 | 0.0455 / 0.0000 | 0.1278 / 0.0000 |
| 14 | 87.5% | 0.8956 / 0.8956 | 0.7711 / 0.5792 | 0.1196 / 0.0000 | 0.1860 / 0.0000 |
| 16 | 100.0% | 1.1840 / 1.1840 | 1.1840 / 1.1840 | 0.8151 / 0.8151 | 0.8151 / 0.8151 |

### n = 20, AND background, UPPER_BOUND

| m_delib | m_delib / n | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0% | 0.0044 / 0.0000 | 0.0044 / 0.0000 | 0.0045 / 0.0000 | 0.0045 / 0.0000 |
| 2 | 10.0% | 0.0092 / 0.0000 | 0.0053 / 0.0000 | 0.0053 / 0.0000 | 0.0089 / 0.0000 |
| 4 | 20.0% | 0.0141 / 0.0000 | 0.0066 / 0.0000 | 0.0062 / 0.0000 | 0.0186 / 0.0000 |
| 6 | 30.0% | 0.0190 / 0.0000 | 0.0079 / 0.0000 | 0.0071 / 0.0000 | 0.0367 / 0.0000 |
| 8 | 40.0% | 0.0248 / 0.0000 | 0.0093 / 0.0000 | 0.0089 / 0.0000 | 0.0604 / 0.0000 |
| 10 | 50.0% | 0.0310 / 0.0000 | 0.0111 / 0.0000 | 0.0111 / 0.0000 | 0.0901 / 0.0000 |
| 12 | 60.0% | 0.3237 / 0.0000 | 0.1850 / 0.0000 | 0.0264 / 0.0000 | 0.1285 / 0.0000 |
| 14 | 70.0% | 0.6149 / 0.0000 | 0.4788 / 0.4717 | 0.0450 / 0.0000 | 0.1731 / 0.0000 |
| 16 | 80.0% | 0.9033 / 0.9033 | 0.7726 / 0.4717 | 0.0776 / 0.0000 | 0.2244 / 0.0000 |
| 18 | 90.0% | 1.1916 / 1.1916 | 1.0671 / 0.4717 | 0.1882 / 0.0000 | 0.3014 / 0.0000 |
| 20 | 100.0% | 1.3278 / 1.3278 | 1.3278 / 1.3278 | 0.6639 / 0.6639 | 0.6639 / 0.6639 |

## Thresholds

Under AND consensus the whole system already has a small positive phi_s without reformers, so the first positive value does not identify ignition at d = 0. The table reports the first sampled point reaching 10 percent and 50 percent of the phi_s obtained when every unit is deliberative, for the same topology and state. These relative thresholds are descriptive.

Each threshold cell gives m_delib (percentage of n). A dash means that no sampled point qualifies, or that the relative threshold is undefined because the fully deliberative endpoint is zero.

| n | Background | Topology | Placement | d = 0: 10% | d = 0: 50% | d = 1: first positive |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | AND | Möbius | spaced | 5 (83.3%) | 6 (100.0%) | 5 (83.3%) |
| 6 | AND | Möbius | contiguous | 5 (83.3%) | 6 (100.0%) | 6 (100.0%) |
| 6 | AND | Flat ring | spaced | 5 (83.3%) | 5 (83.3%) | - |
| 6 | AND | Flat ring | contiguous | 5 (83.3%) | 5 (83.3%) | - |
| 6 | majority | Möbius | spaced | 5 (83.3%) | 6 (100.0%) | 4 (66.7%) |
| 6 | majority | Möbius | contiguous | 4 (66.7%) | 4 (66.7%) | 4 (66.7%) |
| 6 | majority | Flat ring | spaced | 5 (83.3%) | 5 (83.3%) | 5 (83.3%) |
| 6 | majority | Flat ring | contiguous | 5 (83.3%) | 5 (83.3%) | - |
| 16 | AND | Möbius | spaced | 10 (62.5%) | 12 (75.0%) | 14 (87.5%) |
| 16 | AND | Möbius | contiguous | 10 (62.5%) | 14 (87.5%) | 12 (75.0%) |
| 16 | AND | Flat ring | spaced | 14 (87.5%) | 16 (100.0%) | 16 (100.0%) |
| 16 | AND | Flat ring | contiguous | 10 (62.5%) | 16 (100.0%) | 16 (100.0%) |
| 20 | AND | Möbius | spaced | 12 (60.0%) | 16 (80.0%) | 16 (80.0%) |
| 20 | AND | Möbius | contiguous | 12 (60.0%) | 16 (80.0%) | 14 (70.0%) |
| 20 | AND | Flat ring | spaced | 16 (80.0%) | 20 (100.0%) | 20 (100.0%) |
| 20 | AND | Flat ring | contiguous | 10 (50.0%) | 20 (100.0%) | 20 (100.0%) |

At n = 16 and n = 20, both Möbius placements show a sharp consensus jump just above half of the population: from m_delib = 8 to 10 at n = 16 (62.5 percent), and from 10 to 12 at n = 20 (60 percent). Spaced reformers produce more consensus integration than contiguous reformers on Möbius. On the flat ring, contiguous reformers produce more consensus integration, and the increase before full conversion is more gradual.

At n = 16 and n = 20, single-unit dissent eliminates whole-system integration on the flat ring for every sampled m_delib below n. Dissent also eliminates integration when Möbius reformers are few. A contiguous Möbius vanguard recovers dissent survival one sampled step earlier than spaced reformers: at 12 compared with 14 for n = 16, and at 14 compared with 16 for n = 20. The fully deliberative flat ring at n = 6 has phi_s = 0 under dissent. The fully deliberative Möbius system survives dissent at every size.

The majority background at n = 6 has exactly zero whole-system phi_s through m_delib = 3. Some subsequent curves are not monotone. On Möbius with a contiguous vanguard under dissent, phi_s is 0.2866 at four reformers, zero at five, and 0.4440 at six.

## Maximal complexes at n = 6

Each cell gives the units of the maximal complex M*, followed by phi_s(M*) in parentheses. An empty set means that no complex with positive phi_s was found.

### Möbius, AND background

| m_delib | Spaced reformers | Spaced M*, d = 0 | Spaced M*, d = 1 | Contiguous M*, d = 0 | Contiguous M*, d = 1 |
| --- | --- | --- | --- | --- | --- |
| 0 |  | {5} (0.0740) | {4} (0.0740) | {5} (0.0740) | {4} (0.0740) |
| 1 | 0 | {0, 3} (0.0816) | {4} (0.0740) | {0, 3} (0.0816) | {4} (0.0740) |
| 2 | 0, 3 | {0, 3} (0.1480) | {4} (0.0740) | {0, 3} (0.0817) | {1, 4} (0.0827) |
| 3 | 0, 2, 4 | {2, 5} (0.0818) | {1, 4} (0.0938) | {0, 1, 2, 3} (0.1091) | {1, 4} (0.0938) |
| 4 | 0, 2, 3, 4 | {0, 1, 2, 3, 4} (0.2973) | {1, 2, 3, 4} (0.2416) | {0, 1, 2, 3} (0.2960) | {0, 1, 2, 3} (0.2960) |
| 5 | 0, 1, 2, 4, 5 | {0, 2, 3, 4, 5} (0.3700) | {0, 1, 2, 4, 5} (0.3700) | {0, 1, 2, 4, 5} (0.3700) | {0, 1, 2, 4, 5} (0.3700) |
| 6 | 0, 1, 2, 3, 4, 5 | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) |

### Möbius, majority background

| m_delib | Spaced reformers | Spaced M*, d = 0 | Spaced M*, d = 1 | Contiguous M*, d = 0 | Contiguous M*, d = 1 |
| --- | --- | --- | --- | --- | --- |
| 0 |  | {} (0.0000) | {5} (0.0740) | {} (0.0000) | {5} (0.0740) |
| 1 | 0 | {0} (0.0740) | {5} (0.0740) | {0} (0.0740) | {5} (0.0740) |
| 2 | 0, 3 | {0, 3} (0.1480) | {5} (0.0740) | {1} (0.0740) | {5} (0.0740) |
| 3 | 0, 2, 4 | {4} (0.0740) | {1, 2, 3, 4, 5} (0.3093) | {0} (0.0740) | {5} (0.0740) |
| 4 | 0, 2, 3, 4 | {0, 3} (0.1480) | {0, 2, 3, 4, 5} (0.3017) | {0, 1, 2, 3, 5} (0.3700) | {0, 1, 2, 3} (0.2960) |
| 5 | 0, 1, 2, 4, 5 | {0, 1, 2, 4, 5} (0.3700) | {0, 1, 2, 4, 5} (0.3700) | {0, 1, 2, 3, 4} (0.3700) | {2, 5} (0.1480) |
| 6 | 0, 1, 2, 3, 4, 5 | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) |

### Flat ring, AND background

| m_delib | Spaced reformers | Spaced M*, d = 0 | Spaced M*, d = 1 | Contiguous M*, d = 0 | Contiguous M*, d = 1 |
| --- | --- | --- | --- | --- | --- |
| 0 |  | {5} (0.0740) | {4} (0.0740) | {5} (0.0740) | {4} (0.0740) |
| 1 | 0 | {5} (0.0740) | {4} (0.0740) | {5} (0.0740) | {4} (0.0740) |
| 2 | 0, 3 | {5} (0.0740) | {4} (0.0740) | {0, 1} (0.1480) | {1, 2} (0.0895) |
| 3 | 0, 2, 4 | {5} (0.0740) | {2, 3, 4} (0.1208) | {0, 1, 2} (0.2220) | {0, 1, 2} (0.2220) |
| 4 | 0, 2, 3, 4 | {2, 3, 4} (0.2220) | {2, 3, 4} (0.2220) | {0, 1, 2, 3} (0.2960) | {0, 1, 2, 3} (0.2960) |
| 5 | 0, 1, 2, 4, 5 | {0, 1, 2, 4, 5} (0.3700) | {1, 2, 3, 4, 5} (0.3038) | {0, 1, 2, 3, 4} (0.3700) | {1, 2, 3, 4} (0.2960) |
| 6 | 0, 1, 2, 3, 4, 5 | {0, 1, 2, 3, 4, 5} (0.4440) | {} (0.0000) | {0, 1, 2, 3, 4, 5} (0.4440) | {} (0.0000) |

### Flat ring, majority background

| m_delib | Spaced reformers | Spaced M*, d = 0 | Spaced M*, d = 1 | Contiguous M*, d = 0 | Contiguous M*, d = 1 |
| --- | --- | --- | --- | --- | --- |
| 0 |  | {} (0.0000) | {5} (0.0740) | {} (0.0000) | {5} (0.0740) |
| 1 | 0 | {0} (0.0740) | {5} (0.0740) | {0} (0.0740) | {5} (0.0740) |
| 2 | 0, 3 | {3} (0.0740) | {5} (0.0740) | {0, 1} (0.1480) | {5} (0.0740) |
| 3 | 0, 2, 4 | {4} (0.0740) | {4, 5} (0.1480) | {0, 1, 2} (0.2220) | {0, 1, 2} (0.0867) |
| 4 | 0, 2, 3, 4 | {2, 3, 4} (0.2220) | {2, 3, 4} (0.2220) | {0, 1, 2, 3} (0.2960) | {0, 1, 2, 3} (0.2960) |
| 5 | 0, 1, 2, 4, 5 | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) | {0, 1, 2, 3, 4, 5} (0.4440) | {1, 2, 3, 4} (0.2960) |
| 6 | 0, 1, 2, 3, 4, 5 | {0, 1, 2, 3, 4, 5} (0.4440) | {} (0.0000) | {0, 1, 2, 3, 4, 5} (0.4440) | {} (0.0000) |

On the consensus flat ring, the contiguous vanguard forms a complex consisting exactly of the reformers for every m_delib from 2 to 5 under AND, and for m_delib from 1 to 4 under majority. Its phi_s grows with the size of the enclave. The next step expands directly to the whole society: at six reformers under AND and at five under majority. Under majority, the whole-system complex at five reformers absorbs the remaining background unit.

On Möbius, the contiguous vanguard can include background units before the whole society unifies. At d = 0 under AND, three reformers {0, 1, 2} form {0, 1, 2, 3}. Four reformers form the closed enclave {0, 1, 2, 3}. Five reformers form {0, 1, 2, 4, 5}, which excludes reformer 3. Under majority and consensus, four contiguous Möbius reformers form {0, 1, 2, 3, 5}, and five form {0, 1, 2, 3, 4}. Under majority and dissent, five contiguous Möbius reformers reduce the complex from the four-reformer enclave {0, 1, 2, 3} to {2, 5}.

Pure AND populations leave a single-unit maximal complex in both states. Pure majority populations have no complex at d = 0 and a single-unit complex at d = 1. The fully deliberative flat ring under dissent has neither whole-system integration nor a maximal complex.

## Comparison with IIT_4_0_2023

The consensus increase that occurs when reformers enter an AND population depends on the formalism. Under IIT_4_0_2023, the pure AND population already has high whole-system phi_s at d = 0, and adding deliberative reformers tends to reduce it. Both formalisms agree on whether phi_s is positive in every n = 6 condition. Cells show phi_s at d = 0 / d = 1.

### n = 6, AND background, IIT_4_0_2023

| m_delib | m_delib / n | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0% | 2.7228 / 0.0000 | 2.7228 / 0.0000 | 2.6294 / 0.0000 | 2.6294 / 0.0000 |
| 1 | 16.7% | 2.7228 / 0.0000 | 2.7228 / 0.0000 | 1.9954 / 0.0000 | 1.9954 / 0.0000 |
| 2 | 33.3% | 2.7228 / 0.0000 | 2.7228 / 0.0000 | 1.3614 / 0.0000 | 1.9954 / 0.0000 |
| 3 | 50.0% | 2.0421 / 0.0000 | 2.6761 / 0.0000 | 1.3614 / 0.0000 | 1.3614 / 0.0000 |
| 4 | 66.7% | 2.0421 / 0.0000 | 2.0421 / 0.0000 | 1.3614 / 0.0000 | 1.3614 / 0.0000 |
| 5 | 83.3% | 2.0421 / 0.2866 | 2.0421 / 0.0000 | 1.3614 / 0.0000 | 1.3614 / 0.0000 |
| 6 | 100.0% | 2.0421 / 2.0421 | 2.0421 / 2.0421 | 0.4586 / 0.0000 | 0.4586 / 0.0000 |

### n = 6, majority background, IIT_4_0_2023

| m_delib | m_delib / n | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 1 | 16.7% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 2 | 33.3% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 3 | 50.0% | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 4 | 66.7% | 0.0000 / 0.2866 | 0.2760 / 0.2866 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| 5 | 83.3% | 0.1731 / 0.1731 | 0.1731 / 0.0000 | 0.9673 / 0.5888 | 0.9673 / 0.0000 |
| 6 | 100.0% | 2.0421 / 2.0421 | 2.0421 / 2.0421 | 0.4586 / 0.0000 | 0.4586 / 0.0000 |

## Normalized partition scores

IIT 4.0 selects the partition with the smallest normalized partition_score. Raw phi_s and partition_score need not change in the same direction. Cells show partition_score at d = 0 / d = 1 under IIT_4_0_2026.

### Partition scores, n = 6, AND background

| m_delib | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- |
| 0 | 0.13614 / 0.00000 | 0.13614 / 0.00000 | 0.14608 / 0.00000 | 0.14608 / 0.00000 |
| 1 | 0.13614 / 0.00000 | 0.13614 / 0.00000 | 0.11086 / 0.00000 | 0.11086 / 0.00000 |
| 2 | 0.12376 / 0.00000 | 0.13614 / 0.00000 | 0.07563 / 0.00000 | 0.11086 / 0.00000 |
| 3 | 0.09724 / 0.00000 | 0.12743 / 0.00000 | 0.08509 / 0.00000 | 0.08509 / 0.00000 |
| 4 | 0.09724 / 0.00000 | 0.11345 / 0.00000 | 0.07563 / 0.00000 | 0.07563 / 0.00000 |
| 5 | 0.09724 / 0.05733 | 0.09724 / 0.00000 | 0.07563 / 0.00000 | 0.07563 / 0.00000 |
| 6 | 0.09724 / 0.09724 | 0.09724 / 0.09724 | 0.02548 / 0.00000 | 0.02548 / 0.00000 |

### Partition scores, n = 6, majority background

| m_delib | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- |
| 0 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 |
| 1 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 |
| 2 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 |
| 3 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 | 0.00000 / 0.00000 |
| 4 | 0.00000 / 0.03185 | 0.03450 / 0.03583 | 0.00000 / 0.00000 | 0.00000 / 0.00000 |
| 5 | 0.03462 / 0.03462 | 0.03462 / 0.00000 | 0.05374 / 0.03271 | 0.05374 / 0.00000 |
| 6 | 0.09724 / 0.09724 | 0.09724 / 0.09724 | 0.02548 / 0.00000 | 0.02548 / 0.00000 |

### Partition scores, n = 16, AND background

| m_delib | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- |
| 0 | 0.01132 / 0.00000 | 0.01132 / 0.00000 | 0.01230 / 0.00000 | 0.01230 / 0.00000 |
| 2 | 0.01132 / 0.00000 | 0.01132 / 0.00000 | 0.00637 / 0.00000 | 0.00933 / 0.00000 |
| 4 | 0.01132 / 0.00000 | 0.01132 / 0.00000 | 0.00637 / 0.00000 | 0.00933 / 0.00000 |
| 6 | 0.01132 / 0.00000 | 0.01132 / 0.00000 | 0.00637 / 0.00000 | 0.00849 / 0.00000 |
| 8 | 0.01132 / 0.00000 | 0.01132 / 0.00000 | 0.00637 / 0.00000 | 0.00647 / 0.00000 |
| 10 | 0.01132 / 0.00000 | 0.01132 / 0.00000 | 0.00637 / 0.00000 | 0.00741 / 0.00000 |
| 12 | 0.01132 / 0.00000 | 0.01148 / 0.00919 | 0.00637 / 0.00000 | 0.00647 / 0.00000 |
| 14 | 0.01132 / 0.01132 | 0.01164 / 0.00919 | 0.00637 / 0.00000 | 0.00637 / 0.00000 |
| 16 | 0.01132 / 0.01132 | 0.01132 / 0.01132 | 0.00647 / 0.00647 | 0.00647 / 0.00647 |

### Partition scores, n = 20, AND background

| m_delib | Möbius spaced | Möbius contiguous | Flat ring spaced | Flat ring contiguous |
| --- | --- | --- | --- | --- |
| 0 | 0.00593 / 0.00000 | 0.00593 / 0.00000 | 0.00641 / 0.00000 | 0.00641 / 0.00000 |
| 2 | 0.00593 / 0.00000 | 0.00593 / 0.00000 | 0.00332 / 0.00000 | 0.00487 / 0.00000 |
| 4 | 0.00593 / 0.00000 | 0.00582 / 0.00000 | 0.00332 / 0.00000 | 0.00487 / 0.00000 |
| 6 | 0.00593 / 0.00000 | 0.00582 / 0.00000 | 0.00332 / 0.00000 | 0.00487 / 0.00000 |
| 8 | 0.00582 / 0.00000 | 0.00582 / 0.00000 | 0.00332 / 0.00000 | 0.00395 / 0.00000 |
| 10 | 0.00582 / 0.00000 | 0.00593 / 0.00000 | 0.00346 / 0.00000 | 0.00443 / 0.00000 |
| 12 | 0.00593 / 0.00000 | 0.00593 / 0.00000 | 0.00332 / 0.00000 | 0.00413 / 0.00000 |
| 14 | 0.00593 / 0.00000 | 0.00593 / 0.00477 | 0.00332 / 0.00000 | 0.00332 / 0.00000 |
| 16 | 0.00593 / 0.00593 | 0.00593 / 0.00477 | 0.00332 / 0.00000 | 0.00395 / 0.00000 |
| 18 | 0.00593 / 0.00593 | 0.00609 / 0.00477 | 0.00332 / 0.00000 | 0.00346 / 0.00000 |
| 20 | 0.00582 / 0.00582 | 0.00582 / 0.00582 | 0.00346 / 0.00346 | 0.00346 / 0.00346 |

## Certification and performance guard

All 272 primary evaluations and all 112 comparison evaluations are certified or exhaustive, including 160/160 large-system evaluations. Every evaluation returned specified_state_certified = None, which denotes exhaustive comparison or an early null analysis. There were 70 primary evaluations with a specified-state tie flag, 21 of them at n = 16 or 20. All of the large tie flags occurred at d = 1 with phi_s = 0. Every large case completed during the initial timed probe. The script stops with an error if any case exceeds 10 seconds, so a slow escalation cannot silently leave a partial result. No warnings were recorded.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_quorum_sensing_and_critical_mass/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_quorum_sensing_and_critical_mass
```
