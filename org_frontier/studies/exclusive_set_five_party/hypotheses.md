# Hypotheses: exclusive_set_five_party (written before any run of run.py)

Question from `when_intersection_fires`'s backlog: does the leftover-pair clause generalize when the two union lists can be larger than two, and does the three-clause pair-set rule still read the comparisons that matter, on five-party count profiles? At five parties a complete bipartite graph K_{2,3} should be possible if a two-list rule is right. The stored `five_party_ties` rows do not include the tie tables, so a new PyPhi run is required.

Reading tested here. The exclusive-set clause, the three-clause rule, and the "one list names everyone" predictor are pre-registered on all 62 non-constant five-party count profiles. No five-party tie table, union list, or clause has been computed for this study.

Definitions, lifted from `why_five_shapes` (four-party lockstep) to five parties, and from the three-clause rule of `nonshared_pair_three_nodes`. Five parties P0..P4 copy a mediator S; S' = h(how many parties are 1), with h written as a six-bit profile h(0)..h(5). Node numbering: parties are bits 0..4, S is bit 5. Renamings are the 120 permutations of the five parties, with S held fixed. A state is in scope if it has at least two distinct tied cause states and a non-empty binding set. T_rel is the tied causes whose S bit is 0, if any such cause exists, and the tied causes whose S bit is 1 otherwise. Strings are the five party bits of T_rel. U+_union and U-_union are the unions of supports of the support-minimal binding and non-binding strings. The unique minimal feature set is the unique smallest set of pairwise orders o_ab = [p[a] < p[b]] among the five parties that determines the binding verdict under every renaming, as in `state_pattern_shapes`.

The three-clause rule predicts the feature set as follows. (1) If the two unions are disjoint, pair across them: K(U+_union, U-_union). (2) If both leftover sets L+ = U+_union minus U-_union and L- = U-_union minus U+_union are nonempty, pair across those leftovers: K(L+, L-). This is the exclusive-set clause; the leftover-pair clause is the special case in which each leftover is a single party. (3) Otherwise, pair across the intersections of supports of the support-minimal binding and non-binding strings. K(A, B) means the complete bipartite graph of unordered pairs {a, b} with a in A, b in B, and a != b.

An "all-five overlap" is an in-scope state in which one of U+_union and U-_union equals {0, 1, 2, 3, 4} and the other is a nonempty proper subset of {0, 1, 2, 3, 4}. An "exclusive-set overlap" is an in-scope state in which the two unions are not disjoint and both leftover sets are nonempty.

Networks. All 62 non-constant five-party count profiles, the same family as `five_party_ties` and `five_count_profiles` (profiles `000001` through `111110`). Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one tie table per profile. Profiles with effect-side ties are out of scope for H1–H5; they are counted separately.

Disclosure of earlier peeks. I know from `five_party_ties` and `five_count_profiles` that 48 of these 62 profiles bind under some tie choice and 14 do not, that rule R matches that split, and that a profile and its reverse-complement have the same best-tie Φ. Those stored rows do not include the tie tables. I know the three-clause rule, including the leftover-pair and "one list names everyone" clauses, from the three-node studies `two_clause_three_nodes`, `nonshared_pair_three_nodes`, and `when_intersection_fires`, and the two-list (union) reading from the four-party study `why_five_shapes`. I have not computed any five-party tie table, union list, leftover set, or clause.

H1. For every in-scope state, the possible winners equal the support-minimal bit-strings of T_rel (100%).
H2. For every in-scope state, the three-clause predicted feature set equals the unique minimal determining feature set (100%).
H3. For every in-scope state, the unique minimal feature set is empty or is a complete bipartite graph K(A, B) on two nonempty disjoint subsets of the five parties (100%).
H4. For every in-scope state, the intersection clause is used if and only if the state is an all-five overlap (100%).
H5. Every overlapping in-scope state (U+_union and U-_union not disjoint) is either an exclusive-set overlap or an all-five overlap (100% of overlapping states).

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
