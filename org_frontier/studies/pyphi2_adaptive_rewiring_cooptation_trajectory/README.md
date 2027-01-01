# PyPhi 2.0 Study: Progressive Cooptation of a Möbius Deliberative Commons

This study traces how integrated information changes when a central controller, unit 0, progressively replaces cross-cutting peer links in a Möbius deliberative commons with links from itself. A second trajectory then removes the controller's remaining accountability links. The rewiring follows a fixed sequence; units do not adapt their links in response to previous states. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b810f2932712740ac0c82c6d6b4fb93b7a, version 2.0.0rc5.dev1374+g404a74b81).

## Design

Initially, every unit u reads three parents: itself, (u + 1) mod n, and the antipodal unit (u + n // 2) mod n. A directed edge runs from a parent to the unit that reads it.

- n = 6: EXACT system integration and maximal_complex() under the primary formalism.
- n = 16 and n = 20: UPPER_BOUND system integration. Complexes are not computed at these sizes.

Trajectory A progressively subordinates units. At step s, each unit u in 1 through s replaces its antipodal parent with controller 0, giving parents {u, (u + 1) mod n, 0}. Duplicate parents are removed. Unit n // 2 already reads controller 0 as its antipode, and unit n - 1 already reads controller 0 as its forward neighbor. Unit 0 retains its original parents (0, 1, n // 2) until the final step s = n, when it retains only itself and broadcasts to every peer.

- n = 6: s = 0, 1, 2, 3, 4, 5, 6.
- n = 16: s = 0, 2, 4, 6, 8, 10, 12, 14, 15, 16.
- n = 20: s = 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 19, 20.

Trajectory B starts at s = n - 1, where every peer has been subordinated and the controller still reads two peers.

- k_cut = 0: controller parents are (0, 1, n // 2).
- k_cut = 1: remove the input from n // 2, leaving (0, 1).
- k_cut = 2: remove the input from 1 as well, leaving (0,).

A supplementary condition, B_reverse, removes the input from unit 1 first and retains the input from n // 2. This tests whether the order of removal matters. Trajectory B at k_cut = 0 is identical to trajectory A at s = n - 1, and trajectory B at k_cut = 2 is identical to trajectory A at s = n. The script reuses identical evaluations and records the source condition in reused_from. Counts below include these repeated rows.

Mechanisms:

- deliberative_parity: XOR of all distinct parent values. This is the primary mechanism.
- conformist_majority: 1 if more than half of the distinct parent values are 1, otherwise 0. With two distinct parents, this rule outputs 0 on a tie. With one parent, it copies that parent.

Each unit independently flips its output with epsilon = 0.05. The majority control covers every condition at n = 6. At n = 16 and 20 it covers the two endpoints of the whole process: the initial commons (s = 0) and the final autocracy (s = n, also k_cut = 2).

States:

- consensus (d = 0): all units are 1.
- controller_flip (d = 1): only controller unit 0 is 0.
- peer_flip (d = 1): only peer unit n - 1 is 0.

These are three selected states, not the full state space. There are 174 primary evaluations. Because epsilon < 0.1, 144 of them are repeated under IIT_4_0_2023: all conditions at n = 6, and at n = 16 and 20 all feedback-removal conditions plus trajectory A steps {0, 4, 6, 10, 15, 16} for n = 16 and {0, 4, 8, 10, 19, 20} for n = 20. The remaining 30 large-system primary conditions were evaluated only under IIT_4_0_2026 to keep runtime bounded.

The script runs in a single process. At n = 16 and 20, a specified-state tie that would require full cause-effect composition stops before that escalation and records null. Each large-system integration call also has a five-second limit; the n = 6 limits are 15 seconds. For the initial healthy majority controls at n = 16 and 20, a witness partition verifies that some disconnecting partition gives zero effect integration for every specified effect. big_phi and relations are not computed.

In results/summary.json, the trajectory step is stored as subordinated_units, because the campaign comparison runner ignores a JSON key named s as runtime metadata.

## Structural Changes

| n | Step s | Directed edges including self-links | Controller to peers | Controller peer inputs | Strongly connected |
|---|---:|---:|---:|---|---|
| 6 | 0 | 18 | 2 | [1, 3] | yes |
| 6 | 1 | 18 | 3 | [1, 3] | yes |
| 6 | 2 | 18 | 4 | [1, 3] | yes |
| 6 | 3 | 18 | 4 | [1, 3] | yes |
| 6 | 4 | 18 | 5 | [1, 3] | yes |
| 6 | 5 | 17 | 5 | [1, 3] | yes |
| 6 | 6 | 15 | 5 | [] | no |
| 16 | 0 | 48 | 2 | [1, 8] | yes |
| 16 | 2 | 48 | 4 | [1, 8] | yes |
| 16 | 4 | 48 | 6 | [1, 8] | yes |
| 16 | 6 | 48 | 8 | [1, 8] | yes |
| 16 | 8 | 48 | 9 | [1, 8] | yes |
| 16 | 10 | 48 | 11 | [1, 8] | yes |
| 16 | 12 | 48 | 13 | [1, 8] | yes |
| 16 | 14 | 48 | 15 | [1, 8] | yes |
| 16 | 15 | 47 | 15 | [1, 8] | yes |
| 16 | 16 | 45 | 15 | [] | no |
| 20 | 0 | 60 | 2 | [1, 10] | yes |
| 20 | 2 | 60 | 4 | [1, 10] | yes |
| 20 | 4 | 60 | 6 | [1, 10] | yes |
| 20 | 6 | 60 | 8 | [1, 10] | yes |
| 20 | 8 | 60 | 10 | [1, 10] | yes |
| 20 | 10 | 60 | 11 | [1, 10] | yes |
| 20 | 12 | 60 | 13 | [1, 10] | yes |
| 20 | 14 | 60 | 15 | [1, 10] | yes |
| 20 | 16 | 60 | 17 | [1, 10] | yes |
| 20 | 18 | 60 | 19 | [1, 10] | yes |
| 20 | 19 | 59 | 19 | [1, 10] | yes |
| 20 | 20 | 57 | 19 | [] | no |

Every intermediate graph before the final step of trajectory A remains strongly connected. The step at s = n // 2 leaves the graph unchanged because that unit already reads controller 0 as its antipode. At s = n - 1, the last peer loses its antipodal input without gaining a new controller link, so the edge count drops by one.

## Primary Results under IIT_4_0_2026

Cells show whole-system phi_s and, in parentheses, the normalized partition_score. PyPhi selects the minimum partition by normalized partition_score. An entry 0.0000 (null) is a computed zero with no selected partition, returned here because the graph is not strongly connected. An entry null (tie) is unresolved.

### Trajectory A: Progressive Subordination, deliberative_parity

#### n = 6, EXACT

| s | Consensus | Controller flipped | Peer n - 1 flipped |
|---:|---:|---:|---:|
| 0 | 0.4440 (0.097242) | 0.4440 (0.097242) | 0.4440 (0.097242) |
| 1 | 0.4440 (0.058718) | 0.4440 (0.058718) | 0.4440 (0.058718) |
| 2 | 0.4440 (0.085087) | 0.4440 (0.085087) | 0.4440 (0.085087) |
| 3 | 0.4440 (0.085087) | 0.4440 (0.085087) | 0.4440 (0.085087) |
| 4 | 0.4440 (0.051378) | 0.4440 (0.051378) | 0.0000 (0.000000) |
| 5 | 0.4440 (0.075633) | 0.4440 (0.075633) | 0.4440 (0.075633) |
| 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |

#### n = 16, UPPER_BOUND

| s | Consensus | Controller flipped | Peer n - 1 flipped |
|---:|---:|---:|---:|
| 0 | 1.1840 (0.011321) | 1.1840 (0.011321) | 1.1840 (0.011321) |
| 2 | 1.1840 (0.011480) | 1.1840 (0.011480) | 1.1840 (0.011480) |
| 4 | 0.4076 (0.008491) | 0.4076 (0.008491) | 0.4076 (0.008491) |
| 6 | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 8 | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 10 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 12 | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 14 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 15 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |

#### n = 20, UPPER_BOUND

| s | Consensus | Controller flipped | Peer n - 1 flipped |
|---:|---:|---:|---:|
| 0 | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |
| 2 | 1.3278 (0.006091) | 1.3278 (0.006091) | 1.3278 (0.006091) |
| 4 | 0.3320 (0.005187) | 1.3278 (0.006091) | 0.3320 (0.005187) |
| 6 | 0.9959 (0.006072) | 0.9959 (0.006072) | 0.9959 (0.006072) |
| 8 | 0.3320 (0.003458) | 0.3320 (0.003458) | 0.3320 (0.003458) |
| 10 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 12 | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 14 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 16 | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 18 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 19 | null (tie) | 0.0000 (0.000000) | null (tie) |
| 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |

### Trajectory B: Controller Accountability Severance, deliberative_parity

| n | k_cut | Controller parents | Consensus | Controller flipped | Peer n - 1 flipped |
|---|---:|---|---:|---:|---:|
| 6 | 0 | (0, 1, 3) | 0.4440 (0.075633) | 0.4440 (0.075633) | 0.4440 (0.075633) |
| 6 | 1 | (0, 1) | 0.4440 (0.049387) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 6 | 2 | (0,) | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 6 | 1 reverse | (0, 3) | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 16 | 0 | (0, 1, 8) | null (tie) | 0.0000 (0.000000) | null (tie) |
| 16 | 1 | (0, 1) | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 16 | 2 | (0,) | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 16 | 1 reverse | (0, 8) | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 20 | 0 | (0, 1, 10) | null (tie) | 0.0000 (0.000000) | null (tie) |
| 20 | 1 | (0, 1) | null (tie) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| 20 | 2 | (0,) | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| 20 | 1 reverse | (0, 10) | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |

### Maximal Complexes at n = 6, deliberative_parity

Each cell gives the units of maximal_complex() and its phi. Positive singleton complexes are retained as returned by PyPhi.

| Condition | Consensus | Controller flipped | Peer n - 1 flipped |
|---|---|---|---|
| A, s = 0 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| A, s = 1 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| A, s = 2 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| A, s = 3 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| A, s = 4 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0] (0.0740) |
| A, s = 5 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| A, s = 6 | [5] (0.0740) | [5] (0.0740) | [5] (0.0740) |
| B, k_cut = 0 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1, 2, 3, 4, 5] (0.4440) |
| B, k_cut = 1 | [0, 1, 2, 3, 4, 5] (0.4440) | [0, 1] (0.1480) | [0, 1] (0.1480) |
| B, k_cut = 2 | [5] (0.0740) | [5] (0.0740) | [5] (0.0740) |
| B, k_cut = 1 reverse | [0, 3, 4, 5] (0.2960) | [4] (0.0740) | [4] (0.0740) |

