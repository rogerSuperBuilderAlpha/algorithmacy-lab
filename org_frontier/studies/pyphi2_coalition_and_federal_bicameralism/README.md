# PyPhi 2.0 Study: Coalition Governments and Federal Bicameralism

This study compares an executive autocracy, a unicameral assembly, a bicameral legislature, and two forms of separation of powers. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81, version 2.0.0rc5.dev1374+g404a74b81).

## Design

- n = 6: three branches of 2 units, or two chambers of 3. Whole-system analysis uses EXACT. maximal_complex() and complexes() are evaluated for all 30 primary conditions.
- n = 15: three branches of 5 units. The bicameral chambers are unequal: Chamber A has 7 units (0..6) and Chamber B has 8 units (7..14). Whole-system analysis uses UPPER_BOUND.
- n = 18: three branches of 6 units, or two equal chambers of 9. Whole-system analysis uses UPPER_BOUND.
- Every unit independently flips its output with epsilon = 0.05.

Branches are E (executive), L (legislative), and J (judicial), assigned consecutive zero-based indices. An internal branch or chamber of m units starts as a ring in which local unit i reads local units i, (i + 1) mod m, and (i + m // 2) mod m. At n = 6, bicameral chambers have m = 3, where the last two inputs coincide; the remaining chamber member supplies the third input.

For groups larger than two, a cross-group input replaces the receiving unit's internal input (i + m // 2) mod m. The unit retains itself and its internal successor. At n = 6, each tripartite branch has only two units, so each of its units initially reads both members. Adding one external input gives it three parents and preserves the connection within the branch. Every bicameral and tripartite group remains strongly connected through its own internal links.

Architectures:

1. unitary_executive_autocracy: unit 0 reads (0,); every other unit u reads (0, u, u - 1). Unit 1 therefore has two distinct inputs because u - 1 = 0. This is the only architecture with units of fewer than three inputs.
2. unicameral_mobius_assembly: a single ring in which unit u reads (u, (u + 1) mod n, (u + n // 2) mod n).
3. bicameral_conference_committee: two chambers linked by reciprocal pairs between local units 0 and between local units m // 2. There are four directed cross-chamber links.
4. tripartite_directed_check_cycle: E -> L -> J -> E. Each branch sends two links to the next branch, between the same local indices 0 and m // 2. No link connects any pair of branches in the reverse direction.
5. tripartite_reciprocal_checks: E <-> L, L <-> J, and J <-> E. Between each pair of branches k and k + 1 (cyclic order), local unit 0 of k and local unit m // 2 of k + 1 read each other.

Both tripartite architectures have six directed cross-branch links. In both, each branch uses the same two delegate units, with two incoming and two outgoing cross-branch links. The bicameral architecture has only four cross-group links, so comparisons with it do not hold that count fixed.

Mechanisms:

- deliberative_parity: XOR of all inputs.
- conformist_majority: the majority of all inputs. A tie retains the unit's own current state.

States:

- consensus: all units are 1.
- dissent_1: unit 0 is 0 and all other units are 1. Unit 0 is the executive in the autocracy and a delegate in every divided architecture.
- inter_branch_deadlock: the bicameral system sets Chamber A to 0. Both tripartite systems set branch E to 0. The autocracy and the unicameral assembly use the same first-third division as the tripartite systems. All remaining units are 1.

The bicameral deadlock state therefore differs from the state used for the other architectures: Chamber A contains 3, 7, and 9 units at n = 6, 15, and 18, while branch E contains 2, 5, and 6. Twelve supplementary controls evaluate the bicameral system on the identical first-third deadlock state under both mechanisms and both formalisms.

Only three primary states are evaluated at each size. This is not a full enumeration of the 2^n states. The primary experiment contains 90 evaluations (3 sizes x 5 architectures x 2 mechanisms x 3 states). All 90 are repeated under IIT_4_0_2023, as required by the lab methodology for epsilon < 0.1. The script uses a single process. big_phi and relations are not computed.

## Structural Counts

For the autocracy and the unicameral assembly, cross-group counts use the tripartite split only as a reference.

| n | Architecture | Groups | Directed edges including self-links | Cross-group links |
|---:|---|---|---:|---:|
| 6 | unitary_executive_autocracy | reference split (E: 0..1, L: 2..3, J: 4..5) | 15 | 6 |
| 6 | unicameral_mobius_assembly | reference split (E: 0..1, L: 2..3, J: 4..5) | 18 | 9 |
| 6 | bicameral_conference_committee | A: 0..2, B: 3..5 | 18 | 4 |
| 6 | tripartite_directed_check_cycle | E: 0..1, L: 2..3, J: 4..5 | 18 | 6 |
| 6 | tripartite_reciprocal_checks | E: 0..1, L: 2..3, J: 4..5 | 18 | 6 |
| 15 | unitary_executive_autocracy | reference split (E: 0..4, L: 5..9, J: 10..14) | 42 | 12 |
| 15 | unicameral_mobius_assembly | reference split (E: 0..4, L: 5..9, J: 10..14) | 45 | 18 |
| 15 | bicameral_conference_committee | A: 0..6, B: 7..14 | 45 | 4 |
| 15 | tripartite_directed_check_cycle | E: 0..4, L: 5..9, J: 10..14 | 45 | 6 |
| 15 | tripartite_reciprocal_checks | E: 0..4, L: 5..9, J: 10..14 | 45 | 6 |
| 18 | unitary_executive_autocracy | reference split (E: 0..5, L: 6..11, J: 12..17) | 51 | 14 |
| 18 | unicameral_mobius_assembly | reference split (E: 0..5, L: 6..11, J: 12..17) | 54 | 21 |
| 18 | bicameral_conference_committee | A: 0..8, B: 9..17 | 54 | 4 |
| 18 | tripartite_directed_check_cycle | E: 0..5, L: 6..11, J: 12..17 | 54 | 6 |
| 18 | tripartite_reciprocal_checks | E: 0..5, L: 6..11, J: 12..17 | 54 | 6 |

| n | Architecture | Cross-group links (source -> target) |
|---:|---|---|
| 6 | bicameral_conference_committee | 0->3, 1->4, 3->0, 4->1 |
| 6 | tripartite_directed_check_cycle | 0->2, 1->3, 2->4, 3->5, 4->0, 5->1 |
| 6 | tripartite_reciprocal_checks | 0->3, 1->4, 2->5, 3->0, 4->1, 5->2 |
| 15 | bicameral_conference_committee | 0->7, 3->11, 7->0, 11->3 |
| 15 | tripartite_directed_check_cycle | 0->5, 2->7, 5->10, 7->12, 10->0, 12->2 |
| 15 | tripartite_reciprocal_checks | 0->7, 2->10, 5->12, 7->0, 10->2, 12->5 |
| 18 | bicameral_conference_committee | 0->9, 4->13, 9->0, 13->4 |
| 18 | tripartite_directed_check_cycle | 0->6, 3->9, 6->12, 9->15, 12->0, 15->3 |
| 18 | tripartite_reciprocal_checks | 0->9, 3->12, 6->15, 9->0, 12->3, 15->6 |

## Primary Results under IIT_4_0_2026

Cells show whole-system phi_s and, in parentheses, the normalized partition_score. PyPhi selects the minimum partition by partition_score. A structurally reducible system has a null partition_score. Where a final value is null, the parenthetical pre-escalation value is only the candidate phi_s before the tie escalation and is not a final result.

### n = 6, deliberative parity, EXACT

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 0.4440 (0.0972) | 0.4440 (0.0972) | 0.4440 (0.0972) |
| bicameral_conference_committee | 0.4440 (0.0756) | 0.4440 (0.0756) | 0.4440 (0.0756) |
| tripartite_directed_check_cycle | 0.4440 (0.1075) | 0.4440 (0.1075) | 0.4440 (0.1075) |
| tripartite_reciprocal_checks | 0.4440 (0.0255) | 0.0000 (0.0000) | 0.0000 (0.0000) |

### n = 15, deliberative parity, UPPER_BOUND

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 1.1100 (0.0148) | 1.1100 (0.0148) | 1.1100 (0.0148) |
| bicameral_conference_committee | null (pre-escalation 0.5181) | null (pre-escalation 0.5181) | null (pre-escalation 0.5181) |
| tripartite_directed_check_cycle | null (pre-escalation 0.6691) | 0.0000 (0.0000) | null (pre-escalation 0.6691) |
| tripartite_reciprocal_checks | null (pre-escalation 0.6691) | 0.0000 (0.0000) | null (pre-escalation 0.6691) |

### n = 18, deliberative parity, UPPER_BOUND

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 1.3320 (0.0083) | 1.3320 (0.0083) | 1.3320 (0.0083) |
| bicameral_conference_committee | 0.7356 (0.0045) | 0.7356 (0.0045) | 0.7356 (0.0045) |
| tripartite_directed_check_cycle | 0.7356 (0.0057) | 0.7356 (0.0057) | 0.7356 (0.0057) |
| tripartite_reciprocal_checks | 0.7356 (0.0048) | 0.7356 (0.0048) | 0.7356 (0.0048) |

### All sizes, conformist majority

| Architecture | n = 6, all states | n = 15, all states | n = 18, all states |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |
| bicameral_conference_committee | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |
| tripartite_directed_check_cycle | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |
| tripartite_reciprocal_checks | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |

1. The unitary executive autocracy has whole-system phi_s = 0 in all 18 primary evaluations. The executive receives no feedback, and PyPhi reports NO_STRONG_CONNECTIVITY.
2. The unicameral Möbius assembly integrates under deliberative parity in all nine conditions. It has phi_s = 0.4440 at n = 6, 1.1100 at n = 15, and 1.3320 at n = 18, unchanged by dissent or deadlock. At n = 18 its phi_s is 1.81 times the 0.7356 of each divided deliberative architecture. Its normalized partition_score is also the highest at n = 15 and n = 18 among completed evaluations; at n = 6 the directed check cycle has a higher partition_score (0.1075 versus 0.0972).
3. The bicameral system integrates under deliberative parity in all three states at n = 6 and n = 18. All three of its n = 15 deliberative cases are unresolved ties.
4. Both tripartite architectures lose whole-system integration under single-unit dissent at n = 15. At n = 18, both retain positive integration in all three states.
5. All 45 primary evaluations under conformist majority give whole-system phi_s = 0.

## Directed Cycle and Reciprocal Checks at Six Cross-Branch Links

The following table uses deliberative parity under IIT_4_0_2026. Higher minimal partition_score indicates greater integration.

| n | State | Directed phi_s | Reciprocal phi_s | Directed partition_score | Reciprocal partition_score | Directed / reciprocal score |
|---:|---|---:|---:|---:|---:|---:|
| 6 | consensus | 0.4440 | 0.4440 | 0.107478 | 0.025480 | 4.22 |
| 6 | dissent_1 | 0.4440 | 0.0000 | 0.107478 | 0.000000 | n/a |
| 6 | inter_branch_deadlock | 0.4440 | 0.0000 | 0.107478 | 0.000000 | n/a |
| 15 | consensus | null | null | null | null | n/a |
| 15 | dissent_1 | 0.0000 | 0.0000 | 0.000000 | 0.000000 | n/a |
| 15 | inter_branch_deadlock | null | null | null | null | n/a |
| 18 | consensus | 0.7356 | 0.7356 | 0.005659 | 0.004777 | 1.18 |
| 18 | dissent_1 | 0.7356 | 0.7356 | 0.005659 | 0.004777 | 1.18 |
| 18 | inter_branch_deadlock | 0.7356 | 0.7356 | 0.005659 | 0.004777 | 1.18 |

Across nine deliberative pairs, the directed cycle has higher phi_s in two, the two architectures tie in five, and two pairs are unresolved. The directed cycle has a higher partition_score in six pairs, with one tie and two unresolved pairs. Reciprocal checks do not exceed the directed cycle in any completed pair. All nine conformist pairs tie at zero.

## Parity Reachability

The table shows, for deliberative parity, the nullity of the deterministic XOR map over GF(2) and whether each evaluated state belongs to its image.

| n | Architecture | GF(2) nullity | Consensus | Dissent 1 | Inter-branch deadlock |
|---:|---|---:|---|---|---|
| 6 | unitary_executive_autocracy | 0 | yes | yes | yes |
| 6 | unicameral_mobius_assembly | 0 | yes | yes | yes |
| 6 | bicameral_conference_committee | 0 | yes | yes | yes |
| 6 | tripartite_directed_check_cycle | 0 | yes | yes | yes |
| 6 | tripartite_reciprocal_checks | 2 | yes | no | no |
| 15 | unitary_executive_autocracy | 0 | yes | yes | yes |
| 15 | unicameral_mobius_assembly | 0 | yes | yes | yes |
| 15 | bicameral_conference_committee | 1 | yes | yes | yes |
| 15 | tripartite_directed_check_cycle | 1 | yes | no | yes |
| 15 | tripartite_reciprocal_checks | 1 | yes | no | yes |
| 18 | unitary_executive_autocracy | 0 | yes | yes | yes |
| 18 | unicameral_mobius_assembly | 0 | yes | yes | yes |
| 18 | bicameral_conference_committee | 0 | yes | yes | yes |
| 18 | tripartite_directed_check_cycle | 0 | yes | yes | yes |
| 18 | tripartite_reciprocal_checks | 0 | yes | yes | yes |

Among the four architectures other than the autocracy, all 29 completed deliberative evaluations agree with the rule that phi_s > 0 exactly when the state is in the deterministic image. The autocracy is the exception: its parity map is invertible, but the network is not strongly connected. All seven unresolved n = 15 cases have nullity 1. This agreement describes the three evaluated states and does not enumerate the full state space. The results apply to the specific delegate wiring defined here.

## Maximal Complexes at n = 6

Each cell gives the maximal complex and its phi under IIT_4_0_2026.

### deliberative_parity

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | [5] (0.0740) | [5] (0.0740) | [5] (0.0740) |
| unicameral_mobius_assembly | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) |
| bicameral_conference_committee | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) |
| tripartite_directed_check_cycle | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) |
| tripartite_reciprocal_checks | [0,1,2,3,4,5] (0.4440) | none | none |

