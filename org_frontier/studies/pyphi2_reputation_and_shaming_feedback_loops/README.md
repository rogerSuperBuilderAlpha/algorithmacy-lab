# PyPhi 2.0 Study: Algorithmic Reputation Scoring and Public Shaming

When several people publicly criticize someone online, the critics may continue talking among themselves. The person being criticized can nevertheless lose any influence over the conversation. Platforms add another possibility: a stored reputation score that continues to affect the person after the original disagreement. This study asks how those arrangements change the integration of a small network.

The calculations use PyPhi PR #187 (404a74b81, version 2.0.0rc5.dev1374+g404a74b81). Integrated information theory treats a group of units as a complex when the group has more integrated information than competing overlapping groups. The value phi_s measures the integrated information of the whole system. To compute it, PyPhi considers ways of cutting the connections between units and selects the partition with the smallest normalized partition_score.

## How the networks are built

Every unit is binary. In the peer rings, each unit has three parents: itself, the next unit around the ring, and the unit halfway around. Across a list of k ring members, member i reads members i, (i + 1) mod k, and (i + k // 2) mod k. The connections to the next member form a directed cycle, which allows information to travel through the whole ring.

By default, a unit computes parity, which is 1 when an odd number of its inputs are 1 and 0 otherwise. This rule makes every input matter: changing any single input changes the output. Majority voting returns whichever value most inputs have. A tie in a majority vote preserves the unit's own state. Each output flips independently with probability epsilon = 0.05. No unit has more than four inputs.

1. `direct_peer_trust_mobius`: all n units form one parity ring, with no reputation ledger.
2. `oneway_shaming_pileon`: units 1 through n - 1 form a parity ring among themselves. Target unit 0 takes its next value from observers 1, 2, and 3. Separate runs use parity and majority for the target. No other unit reads the target.
3. `reciprocal_right_of_reply`: the same network and target rule, with three added connections that let observers 1, 2, and 3 read the target. Those observers still compute parity, now over four inputs.
4. `reputation_ledger_fast_forgiveness`: units 0 through n - 2 form a parity ring. Unit n - 1 is a dedicated ledger that stores the parity of peers 0, 1, and 2. Each of those peers also reads the ledger. The ledger updates at every step (r = 1.0) and keeps no record of its own previous value.
5. `reputation_ledger_permanent_scar`: the same ledger and peer connections, tested in two variants. With `slow_inertia`, the ledger reads its previous value and retains it with probability 0.90; with probability r = 0.10 it performs the usual noisy parity update. With `majority_lockout`, the ledger updates at r = 1.0, and the ledger and its three local peers all use majority voting.

The slow ledger forgets gradually and still has a small chance of changing at each step.

Consensus (d = 0) sets every unit to 1. Target dissent (d = 1) sets unit 0 to 0. Observer dissent (also d = 1) sets unit 1 to 0. Paired dissent (d = 2) sets units 0 and 1 to 0. The model evaluates single transitions from each state; it does not simulate a long sequence of shaming messages.

The six-unit system uses EXACT partition search under both IIT_4_0_2026 and IIT_4_0_2023. The twelve-unit and sixteen-unit systems use UPPER_BOUND under IIT_4_0_2026, which can return a partition that is not globally minimal. There are 8 conditions at each size, giving 96 primary evaluations and 32 comparisons under IIT_4_0_2023.

At n = 6, PyPhi searches every subset for the maximal complex under both formalisms. At n = 12 and 16, it compares a restricted list: the whole system, the system without the target, the peers without the ledger, the target with its three observers, each strongly connected component, the ledger with its three local peers, and every singleton. Within that list, the highest value wins. If a candidate has a tie between specified states, its value before resolving that tie is used as an upper bound. An unexamined subset could form a different maximal complex.

## Results

Each cell gives whole-system phi_s / partition_score / complex size. A single number at the end equal to n means that all units belong to the maximal complex. Braces list the members of a partial complex. A null partition_score means that PyPhi found the system structurally reducible, because the target receives signals and sends none.

### n = 6, IIT_4_0_2026

| Regime | Variant | Consensus (d=0) | Target dissent (d=1) | Observer dissent (d=1) | Paired dissent (d=2) |
|---|---|---|---|---|---|
| direct_peer_trust_mobius | parity | 0.4440 / 0.09724 / 6 | 0.4440 / 0.09724 / 6 | 0.4440 / 0.09724 / 6 | 0.4440 / 0.09724 / 6 |
| oneway_shaming_pileon | parity | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) |
| oneway_shaming_pileon | majority | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) |
| reciprocal_right_of_reply | parity | 0.4440 / 0.10748 / 6 | 0.4440 / 0.10748 / 6 | 0.4440 / 0.10748 / 6 | 0.4440 / 0.10748 / 6 |
| reciprocal_right_of_reply | majority | 0.4440 / 0.05605 / 6 | 0.0000 / 0.00000 / 5 {0,1,2,4,5} | 0.4440 / 0.10585 / 6 | 0.4440 / 0.10585 / 6 |
| reputation_ledger_fast_forgiveness | parity | 0.4440 / 0.10748 / 6 | 0.4440 / 0.10748 / 6 | 0.4440 / 0.10748 / 6 | 0.4440 / 0.10748 / 6 |
| reputation_ledger_permanent_scar | slow_inertia | 0.0000 / 0.00000 / 5 (all but ledger) | 0.0000 / 0.00000 / 5 (all but ledger) | 0.0476 / 0.00951 / 5 (all but ledger) | 0.0000 / 0.00000 / 5 (all but ledger) |
| reputation_ledger_permanent_scar | majority_lockout | 0.0000 / 0.00000 / 1 {4} | 0.0000 / 0.00000 / 1 {4} | 0.0000 / 0.00000 / 3 {1,3,4} | 0.0000 / 0.00000 / 4 {0,1,3,4} |