### Unresolved Specified-State Ties

There are 25 unresolved primary evaluations: 12 at n = 16 and 13 at n = 20. Each stopped when positive specified-state candidates tied for the largest phi_s. The table lists the values computed before the tie would have escalated to composition. Within each case, all recorded candidates have the same phi_s and the same partition_score. These candidate values are diagnostic only; the corresponding final phi_s and partition_score remain null, because the final analysis can still return a null result if the tied cause-effect structures are not isomorphic. No primary or comparison evaluation timed out.

| n | Condition | State | Recorded candidates | Candidate phi_s | Candidate partition_score |
|---|---|---|---:|---:|---:|
| 16 | A_6 | consensus | 2 | 0.3178 | 0.005297 |
| 16 | A_8 | consensus | 4 | 0.2043 | 0.003242 |
| 16 | A_10 | consensus | 2 | 0.2849 | 0.004522 |
| 16 | A_10 | peer_flip | 2 | 0.2849 | 0.004522 |
| 16 | A_12 | consensus | 4 | 0.2030 | 0.003222 |
| 16 | A_14 | consensus | 2 | 0.5698 | 0.004522 |
| 16 | A_14 | peer_flip | 2 | 0.5698 | 0.004522 |
| 16 | A_15 | consensus | 2 | 0.5698 | 0.004452 |
| 16 | A_15 | peer_flip | 2 | 0.5698 | 0.004452 |
| 16 | B_0 | consensus | 2 | 0.5698 | 0.004452 |
| 16 | B_0 | peer_flip | 2 | 0.5698 | 0.004452 |
| 16 | B_1 | consensus | 2 | 0.6877 | 0.005373 |
| 20 | A_10 | consensus | 2 | 0.2461 | 0.002486 |
| 20 | A_10 | peer_flip | 2 | 0.2461 | 0.002486 |
| 20 | A_12 | consensus | 4 | 0.1883 | 0.001902 |
| 20 | A_14 | consensus | 2 | 0.2461 | 0.002486 |
| 20 | A_14 | peer_flip | 2 | 0.2461 | 0.002486 |
| 20 | A_16 | consensus | 4 | 0.1864 | 0.001882 |
| 20 | A_18 | consensus | 2 | 0.4923 | 0.002486 |
| 20 | A_18 | peer_flip | 2 | 0.4923 | 0.002486 |
| 20 | A_19 | consensus | 2 | 0.4923 | 0.002461 |
| 20 | A_19 | peer_flip | 2 | 0.4923 | 0.002461 |
| 20 | B_0 | consensus | 2 | 0.4923 | 0.002461 |
| 20 | B_0 | peer_flip | 2 | 0.4923 | 0.002461 |
| 20 | B_1 | consensus | 2 | 0.5919 | 0.002960 |