### conformist_majority

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | [1] (0.0740) | [5] (0.0740) | [5] (0.0740) |
| unicameral_mobius_assembly | none | [5] (0.0740) | [5] (0.0740) |
| bicameral_conference_committee | none | [3] (0.0740) | [4] (0.0740) |
| tripartite_directed_check_cycle | none | [2] (0.0740) | [0,1] (0.1480) |
| tripartite_reciprocal_checks | none | [3] (0.0740) | [0,1] (0.1132) |


Ten of 30 conditions produce a unified six-unit complex, all under deliberative parity. The unicameral, bicameral, and directed-cycle architectures unify in all three deliberative states. Reciprocal checks unify only under consensus; under dissent and deadlock they produce no complex at all. No conformist condition produces a unified complex. The only multi-unit conformist complexes are the executive pair [0, 1] under deadlock in the two tripartite architectures. The autocracy returns only singleton complexes.

PyPhi returns one maximal complex when several complexes tie. The full set of positive complexes returned by complexes() is listed below.

| Mechanism | Architecture | State | All positive complexes |
|---|---|---|---|
| deliberative_parity | unitary_executive_autocracy | consensus | [0] (0.0740); [1] (0.0740); [2] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |
| deliberative_parity | unicameral_mobius_assembly | consensus | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | bicameral_conference_committee | consensus | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | tripartite_directed_check_cycle | consensus | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | tripartite_reciprocal_checks | consensus | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | unitary_executive_autocracy | dissent_1 | [0] (0.0740); [1] (0.0740); [2] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |
| deliberative_parity | unicameral_mobius_assembly | dissent_1 | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | bicameral_conference_committee | dissent_1 | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | tripartite_directed_check_cycle | dissent_1 | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | tripartite_reciprocal_checks | dissent_1 | none |
| deliberative_parity | unitary_executive_autocracy | inter_branch_deadlock | [0] (0.0740); [1] (0.0740); [2] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |
| deliberative_parity | unicameral_mobius_assembly | inter_branch_deadlock | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | bicameral_conference_committee | inter_branch_deadlock | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | tripartite_directed_check_cycle | inter_branch_deadlock | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | tripartite_reciprocal_checks | inter_branch_deadlock | none |
| conformist_majority | unitary_executive_autocracy | consensus | [0] (0.0740); [1] (0.0740) |
| conformist_majority | unicameral_mobius_assembly | consensus | none |
| conformist_majority | bicameral_conference_committee | consensus | none |
| conformist_majority | tripartite_directed_check_cycle | consensus | none |
| conformist_majority | tripartite_reciprocal_checks | consensus | none |
| conformist_majority | unitary_executive_autocracy | dissent_1 | [0] (0.0740); [1] (0.0740); [2] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |
| conformist_majority | unicameral_mobius_assembly | dissent_1 | [3] (0.0740); [5] (0.0740) |
| conformist_majority | bicameral_conference_committee | dissent_1 | [3] (0.0740); [2] (0.0677); [1] (0.0665) |
| conformist_majority | tripartite_directed_check_cycle | dissent_1 | [1] (0.0740); [2] (0.0740) |
| conformist_majority | tripartite_reciprocal_checks | dissent_1 | [1] (0.0740); [3] (0.0740) |
| conformist_majority | unitary_executive_autocracy | inter_branch_deadlock | [0] (0.0740); [1] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |
| conformist_majority | unicameral_mobius_assembly | inter_branch_deadlock | [0] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |
| conformist_majority | bicameral_conference_committee | inter_branch_deadlock | [0] (0.0740); [1] (0.0740); [3] (0.0740); [4] (0.0740) |
| conformist_majority | tripartite_directed_check_cycle | inter_branch_deadlock | [0,1] (0.1480); [2] (0.0740); [3] (0.0740) |
| conformist_majority | tripartite_reciprocal_checks | inter_branch_deadlock | [0,1] (0.1132); [3] (0.0740); [4] (0.0740) |

