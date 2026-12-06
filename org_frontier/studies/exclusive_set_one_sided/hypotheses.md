# Hypotheses: exclusive_set_one_sided (written before any run of run.py)

Question from `exclusive_set_five_party`'s backlog: on five-party count profiles the exclusive-set clause of the three-clause pair-set rule was never used, because those profiles treat the five parties as interchangeable and no overlapping union lists appeared. Does the exclusive-set clause, the three-clause rule, and the "one list names everyone" predictor still hold on a family where the parties are not interchangeable?

Reading tested here. The exclusive-set clause, the three-clause rule, and the all-five intersection predictor are pre-registered on the 128 one-sided five-party rules of `five_party_ties`. No one-sided five-party tie table, union list, leftover set, or clause has been computed for this study. The stored `five_party_ties` rows do not include the tie tables, so a new PyPhi run is required.

Definitions, lifted from `exclusive_set_five_party` and `when_intersection_fires`. Five parties P0..P4 copy a mediator S; S' = h(P0..P4), where h is a one-sided five-party rule: every party is pivotal at exactly one of the two consensus states (all off, or all on). The 128 rules are drawn with seed 0 by the same procedure as `five_party_ties.sample`. Node numbering: parties are bits 0..4, S is bit 5. Renamings are the 120 permutations of the five parties, with S held fixed. A state is in scope if it has at least two distinct tied cause states and a non-empty binding set. T_rel is the tied causes whose S bit is 0, if any such cause exists, and the tied causes whose S bit is 1 otherwise. Strings are the five party bits of T_rel. U+_union and U-_union are the unions of supports of the support-minimal binding and non-binding strings. The unique minimal feature set is the unique smallest set of pairwise orders o_ab = [p[a] < p[b]] among the five parties that determines the binding verdict under every renaming, as in `state_pattern_shapes`.

The three-clause rule predicts the feature set as follows. (1) If the two unions are disjoint, pair across them: K(U+_union, U-_union). (2) If both leftover sets L+ = U+_union minus U-_union and L- = U-_union minus U+_union are nonempty, pair across those leftovers: K(L+, L-). This is the exclusive-set clause; the leftover-pair clause is the special case in which each leftover is a single party. (3) Otherwise, pair across the intersections of supports of the support-minimal binding and non-binding strings. K(A, B) means the complete bipartite graph of unordered pairs {a, b} with a in A, b in B, and a != b.

An "all-five overlap" is an in-scope state in which one of U+_union and U-_union equals {0, 1, 2, 3, 4} and the other is a nonempty proper subset of {0, 1, 2, 3, 4}. An "exclusive-set overlap" is an in-scope state in which the two unions are not disjoint and both leftover sets are nonempty. A mixed verdict is an in-scope state that binds under some, but not all, of the 120 party renamings.

Networks. The 128 one-sided five-party rules drawn with seed 0 by the same procedure as `five_party_ties`. Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one tie table per rule. Rules with effect-side ties are out of scope for H1–H7; they are counted separately.

Disclosure of earlier peeks. I know from `five_party_ties` that all 128 of these one-sided rules are tie-dependent (their verdict depends on PyPhi's state tie-break) and that Rule R matches "triadic under some tie choice" on that sample. Those stored rows do not include the tie tables. I know from `exclusive_set_five_party` that on the 62 non-constant five-party count profiles, H1–H4 held on 104 of 104 in-scope states, every feature set was empty, and the exclusive-set clause was never used (H5 held vacuously). I have not computed any one-sided five-party tie table, union list, leftover set, or clause.

H1. For every in-scope state, the possible winners equal the support-minimal bit-strings of T_rel (100%).
H2. For every in-scope state, the three-clause predicted feature set equals the unique minimal determining feature set (100%).
H3. For every in-scope state, the unique minimal feature set is empty or is a complete bipartite graph K(A, B) on two nonempty disjoint subsets of the five parties (100%).
H4. For every in-scope state, the intersection clause is used if and only if the state is an all-five overlap (100%).
H5. Every overlapping in-scope state (U+_union and U-_union not disjoint) is either an exclusive-set overlap or an all-five overlap (100% of overlapping states).
H6. At least one in-scope state is an exclusive-set overlap.
H7. At least one in-scope state has a mixed verdict.

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