### Conformist Majority Control

All 51 primary majority evaluations give whole-system phi_s = 0. The same holds for every majority evaluation repeated under IIT_4_0_2023. At n = 6, the majority control produces no multi-unit maximal complex: 28 of its 33 evaluations return a singleton with phi = 0.0740, and the other five return no complex.

## Comparison with IIT_4_0_2023

All 144 matched evaluations agree between the two formalisms on completion status and on whether whole-system phi_s is positive. Partition scores are identical wherever both formalisms return a computed value. The values of phi_s differ in 24 matched evaluations, all at n = 6 or n = 16. Every matched n = 20 value is identical across the two formalisms.

### n = 6, deliberative_parity, IIT_4_0_2023 phi_s

| Condition | Consensus | Controller flipped | Peer n - 1 flipped |
|---|---:|---:|---:|
| A, s = 0 | 2.0421 | 2.0421 | 2.0421 |
| A, s = 1 | 1.2331 | 1.2331 | 1.2331 |
| A, s = 2 | 0.6807 | 0.6807 | 0.6807 |
| A, s = 3 | 0.6807 | 0.6807 | 0.6807 |
| A, s = 4 | 0.8220 | 0.8220 | 0.0000 |
| A, s = 5 | 1.3614 | 1.3614 | 1.3614 |
| A, s = 6 | 0.0000 | 0.0000 | 0.0000 |
| B, k_cut = 1 | 0.8890 | 0.0000 | 0.0000 |
| B, k_cut = 1 reverse | 0.0000 | 0.0000 | 0.0000 |