## Unresolved Ties and Certification

At n = 15, seven primary deliberative cases reach a tie between two recorded candidate specified-state pairs that requires composition. Preliminary single-process probes of one consensus case in each of the three affected architectures did not finish within three seconds. The study stops before these escalations and records status = "unresolved_state_tie", with phi_s and partition_score set to null. If tied structures are not isomorphic, PyPhi can return zero because the system violates the information postulate, so candidate values do not establish the final result. The same seven cases are unresolved under IIT_4_0_2023, as are two supplementary bicameral controls, for 16 unresolved evaluations overall.

An in-process alarm also bounds each whole-system or complex evaluation (15 seconds at n = 6, 5 seconds at n = 15 and 18) and records a timeout as null. No evaluation hit that alarm.

Of 60 primary UPPER_BOUND evaluations, 53 completed. All 83 completed primary evaluations returned specified_state_certified = None, indicating exhaustive comparison of candidate specified states. This concerns specified states; partition searches at n = 15 and n = 18 remain UPPER_BOUND. No warnings were emitted.

## Supplementary Common-State Deadlock Control

Here the bicameral system starts with only the first n / 3 units at 0.

| n | Mechanism | 2026 phi_s | 2023 phi_s | 2026 maximal complex |
|---:|---|---:|---:|---|
| 6 | deliberative_parity | 0.4440 | 1.3614 | [0,1,2,3,4,5] (0.4440) |
| 6 | conformist_majority | 0.0000 | 0.0000 | [0,2] (0.1480) |
| 15 | deliberative_parity | null | null | not computed |
| 15 | conformist_majority | 0.0000 | 0.0000 | not computed |
| 18 | deliberative_parity | 0.7356 | 0.7356 | not computed |
| 18 | conformist_majority | 0.0000 | 0.0000 | not computed |

