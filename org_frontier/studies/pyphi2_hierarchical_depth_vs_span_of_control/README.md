# PyPhi 2.0 Study: Hierarchical Depth, Span of Control, and Matrix Links

This study compares command hierarchies, reciprocal hierarchies, a wider span of managerial control, horizontal peer links, and a flat Möbius organization. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81, version 2.0.0rc5.dev1374+g404a74b81).

## Design

- Binary trees use zero-based indexing: the parent of unit u > 0 is (u - 1) // 2, and its children are 2u + 1 and 2u + 2.
- n = 7: root 0, middle units {1, 2}, leaves {3, 4, 5, 6}. Whole-system analysis uses EXACT. maximal_complex() is evaluated for all 30 conditions at this size.
- n = 15: root 0, depth-1 units {1, 2}, depth-2 units {3, 4, 5, 6}, leaves {7, ..., 14}. Whole-system analysis uses UPPER_BOUND. Maximal complexes are not computed at this size.
- Every unit independently flips its output with epsilon = 0.05. Fan-in is at most 4.

Architectures:

1. deep_tree_one_way: root reads (0,); each other unit u reads (parent(u), u).
2. deep_tree_two_way: root reads (0, 1, 2); each internal unit reads its parent, itself, and both children; each leaf reads (parent(u), u).
3. wide_span_two_way: every unit from 3 to n - 1 reports directly to hub 1 or hub 2, retaining its original left or right branch. Root reads (0, 1, 2). Each hub reads the root, itself, and its two lowest-numbered subordinates as delegates. Each subordinate reads its hub and itself. This organization has two levels of management above its lowest tier.
4. matrix_tree_with_peer_ring: the two-way tree with an additional directed ring among its leaves. Each leaf also reads the next leaf in increasing order, and the last leaf reads the first.
5. pure_mobius_heterarchy: unit u reads (u, (u + 1) mod n, (u + n // 2) mod n), with no hierarchy.

At n = 7, wide_span_two_way and deep_tree_two_way are identical because each hub has exactly two subordinates, both of which are delegates. At n = 15, hub 1 supervises {3, 4, 7, 8, 9, 10} and hears from delegates {3, 4}; hub 2 supervises {5, 6, 11, 12, 13, 14} and hears from delegates {5, 6}. The other eight subordinates send no information upward.

Mechanisms:

- deliberative_parity: XOR of all inputs.
- conformist_majority: the majority of all inputs. A tie retains the unit's own current state.

States:

- consensus: all units are 1.
- root_dissent: unit 0 is 0 and all others are 1.
- leaf_dissent: unit n - 1 is 0 and all others are 1.

Only these three states are evaluated at each size. This is not a full enumeration of the 2^n states. In the flat Möbius organization, units 0 and n - 1 are reference positions only.

The primary experiment contains 60 evaluations. All 60 are repeated under IIT_4_0_2023, as required by the lab methodology for epsilon < 0.1. Eight supplementary controls examine the wide hierarchy at n = 15. The script uses a single process and clears PyPhi caches after each evaluation. big_phi and relations are not computed.

## Structural Counts

| n | Architecture | Edges including self-links | Downward | Upward | Horizontal |
|---|---|---:|---:|---:|---:|
| 7 | deep_tree_one_way | 13 | 6 | 0 | 0 |
| 7 | deep_tree_two_way | 19 | 6 | 6 | 0 |
| 7 | wide_span_two_way | 19 | 6 | 6 | 0 |
| 7 | matrix_tree_with_peer_ring | 23 | 6 | 6 | 4 |
| 7 | pure_mobius_heterarchy | 21 | 0 | 0 | 14 |
| 15 | deep_tree_one_way | 29 | 14 | 0 | 0 |
| 15 | deep_tree_two_way | 43 | 14 | 14 | 0 |
| 15 | wide_span_two_way | 35 | 14 | 6 | 0 |
| 15 | matrix_tree_with_peer_ring | 51 | 14 | 14 | 8 |
| 15 | pure_mobius_heterarchy | 45 | 0 | 0 | 30 |

## Primary Results under IIT_4_0_2026

Cells show whole-system phi_s and, in parentheses, the normalized partition_score. PyPhi selects the minimum partition by partition_score. A structurally reducible system has a null partition_score. "Unresolved" means that PyPhi escalated a specified-state tie to composition; the value in that cell is the common candidate value before escalation and is not a final result.

### n = 7, deliberative parity, EXACT

| Architecture | Consensus | Root dissent | Leaf dissent |
|---|---|---|---|
| deep_tree_one_way | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| deep_tree_two_way | 0.5180 (0.0269) | 0.5180 (0.0269) | 0.5180 (0.0269) |
| wide_span_two_way | 0.5180 (0.0269) | 0.5180 (0.0269) | 0.5180 (0.0269) |
| matrix_tree_with_peer_ring | 0.4357 (0.0218) | 0.4357 (0.0218) | 0.0000 (0.0000) |
| pure_mobius_heterarchy | 0.4625 (0.0149) | 0.0000 (0.0000) | 0.0000 (0.0000) |

### n = 15, deliberative parity, UPPER_BOUND

| Architecture | Consensus | Root dissent | Leaf dissent |
|---|---|---|---|
| deep_tree_one_way | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| deep_tree_two_way | 0.4290 (0.0038) | 0.4290 (0.0038) | 0.4290 (0.0038) |
| wide_span_two_way | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| matrix_tree_with_peer_ring | Unresolved (candidate 0.2883) | Unresolved (candidate 0.2883) | 0.0000 (0.0000) |
| pure_mobius_heterarchy | 1.1100 (0.0148) | 1.1100 (0.0148) | 1.1100 (0.0148) |

### Both sizes, conformist majority

| Architecture | n = 7, all three states | n = 15, all three states |
|---|---|---|
| deep_tree_one_way | 0.0000 (null) | 0.0000 (null) |
| deep_tree_two_way | 0.0000 (null) | 0.0000 (null) |
| wide_span_two_way | 0.0000 (null) | 0.0000 (null) |
| matrix_tree_with_peer_ring | 0.0000 (0.0000) | 0.0000 (0.0000) |
| pure_mobius_heterarchy | 0.0000 (0.0000) | 0.0000 (0.0000) |

1. The one-way command tree has phi_s = 0 in all 12 primary evaluations because no subordinate reports upward.
2. At n = 7, the reciprocal tree has the highest phi_s and partition_score in every state under deliberative parity, and it is unchanged by either dissent. At n = 15, the flat Möbius organization leads among completed evaluations: its phi_s of 1.1100 is 2.59 times the reciprocal tree's 0.4290 in all three states.
3. Adding the leaf peer ring lowers phi_s at n = 7 by 0.0823 (15.9%) under consensus and root dissent, and lowers partition_score from 0.0269 to 0.0218. Under leaf dissent, the matrix gives zero.
4. At n = 15, expanding each hub's span to six subordinates without expanding upward feedback gives whole-system phi_s = 0. The supplementary EXACT analysis of the reciprocal core {0, 1, 2, 3, 4, 5, 6} gives 0.5180 under deliberative parity in all three states, and 0 under conformist majority. Whole-system phi_s also remains zero in a supplementary control where delegate unit 6 dissents, under both mechanisms.
5. All 30 primary evaluations under conformist majority give phi_s = 0. In the three hierarchical architectures without peer links, a two-input majority unit always retains its own state because a disagreement is a tie. Those units therefore receive no effective influence from their supervisors. The JSON records these effective inputs.

## Root and Leaf Dissent

Under deliberative parity, only the matrix architecture distinguishes root dissent from leaf dissent in the primary results. At n = 7, root dissent leaves its consensus value of 0.4357 unchanged, while flipping the last leaf reduces phi_s to zero. At n = 15, leaf dissent in the matrix also gives zero; consensus and root dissent both reach unresolved ties with candidate phi_s = 0.2883.

At n = 7, the flat Möbius organization loses all integration under either dissent, falling from 0.4625 to zero. At n = 15, it retains 1.1100 under both. The reciprocal deep tree retains its consensus value under both dissent conditions at both sizes. The one-way tree and, at n = 15, the wide hierarchy remain zero throughout.

## Maximal Complexes at n = 7

Every maximal_complex() call in preliminary measurements completed in less than one second. The study therefore evaluates all 30 conditions. Each singleton below has phi = 0.0740.

| Mechanism | Architecture | Consensus | Root dissent | Leaf dissent |
|---|---|---|---|---|
| Deliberative parity | deep_tree_one_way | [6] (0.0740) | [6] (0.0740) | [6] (0.0740) |
| Deliberative parity | deep_tree_two_way | [0..6] (0.5180) | [0..6] (0.5180) | [0..6] (0.5180) |
| Deliberative parity | wide_span_two_way | [0..6] (0.5180) | [0..6] (0.5180) | [0..6] (0.5180) |
| Deliberative parity | matrix_tree_with_peer_ring | [0..6] (0.4357) | [0..6] (0.4357) | [0] (0.0740) |
| Deliberative parity | pure_mobius_heterarchy | [0..6] (0.4625) | None | None |
| Conformist majority | deep_tree_one_way | [6] (0.0740) | [6] (0.0740) | [6] (0.0740) |
| Conformist majority | deep_tree_two_way | [6] (0.0740) | [6] (0.0740) | [6] (0.0740) |
| Conformist majority | wide_span_two_way | [6] (0.0740) | [6] (0.0740) | [6] (0.0740) |
| Conformist majority | matrix_tree_with_peer_ring | None | [2] (0.0740) | [5] (0.0740) |
| Conformist majority | pure_mobius_heterarchy | None | [6] (0.0740) | [5] (0.0740) |

Nine conditions contain a unified seven-unit complex, seventeen return a single-unit complex, and four return no complex. No conformist condition produces a multi-unit maximal complex.

## Unresolved Ties and Certification

At n = 15, the deliberative matrix under consensus and under root dissent reaches a tie among six representative specified-state pairs. Resolving that tie requires computing cause-effect structures, which did not finish in preliminary bounded runs. The study stops before this escalation and records status = "unresolved_state_tie", with phi_s and partition_score set to null. Each tied candidate has phi_s = 0.28827681 and partition_score = 0.0025287440. If the tied structures are not isomorphic, PyPhi can return zero because the system violates the information postulate. The pre-escalation value therefore does not establish the final result. The same two conditions are unresolved under IIT_4_0_2023.

Of 30 primary UPPER_BOUND evaluations, 28 completed. All completed evaluations, including those 28, returned specified_state_certified = None, indicating exhaustive comparison of candidate specified states. This certification concerns specified states; the n = 15 partition search remains UPPER_BOUND. No warnings were emitted.

## Control under IIT_4_0_2023

The following table gives deliberative-parity phi_s.

| n | Architecture | Consensus | Root dissent | Leaf dissent |
|---|---|---:|---:|---:|
| 7 | deep_tree_one_way | 0.0000 | 0.0000 | 0.0000 |
| 7 | deep_tree_two_way | 0.6467 | 0.6467 | 0.6467 |
| 7 | wide_span_two_way | 0.6467 | 0.6467 | 0.6467 |
| 7 | matrix_tree_with_peer_ring | 0.4357 | 0.4357 | 0.0000 |
| 7 | pure_mobius_heterarchy | 0.4625 | 0.0000 | 0.0000 |
| 15 | deep_tree_one_way | 0.0000 | 0.0000 | 0.0000 |
| 15 | deep_tree_two_way | 0.4290 | 0.4290 | 0.4290 |
| 15 | wide_span_two_way | 0.0000 | 0.0000 | 0.0000 |
| 15 | matrix_tree_with_peer_ring | Unresolved | Unresolved | 0.0000 |
| 15 | pure_mobius_heterarchy | 1.7160 | 1.7160 | 1.7160 |

All 30 conformist evaluations are also zero under IIT_4_0_2023. The 2023 and 2026 formalisms agree on whether phi_s is positive or zero in every pair completed under both.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_hierarchical_depth_vs_span_of_control/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_hierarchical_depth_vs_span_of_control
```

The initial verification passed with max_diff = 0.00e+00 in 15.47 seconds.
