# Hypotheses: nonshared_pair_three_nodes (written before any run of run.py)

Question from `two_clause_three_nodes`'s backlog: does the exclusive-party reading of overlapping lists — when the two union lists each have two parties and share one, the feature is the pair of the two unshared parties — hold on a fresh sample of three-node networks?

Reading tested here. A three-clause rule is pre-registered on a new sample (seed 6103, 1,000 networks). It was formed on earlier samples and has not been applied to seed 6103.

Definitions, as in `two_clause_three_nodes`. A network is a random deterministic three-node system. A renaming p is a permutation of the three nodes. A cause state c is a 3-bit number. After renaming p the index of c is `move_state(c, p, 3)`. The support of a bit-string is the set of positions at which the bit is 1.

For a reachable state s with tied cause states T and binding subset B_s (tied cause states whose tie choice has Φ > 1e-9):
s is in scope if T has at least two distinct cause states and B_s is non-empty.
T_rel is all of T (no distinguished mediator).
A bit-string of T_rel is support-minimal if no other bit-string of T_rel has a strictly smaller support.
Possible winners are the bit-strings that, for at least one of the 6 renamings, are the unique minimum-index tied cause of s after that renaming.
U+_union is the union of the supports of the support-minimal strings of T_rel that belong to a cause in B_s; U-_union is the same union for the support-minimal strings that do not.

Three-clause rule for the predicted feature set:
1. If U+_union and U-_union are disjoint, U+ and U- are those unions, and the predicted feature set is the complete bipartite graph between them (every unordered pair {a, b} with a in U+, b in U-, a ≠ b).
2. Else if each of U+_union and U-_union has exactly two parties and they share exactly one party, the predicted feature set is the single pair of the two unshared parties (the exclusive party of U+_union with the exclusive party of U-_union).
3. Else U+ is the intersection of the supports of the support-minimal binding strings, U- is the intersection of the supports of the support-minimal non-binding strings, and the predicted feature set is the complete bipartite graph between U+ and U-.

The feature set of s is its unique minimal determining set of pairwise orders o_ab(p) = [p[a] < p[b]] among the three pairs {0,1}, {0,2}, {1,2}, defined as in `state_pattern_shapes`. A "both-sides" state is one whose predicted feature set is non-empty under the three-clause rule (equivalently, both lists used by the applied clause are non-empty).
The network binds under p if some in-scope state's picked tied cause lies in that state's B_s. The network is numbering-sensitive if it binds under some but not all of the 6 renamings. An always-true state is an in-scope state whose verdict is true under all 6 renamings.

Networks. A fresh sample of 1,000 random deterministic three-node networks from `flag_beyond_family.random_rules`, seed 6103, the same generator used for seeds 6101 and 6102 in `three_node_state_patterns` and `two_clause_three_nodes`. Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one tie table per network. Networks with effect-side ties are out of scope for H1–H6 (the one-run numbering model does not apply); they are counted separately.

Disclosure of earlier peeks. I know from `two_clause_three_nodes` (seeds 6101 and 6102, 1,058 networks, 502 in-scope states) that the two-clause rule (unions when disjoint, intersections when they overlap) matched 455 of 502 states: all 454 disjoint states and 1 of 48 overlapping states. In the 47 misses, each union list had two parties and the lists shared one, and the true feature was the single pair of the two unshared parties. The one overlapping match was a different shape (binding union all three parties, non-binding union two of them), where the intersection clause shrank the binding list and then matched. I know from `why_five_shapes` that the intersection clause repaired all six overlapping four-party states. I have not generated seed 6103, have not computed any tie table, support, union list, or feature set on seed 6103, and have not looked at any unpublished three-node sample other than seeds 6101 and 6102.

H1. For every in-scope state, the possible winners equal the support-minimal bit-strings of T_rel (100%).
H2. For every in-scope state, the three-clause predicted feature set equals the unique minimal determining feature set (100%).
H3. For every in-scope state, the unique minimal feature set is empty, a single pair, or two pairs that share a node (100%).
H4. Every numbering-sensitive network in the study has at least one both-sides in-scope state.
H5. Every network in the study that has an always-true in-scope state binds under all 6 renamings.
H6. Every network in the study with no always-true in-scope state and no both-sides state binds under none of the 6 renamings.

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
