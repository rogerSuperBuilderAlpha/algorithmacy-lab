# Hypotheses: when_intersection_fires (written before any run of run.py)

Question from `nonshared_pair_three_nodes`'s backlog: when does the intersection clause of the three-clause pair-set rule fire? On the two earlier three-node samples it was used twice, both times when one union list was all three parties.

Reading tested here. The predictor, and the three-clause rule itself, are pre-registered on a new sample (seed 6104, 1,000 networks). They have not been applied to seed 6104.

Definitions and the three-clause rule are exactly as in `nonshared_pair_three_nodes`. A state is in scope if it has at least two distinct tied cause states and a non-empty binding set. U+_union and U-_union are the unions of supports of the support-minimal binding and non-binding strings. The three-clause rule predicts the feature set by (1) pairing across the unions when they are disjoint, (2) taking the leftover pair when each union has two parties and they share one, or (3) pairing across the intersections of supports otherwise. The unique minimal feature set is defined as in `state_pattern_shapes`.

An "all-three overlap" is an in-scope state in which one of U+_union and U-_union equals {0, 1, 2} and the other is a nonempty proper subset of {0, 1, 2}. An "exclusive-pair overlap" is an in-scope state in which each union has exactly two parties and they share exactly one party.

Networks. A fresh sample of 1,000 random deterministic three-node networks from `flag_beyond_family.random_rules`, seed 6104, the same generator used for seeds 6101, 6102, and 6103. Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one tie table per network. Networks with effect-side ties are out of scope for H1–H5; they are counted separately.

Disclosure of earlier peeks. I know from `two_clause_three_nodes` (seeds 6101 and 6102) that the intersection clause matched 1 of 48 overlapping states, namely A-693 state 1, whose binding union was all three parties and whose non-binding union was two of them. I know from `nonshared_pair_three_nodes` (seed 6103, 416 in-scope states) that the three-clause rule matched 416 of 416, that the intersection clause was used once (network 380, state 3), again when one union was all three parties and the other was two, and that the leftover-pair clause was used 31 times. I have not generated seed 6104 and have not computed any tie table, union list, or clause on it.

H1. For every in-scope state, the possible winners equal the support-minimal bit-strings of the tied causes (100%).
H2. For every in-scope state, the three-clause predicted feature set equals the unique minimal determining feature set (100%).
H3. For every in-scope state, the unique minimal feature set is empty, a single pair, or two pairs that share a node (100%).
H4. For every in-scope state, the intersection clause is used if and only if the state is an all-three overlap (100%).
H5. Every overlapping in-scope state (U+_union and U-_union not disjoint) is either an exclusive-pair overlap or an all-three overlap (100% of overlapping states).

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