### n = 12, IIT_4_0_2026

| Regime | Variant | Consensus (d=0) | Target dissent (d=1) | Observer dissent (d=1) | Paired dissent (d=2) |
|---|---|---|---|---|---|
| direct_peer_trust_mobius | parity | 0.8880 / 0.02441 / 12 | 0.8880 / 0.02441 / 12 | 0.8880 / 0.02441 / 12 | 0.8880 / 0.02441 / 12 |
| oneway_shaming_pileon | parity | 0.0000 / null / 11 (all but target) | 0.0000 / null / 11 (all but target) | 0.0000 / null / 11 (all but target) | 0.0000 / null / 11 (all but target) |
| oneway_shaming_pileon | majority | 0.0000 / null / 11 (all but target) | 0.0000 / null / 11 (all but target) | 0.0000 / null / 11 (all but target) | 0.0000 / null / 11 (all but target) |
| reciprocal_right_of_reply | parity | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 |
| reciprocal_right_of_reply | majority | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 |
| reputation_ledger_fast_forgiveness | parity | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 | 0.8880 / 0.02421 / 12 |
| reputation_ledger_permanent_scar | slow_inertia | 0.0000 / 0.00000 / 11 (all but ledger) | 0.0000 / 0.00000 / 11 (all but ledger) | 0.0000 / 0.00000 / 11 (all but ledger) | 0.0000 / 0.00000 / 11 (all but ledger) |
| reputation_ledger_permanent_scar | majority_lockout | 0.0000 / 0.00000 / 1 {3} | 0.0000 / 0.00000 / 1 {5} | 0.0000 / 0.00000 / 1 {0} | 0.0000 / 0.00000 / 1 {0} |

### n = 16, IIT_4_0_2026

| Regime | Variant | Consensus (d=0) | Target dissent (d=1) | Observer dissent (d=1) | Paired dissent (d=2) |
|---|---|---|---|---|---|
| direct_peer_trust_mobius | parity | 1.1840 / 0.01132 / 16 | 1.1840 / 0.01132 / 16 | 1.1840 / 0.01132 / 16 | 1.1840 / 0.01132 / 16 |
| oneway_shaming_pileon | parity | 0.0000 / null / 15 (all but target) | 0.0000 / null / 15 (all but target) | 0.0000 / null / 15 (all but target) | 0.0000 / null / 15 (all but target) |
| oneway_shaming_pileon | majority | 0.0000 / null / 15 (all but target) | 0.0000 / null / 15 (all but target) | 0.0000 / null / 15 (all but target) | 0.0000 / null / 15 (all but target) |
| reciprocal_right_of_reply | parity | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 |
| reciprocal_right_of_reply | majority | unresolved / ? | 0.0000 / 0.00000 / 1 {1} | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 |
| reputation_ledger_fast_forgiveness | parity | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 | 1.1840 / 0.01235 / 16 |
| reputation_ledger_permanent_scar | slow_inertia | 0.0000 / 0.00000 / 15 (all but ledger) | 0.0295 / 0.00197 / 15 (all but ledger) | 0.0295 / 0.00197 / 15 (all but ledger) | 0.0000 / 0.00000 / 15 (all but ledger) |
| reputation_ledger_permanent_scar | majority_lockout | 0.0000 / 0.00000 / 1 {4} | 0.0000 / 0.00000 / 1 {3} | 0.0000 / 0.00000 / 1 {0} | 0.1601 / 0.00534 / 16 |

### n = 6, IIT_4_0_2023