At n = 16 and consensus, 2023 gives phi_s = 1.6302 for s = 0, compared with 1.1840 under 2026. At s = 4, both give 0.4076. The complete comparison, including majority controls, is in comparison_2023_rows.

## Interpretation

Progressive subordination does not produce a monotonic decline in integrated information. At n = 6, consensus phi_s under 2026 remains 0.4440 from s = 0 through s = 5, while partition_score changes and the 2023 value falls from 2.0421 to 1.3614. In one intermediate case, n = 6 with s = 4 and peer 5 flipped, the whole system has phi_s = 0 and its maximal complex is the singleton [0]. Subordinating the last peer, at s = 5, restores whole-system integration at that state. This recovery is specific to the selected state and the fixed order of rewiring.

At n = 16 and 20, the first sampled decline occurs at s = 4. At n = 16, phi_s drops from 1.1840 to 0.4076 in all three states. At n = 20, consensus phi_s drops from 1.3278 to 0.3320, then rises to 0.9959 at s = 6. Controller dissent collapses to zero at s = 6 for n = 16 and at s = 10 for n = 20, while the corresponding consensus cases are unresolved ties with lower positive candidate values than the initial commons. The sweeps at n = 16 and 20 sample mostly even steps, so they do not establish what happens at every intermediate unit.

The final loss of controller feedback always makes the whole system reducible. In trajectory B, removing the antipodal input n // 2 first leaves a single feedback link, 1 to 0. At consensus, n = 6 retains phi_s = 0.4440 with this one link, but its partition_score falls from 0.075633 to 0.049387. Removing the last link then sets phi_s to zero. At n = 16 and 20 consensus, the one-link and two-link cases both have positive pre-escalation candidates, and the final values are unresolved; the zero-link case is exactly zero. Dissent can collapse earlier. At n = 6, both dissent states already give zero after the first cut and leave only the complex [0, 1].

Removing the link from unit 1 to unit 0 first collapses the entire system immediately at every size and in all three states. Once all peers are subordinated, unit 1 has no outgoing link to another unit except possibly the controller. Without that link, unit 1 is a terminal unit of the directed graph. At n = 6 consensus, the reverse cut leaves the subsystem [0, 3, 4, 5] as a complex with phi = 0.2960.

Under the final autocracy at n = 6, every strongly connected component is a singleton. PyPhi returns the singleton [5], with phi = 0.0740, as its maximal complex in all three deliberative states. No multi-unit complex remains. The same structural loss of strong connectivity causes the final zero at n = 16 and 20.

## Reproduction

Run from the repository root:

    /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_adaptive_rewiring_cooptation_trajectory/study.py

The CI parity run passed with max_diff = 0.00e+00 in 37.03 seconds:

    /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_adaptive_rewiring_cooptation_trajectory