The bicameral whole-system values are unchanged from its primary deadlock state. Under conformist majority at n = 6, the maximal complex changes from [4] to [0, 2] (0.1480).

## Control under IIT_4_0_2023

The tables below use the same cell format as the primary results.

### n = 6, deliberative parity, EXACT

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 2.0421 (0.0972) | 2.0421 (0.0972) | 2.0421 (0.0972) |
| bicameral_conference_committee | 1.3614 (0.0756) | 1.3614 (0.0756) | 1.3614 (0.0756) |
| tripartite_directed_check_cycle | 2.0421 (0.1075) | 2.0421 (0.1075) | 2.0421 (0.1075) |
| tripartite_reciprocal_checks | 0.4586 (0.0255) | 0.0000 (0.0000) | 0.0000 (0.0000) |

### n = 15, deliberative parity, UPPER_BOUND

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 1.7160 (0.0148) | 1.7160 (0.0148) | 1.7160 (0.0148) |
| bicameral_conference_committee | null (pre-escalation 0.5181) | null (pre-escalation 0.5181) | null (pre-escalation 0.5181) |
| tripartite_directed_check_cycle | null (pre-escalation 0.6691) | 0.0000 (0.0000) | null (pre-escalation 0.6691) |
| tripartite_reciprocal_checks | null (pre-escalation 0.6691) | 0.0000 (0.0000) | null (pre-escalation 0.6691) |