| Regime | Variant | Consensus (d=0) | Target dissent (d=1) | Observer dissent (d=1) | Paired dissent (d=2) |
|---|---|---|---|---|---|
| direct_peer_trust_mobius | parity | 2.0421 / 0.09724 / 6 | 2.0421 / 0.09724 / 6 | 2.0421 / 0.09724 / 6 | 2.0421 / 0.09724 / 6 |
| oneway_shaming_pileon | parity | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) |
| oneway_shaming_pileon | majority | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) | 0.0000 / null / 5 (all but target) |
| reciprocal_right_of_reply | parity | 2.0421 / 0.10748 / 6 | 2.0421 / 0.10748 / 6 | 2.0421 / 0.10748 / 6 | 2.0421 / 0.10748 / 6 |
| reciprocal_right_of_reply | majority | 1.2331 / 0.05605 / 6 | 0.0000 / 0.00000 / 5 {0,1,2,4,5} | 2.3287 / 0.10585 / 6 | 2.3287 / 0.10585 / 6 |
| reputation_ledger_fast_forgiveness | parity | 2.0421 / 0.10748 / 6 | 2.0421 / 0.10748 / 6 | 2.0421 / 0.10748 / 6 | 2.0421 / 0.10748 / 6 |
| reputation_ledger_permanent_scar | slow_inertia | 0.0000 / 0.00000 / 5 (all but ledger) | 0.0000 / 0.00000 / 5 (all but ledger) | 0.0476 / 0.00951 / 5 (all but ledger) | 0.0000 / 0.00000 / 5 (all but ledger) |
| reputation_ledger_permanent_scar | majority_lockout | 0.0000 / 0.00000 / 1 {3} | 0.0000 / 0.00000 / 1 {3} | 0.0000 / 0.00000 / 3 {1,3,4} | 0.0000 / 0.00000 / 1 {0} |

## What changes when the target can reply?

Across 32 matched comparisons, including the eight comparisons under IIT_4_0_2023, one-way shaming excludes the target from the maximal complex in all 32. The remaining n - 1 units form a complex without it. Whole-system phi_s is zero, even when everyone is in consensus. A one-way connection is enough to separate the target, regardless of whether the target or an observer disagrees.

With parity sanctions, adding the right of reply restores a complex containing every unit in 16 of 16 comparisons. With majority sanctions, it restores unity in 12 of 16. Two of the remaining majority cases are the target-dissent state at n = 6, under the two formalisms. There, the target enters a five-unit complex, {0, 1, 2, 4, 5}, while unit 3 remains outside and whole-system phi_s is zero. At n = 16, majority sanctions with target dissent leave only singleton complexes after the reply links are added. The remaining majority case is consensus at n = 16, which is unresolved because several specified states tie. Both tied readings have phi_s = 1.1840 and partition_score = 0.00916 before PyPhi would compare their cause-effect structures; the study stores the final values as null.

In the three resolved cases where reply failed to unify the network, the observers used majority sanctions and the target was dissenting.

## What changes with a reputation ledger?

The fast ledger gives a unified complex in all 12 primary evaluations across the three sizes. Its whole-system phi_s equals that of direct peer trust: 0.4440 at n = 6, 0.8880 at n = 12, and 1.1840 at n = 16. The partition scores differ slightly. At n = 6, for example, the fast ledger has 0.10748 and direct peer trust has 0.09724; at n = 12, the corresponding values are 0.02421 and 0.02441.

The slow ledger is excluded from the maximal complex in all 12 of those evaluations. The other peers remain integrated among themselves. Whole-system phi_s is zero in nine cases and small and positive in three: 0.0476 at n = 6 when the observer dissents, and 0.0295 at n = 16 under either single dissent. Even in those three cases, the peers alone have higher integrated information than the whole system.

Majority lockout fragments the network more widely. Its maximal complex usually contains a singleton or a small subset. The exception is n = 16 with paired dissent, where all 16 units form a complex with phi_s = 0.1601, compared with 1.1840 for the fast ledger in the same state. Some singleton complexes have identical values; in those cases the tables report one of them, and results/summary.json lists the alternatives.

## Agreement between the two formalisms

At n = 6, IIT_4_0_2023 and IIT_4_0_2026 agree on whether whole-system phi_s is positive in all 32 comparisons, and they give the same partition scores. Some positive phi_s values differ because IIT_4_0_2026 limits phi_s by intrinsic information. For example, direct peer trust gives 2.0421 under IIT_4_0_2023 and 0.4440 under IIT_4_0_2026. The selected maximal complex differs in three majority-lockout cases. Under paired dissent it is {0, 1, 3, 4} under IIT_4_0_2026 and {0} under IIT_4_0_2023. In both cases, whole-system phi_s is zero.

## Limits

The results cover four selected states out of 64, 4,096, and 65,536 possible states at the three sizes. The two larger systems were evaluated only under IIT_4_0_2026. The one-way and reply networks differ only in the reply connections, which makes that comparison controlled. Building these networks also changes the peer ring relative to direct peer trust, so differences from the direct benchmark combine several changes. The majority-lockout variant changes the rules of four units at once. No big_phi values or relation counts are reported.

## Reproduction

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_reputation_and_shaming_feedback_loops/study.py
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_reputation_and_shaming_feedback_loops

Run both commands from the repository root. The reference results are in results/summary.json.