### n = 18, deliberative parity, UPPER_BOUND

| Architecture | Consensus | Dissent 1 | Inter-branch deadlock |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 1.4713 (0.0083) | 1.4713 (0.0083) | 1.4713 (0.0083) |
| bicameral_conference_committee | 0.7356 (0.0045) | 0.7356 (0.0045) | 0.7356 (0.0045) |
| tripartite_directed_check_cycle | 0.7356 (0.0057) | 0.7356 (0.0057) | 0.7356 (0.0057) |
| tripartite_reciprocal_checks | 0.7356 (0.0048) | 0.7356 (0.0048) | 0.7356 (0.0048) |

### All sizes, conformist majority

| Architecture | n = 6, all states | n = 15, all states | n = 18, all states |
|---|---|---|---|
| unitary_executive_autocracy | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| unicameral_mobius_assembly | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |
| bicameral_conference_committee | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |
| tripartite_directed_check_cycle | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |
| tripartite_reciprocal_checks | 0.0000 (0.0000) | 0.0000 (0.0000) | 0.0000 (0.0000) |

The 2023 and 2026 formalisms agree on whether phi_s is positive or zero in every primary pair completed under both. The 2023 formalism distinguishes some architectures that have identical raw phi_s under 2026. For example, at n = 6 under deliberative consensus, the 2023 values are 2.0421 for the unicameral assembly and the directed cycle, 1.3614 for the bicameral system, and 0.4586 for reciprocal checks.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_coalition_and_federal_bicameralism/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_coalition_and_federal_bicameralism
```

The initial verification passed with max_diff = 0.00e+00 in 36.60 seconds. The standalone study took 30.20 seconds.
